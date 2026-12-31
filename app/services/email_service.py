import logging
import re
from pathlib import Path

import httpx
from itsdangerous import BadSignature, URLSafeSerializer
from jinja2 import Environment, FileSystemLoader, StrictUndefined

from app.config import settings

logger = logging.getLogger(__name__)

BREVO_SEND_URL = "https://api.brevo.com/v3/smtp/email"
SENDER = {"name": "Indie Runners", "email": "paulo@indierunners.co"}

# Not the site's templates: a missing variable must raise here, not send a gap.
_templates = Environment(
    loader=FileSystemLoader(Path(__file__).parent.parent / "templates" / "email"),
    autoescape=True,
    undefined=StrictUndefined,
)


# No expiry: the link in an old email must still work. Rotating SECRET_KEY breaks every link sent before.
_unsubscribe_tokens = URLSafeSerializer(settings.secret_key, salt="unsubscribe")


def unsubscribe_url(user_id: int) -> str:
    return f"https://indierunners.co/unsubscribe/{_unsubscribe_tokens.dumps(user_id)}"


def read_unsubscribe_token(token: str) -> int | None:
    """The user id a link was made for, or None when we did not sign it."""
    try:
        return _unsubscribe_tokens.loads(token)
    except BadSignature:
        return None


def render_email(template_name: str, context: dict, user_id: int) -> tuple[str, str]:
    """The subject and HTML of templates/email/<template_name>, which must extend base.html and `set subject`.

    user_id is whose email the unsubscribe link turns off.

    Raises when the HTML has an <a> tag or lacks the unsubscribe URL: the privacy page promises no
    click tracking and a way out in every email.
    """
    url = unsubscribe_url(user_id)
    email = _templates.get_template(template_name).make_module({**context, "unsubscribe_url": url})
    html = str(email).strip()
    if re.search(r"<a\b", html, re.IGNORECASE):
        raise ValueError(f"{template_name} has an <a> tag: Brevo would track its clicks")
    if url not in html:
        raise ValueError(f"{template_name} lacks the unsubscribe URL: extend base.html")
    return email.subject, html


def send_email(template_name: str, context: dict, to: str, user_id: int) -> httpx.Response:
    """Render an email with render_email, whose checks raise before anything is sent, and send it.

    The caller checks email_enabled first. Returns Brevo's response, whose body has the message id.

    Raises when Brevo refuses the request or cannot be reached, and never retries: after a timeout
    the email may still have gone out. A 201 is acceptance, not delivery: bounces and Brevo's own
    block list are not seen here.
    """
    if not settings.brevo_api_key:
        raise RuntimeError("BREVO_API_KEY is not set: cannot send email")
    subject, html = render_email(template_name, context, user_id)
    response = httpx.post(
        BREVO_SEND_URL,
        headers={"api-key": settings.brevo_api_key},
        json={
            "sender": SENDER,
            "to": [{"email": to}],
            # One-click unsubscribe (RFC 8058): the mail app POSTs to the same URL.
            "headers": {
                "List-Unsubscribe": f"<{unsubscribe_url(user_id)}>",
                "List-Unsubscribe-Post": "List-Unsubscribe=One-Click",
            },
            "subject": subject,
            "htmlContent": html,
        },
    )
    if not response.is_success:
        # The body says why (bad key, no credits). Not logged: it can quote the address.
        logger.warning(f"Brevo refused an email: {response.status_code}")
    return response.raise_for_status()

import logging
from pathlib import Path

import httpx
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


def send_email(template_name: str, context: dict, to: str) -> None:
    """Render templates/email/<template_name>, which must `set subject`, and send it to one address.

    Raises when Brevo refuses the request or cannot be reached, and never retries: after a timeout
    the email may still have gone out. A 201 is acceptance, not delivery: bounces and Brevo's own
    block list are not seen here.
    """
    if not settings.brevo_api_key:
        raise RuntimeError("BREVO_API_KEY is not set: cannot send email")
    email = _templates.get_template(template_name).make_module(context)
    response = httpx.post(
        BREVO_SEND_URL,
        headers={"api-key": settings.brevo_api_key},
        json={
            "sender": SENDER,
            "to": [{"email": to}],
            "subject": email.subject,
            "htmlContent": str(email).strip(),
        },
    )
    if not response.is_success:
        # The body says why (bad key, no credits). Not logged: it can quote the address.
        logger.warning(f"Brevo refused an email: {response.status_code}")
    response.raise_for_status()

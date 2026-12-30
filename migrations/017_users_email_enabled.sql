-- 017_users_email_enabled.sql
-- The one email switch (#130): false means we send this person no email of
-- any kind. Set in Settings or by the unsubscribe link (/unsubscribe/<token>).
-- On by default for existing and new users (decided 2026-12-16).
--
-- A constant default, so Postgres rewrites no rows.
--
-- Deploy order: this file first, then the code (1.9.106), whose every read of
-- web.users names the column. The old revision never names it, and the
-- default covers the rows it inserts.

BEGIN;

ALTER TABLE web.users
    ADD COLUMN email_enabled BOOLEAN NOT NULL DEFAULT TRUE;

COMMIT;

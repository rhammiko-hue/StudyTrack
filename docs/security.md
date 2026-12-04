# Security design — approved baseline (Approval 003)
This is a threat model and design, not a security audit or production guarantee.

| Threat | Control | Planned verification |
|---|---|---|
| Password compromise | Werkzeug scrypt hash; 15–128 character password, no arbitrary composition rules | Hash inspection, length boundaries |
| Credential guessing | Generic login errors; per-IP and normalized-account throttling, no permanent lockout | Repeated invalid attempts |
| Session theft/fixation | Clear session on login/logout, HttpOnly, SameSite=Lax, Secure in HTTPS deployment, random secret | Cookie config, logout, session tests |
| IDOR | Owner-scoped queries on every read/write; foreign course IDs rejected | Two-account GET/POST tests |
| CSRF | Flask-WTF global protection, POST-only mutations | Missing/invalid token tests |
| SQL injection/XSS | ORM bound parameters, Jinja autoescape, no unsafe HTML, JSON serialization for charts | Malicious input rendered as text |
| Data loss | Restrict nonempty course deletion, explicit confirmation, transaction rollback | FK and deletion tests |
| Email abuse | Default opt-out; verify email before real SMTP, fixed recipient from verified account, no arbitrary recipient field; rate-limit verification requests | Opt-out, unverified, duplicate, transport failure tests |
| Secret leakage | Environment variables, ignored .env/instance/.venv, no secrets in logs, debug off by default | Repository inspection |
| Unsafe redirect | Fixed internal redirect targets | External next URL test |

## Approved business rules
1. Raise password minimum from 8 to 15 characters (maximum 128), allow spaces and paste; do not trim passwords. Normalize email, trim other required fields. SRS/AT-01 updated.
2. Keep nonempty course deletion blocked; require confirmation for assignment deletion. Past deadlines allowed.
3. Keep owner-only access, CSRF, validation and browser-local theme. Use server local calendar date; document timezone limitation.
4. Reminders opt-in, due tomorrow by default, deduplicate by assignment/due date/mode. Demo never sends external mail. Real SMTP requires verified email, explicit configuration and TLS. Verification link expires after 30 minutes; rate-limit requests. Do not include sensitive assignment description in mail.
5. Login throttle: 5 failed attempts per account/IP combination per 15 minutes plus 30 per IP per 15 minutes; local in-memory limiter acceptable for single-process academic demo, not production. Avoid logging passwords/tokens.
6. Keep existing field limits from SRS; use database constraints and server validation. No public deployment without HTTPS, production server and further security review.

## Approval 003
Account deletion requires password and explicit confirmation, CSRF and atomic owner-only removal. Password reset excluded. No external tracking. Real SMTP verification approved; credentials and provider not supplied.

# StudyTrack
Implementation checkpoint — not final submission.

## Project Overview
Student assignment and deadline management: accounts, courses, assignments, dashboard, search, calendar, analytics, deterministic priority, themes, countdowns and email reminders. See docs/requirements.md. No CSV export or password reset.

### Run in a terminal or GitHub Codespaces
```sh
python -m pip install -r requirements.txt
python -m flask --app app run --host=0.0.0.0
```
Open port 5000 in Codespaces (keep private), or http://127.0.0.1:5000 locally. Register a fictional account. Database and local secret are created in instance/. Do not publish these. For local Windows, use `py -3.13` instead of `python` if needed. No debug mode required.

```sh
python -m pytest -q
python -m flask --app app send-reminders
```
Demo reminders are default, no network calls. Opt in via Settings and create an incomplete task due tomorrow before running command. For real mail copy .env.example to .env, configure SMTP STARTTLS provider, MAIL_MODE=smtp, HTTPS PUBLIC_BASE_URL and production SECRET_KEY; use a trusted HTTPS deployment, request verification, then schedule CLI daily. Never commit credentials. Reserved/uncertain reminder records are not retried automatically; SMTP exactly-once delivery is not guaranteed. GitHub alone is not hosting or scheduling. Single-process rate limiting is not production-grade.

## Architecture Summary
Flask app factory, SQLAlchemy SQLite, Jinja, custom CSS/JS and optional Bootstrap CDN. Academic routes consolidated in routes/academic.py. Native progress bars provide charts and text alternatives. Server-local date. See architecture.md and database-design.md.

## AI Models and Tools Used
ChatGPT generated planning, design and implementation. Claude provided two provisional independent reviews without document access; no claim of full review. Gemini review pending. Python compilation, Jinja parser and Pytest used. Exact model variants not established.

## AI Engineering Analysis
Prompt engineering: structured roles and deliverables. Context engineering: CLAUDE.md and specifications; Claude attachment failures prompted a second review. Specification engineering: numbered requirements and traceability. Loop engineering: attempted dependency installation, observed DNS failure, ran isolated logic checks instead. Human approvals 001–004 govern scope and security. See docs/implementation-log.md and ai-interaction-log.md.

## Engineering Reflection
Actual limitations: initial Python installation recommendation overlooked existing installation; diagnostics corrected it. Claude disclosed missing documents twice. Implementation environment lacks Flask and cannot install it due DNS failure. Fourteen isolated tests passed; full application execution and independent CI remain pending. No production security or real mail delivery claim. Owner must review and add actual evidence before submission.

## Supporting Documentation and Context Files
See docs/ for planning, SRS, personas, stories, acceptance criteria, traceability, architecture, UI, database, security, decision log and review evidence. CLAUDE.md provides context. screenshots/ contains instructions, not fabricated screenshots. Formal testing and final reflection pending.

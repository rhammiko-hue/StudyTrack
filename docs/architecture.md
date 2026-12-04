# StudyTrack — Architecture specification v0.2
Status: proposed design; implementation not authorized. Approval 002 confirms scoring and dual mail modes; revised business rules subsequently approved in Approval 003.

## Architecture and rationale
Use a modular Flask monolith with server-rendered Jinja pages, Bootstrap and custom CSS/JS. SQLite and SQLAlchemy provide persistence. No separate SPA, API server, paid AI service or message broker. This minimizes setup and integration effort for a beginner. Chart.js may be used for analytics; provide textual equivalents and a graceful fallback. Calendar is server-rendered to avoid another dependency.

```mermaid
flowchart TD
 B[Browser] --> F[Flask app factory and blueprints]
 F --> A[Auth and CSRF]
 F --> V[Forms and ownership checks]
 V --> S[Deadline and analytics services]
 V --> O[SQLAlchemy ORM]
 S --> O
 O --> D[(SQLite)]
 C[Scheduled CLI reminder command] --> M[Reminder service]
 M --> O
 M --> T[Demo or SMTP transport]
```

## Planned source layout
- app.py: create_app(config), register extensions, blueprints, CLI and error handlers.
- config.py, extensions.py, models.py, forms.py: settings, ORM/login/CSRF, constraints, validation.
- routes/auth.py, courses.py, assignments.py, dashboard.py, calendar.py, settings.py: HTTP controllers.
- services/deadlines.py, priority_engine.py, analytics.py, reminders.py: deterministic business logic and mail transport.
- templates/, static/css/, static/js/: accessible presentation.
- tests/: isolated database, fixed clock, mocked SMTP; separate CSRF-enabled security tests.
- instance/: local database and generated local secret, excluded from Git; .env.example documents settings without values.

## Route contract
| Method | Path | Responsibility |
|---|---|---|
| GET | / | Redirect to dashboard or login |
| GET/POST | /register, /login | Validate forms and establish account/session |
| POST | /logout | End session, CSRF required |
| GET | /dashboard | Owned counts, upcoming, focus recommendations |
| GET | /courses | Owned course list |
| GET/POST | /courses/new, /courses/<id>/edit | Create/edit owned course |
| POST | /courses/<id>/delete | Delete only if empty |
| GET | /assignments | Search/filter/sort owned assignments |
| GET/POST | /assignments/new, /assignments/<id>/edit | Validate owned course and assignment |
| GET | /assignments/<id> | Owned assignment details |
| POST | /assignments/<id>/delete | Delete owned assignment |
| GET | /calendar?month=YYYY-MM | Month view with validated month |
| GET | /analytics | Status and course completion statistics |
| GET/POST | /settings | Reminder consent; theme stored locally |

Every protected request uses login_required; lookups scope to current user before reading or writing; return 404 for foreign IDs. POST mutations require CSRF, use redirect after success. Invalid inputs render accessible errors. No GET mutations.

## Business services
Use one injectable local-date provider. Overdue: incomplete and due date before today. Countdown: signed date difference; completed overrides. Dashboard overdue overlaps pending/in-progress. Empty completion percentage = 0. Search combines case-insensitive title/course match with filters; sort by due date and ID. Calendar handles year rollover. Analytics groups owned records only.

Approved priority formula: deadline points 60 for overdue/today, 50 tomorrow, 40 for 2–3 days, 25 for 4–7 days, 10 later; priority points 40 high, 25 medium, 10 low. Sum <=100; completed excluded; descending score then ascending due date and ID. Explain both contributions. Not machine learning.

## Email workflow (timing and safeguards proposed)
CLI `flask --app app send-reminders` runs once, invoked daily by Windows Task Scheduler or another scheduler; no background thread inside Flask. Default demo transport records a simulated outcome without external delivery; SMTP requires explicit mode and configured host/port/credentials/TLS. Only opted-in users with verified addresses for real mail, incomplete assignments due tomorrow by default. Separate demo and SMTP deduplication keys. Recheck eligibility before sending. Reserve a unique reminder record before transport; successful transport records sent/simulated, known failures record failed; ambiguous outcomes remain uncertain for manual review rather than automatic duplicate sends. Single scheduler instance recommended. SMTP cannot guarantee exactly-once delivery across crashes. No actual SMTP delivery or scheduling verified. GitHub alone does not execute the scheduler.

## Implementation order and verification
1. Foundation/auth and ownership tests. 2. Courses and assignments. 3. Dashboard, search, deadline logic. 4. Calendar, analytics, themes, priority and countdown. 5. Reminder service and mock tests. 6. Independent QA/security review, fixes and regression. All approved features retained; any deferral needs owner approval. Public repo is not a production deployment.

Approval 003: add GET/POST account deletion confirmation, POST verification request, GET token confirmation and POST verification completion. Account deletion requires password and explicit confirmation. Add CI and optional Codespaces. No password reset. Proposed configurable timezone awaits Approval 004; existing server-local date remains baseline.

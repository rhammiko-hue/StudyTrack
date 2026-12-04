# StudyTrack
### Smart Student Assignment and Deadline Management System

AI-Assisted Software Engineering · Final Project

[![StudyTrack tests](https://github.com/rhammiko-hue/StudyTrack/actions/workflows/tests.yml/badge.svg)](https://github.com/rhammiko-hue/StudyTrack/actions)

## 1. Project Overview
StudyTrack gives students one workspace for courses, assignments, deadlines and academic progress. It addresses fragmented task lists and difficulty deciding what to work on next. The approved scope includes registration/login/logout, course and assignment management, overdue detection, priority/status, dashboard, search/filter/sort, SQLite persistence, responsive UI and security controls, monthly calendar, progress visualization, Smart Priority Engine, themes, countdowns and email reminders. CSV export and password reset are excluded. The priority engine is deterministic, not a trained AI model.

### Run locally or in GitHub Codespaces
Open a terminal in the repository root:
```sh
python -m pip install -r requirements.txt
python -m flask --app app run --host=0.0.0.0
```
Open http://127.0.0.1:5000 locally or the forwarded private port 5000 in Codespaces. Register a fictional student account, create a course, then add assignments. On Windows, `py -3.13` can replace `python`. Do not expose the development server publicly.

### Tests and reminders
```sh
python -m pytest -q
python -m flask --app app send-reminders
```
Demo reminders are the default and do not send network mail. Opt in through Settings and create an incomplete assignment due tomorrow. Real SMTP requires a configured provider, verified recipient, HTTPS public base URL, production secret and a daily external scheduler. See `.env.example` and the security documentation. Never commit `.env`, the instance database or secrets. GitHub repository hosting does not itself deploy Flask or schedule reminders.

## 2. Architecture Summary
```mermaid
flowchart LR
    B[Browser] --> F[Flask routes]
    F --> S[Business logic services]
    F --> J[Jinja templates]
    J --> B
    F --> O[SQLAlchemy]
    S --> O
    O --> D[(SQLite)]
    C[Reminder CLI] --> S
    S --> M[Demo or configured SMTP]
```
Flask application factory and blueprints separate authentication, academic workflows and settings. SQLAlchemy persists users, courses, assignments and reminder records. Jinja, local CSS and JavaScript render the redesigned interface; native progress bars visualize completion. The UI redesign removed the external Bootstrap stylesheet. Flask-Login, Flask-WTF, scrypt password hashing, ownership checks and rate limiting provide security controls; these are not a guarantee of production security.

The priority engine adds urgency (60 overdue/today, 50 tomorrow, 40 in 2–3 days, 25 in 4–7 days, 10 later) to priority (40 high, 25 medium, 10 low). Completed assignments are excluded; ties use due date then ID. Deadlines use server-local calendar dates; today is not overdue. See [architecture](docs/architecture.md), [database](docs/database-design.md) and [security](docs/security.md).

## 3. AI Models and Tools Used
| Tool | Actual role | Limitation |
|---|---|---|
| ChatGPT (GPT-6.2) | Planning, requirements, design, implementation, debugging, UI iteration, documentation | Initial installation advice and environment assumptions required correction |
| Claude | Independent architecture/security review and follow-up | Could not access actual design documents in either review |
| Gemini | Independent QA/security assessment | Archive manifest accessible; full source inspection limited; no execution |
| Python, Pytest, Jinja | Compilation, logic/integration checks, template parsing | Tests cover selected behaviors, not all requirements |
| GitHub Codespaces, Actions, Git | Runtime, regression tests, version control and CI | Not a production deployment |

Exact Claude and Gemini model variants were not established. AI was used in engineering the application; no external LLM is required at runtime.

## 4. AI Engineering Analysis
**Prompt engineering:** role-based review prompts, explicit deliverables, approval gates, constraints and requests for evidence made outputs more actionable. **Context engineering:** requirements, architecture, security specifications and `CLAUDE.md` communicated project constraints; attachment failures demonstrated that file visibility must be verified. **Specification engineering:** numbered requirements, personas, stories, acceptance criteria and traceability connected design to implementation. **Loop engineering:** generate, inspect, run, compare, correct and retest; the dependency failure was resolved in Codespaces and the rejected initial UI was redesigned and regression-tested.

Independent models were not treated as authorities. Gemini's proposed missing CI install step and missing production secret guard already existed in v4; priority tests also existed. Its minute-level overdue scenario contradicted the approved date-only specification. Its recommendation for broader tests remains useful. See [AI evaluation](docs/final-ai-evaluation.md) and [test report](docs/final-test-report.md).

## 5. Engineering Reflection
The project demonstrates that AI can accelerate scaffolding and documentation, but human oversight is needed to validate scope, evidence and usability. The owner approved scope, security, date semantics, implementation and testing, rejected the first UI and requested a professional redesign. The initial Python installation recommendation overlooked an existing installation; actual version diagnostics resolved that mistake. Claude's two context failures and Gemini's unsupported defect claims illustrate the difference between plausible advice and verified findings.

The observed results were 14 isolated logic tests initially, then 16 tests passing in Codespaces before and after the redesign (1.54 s and 1.19 s), and a successful GitHub Actions run for commit `cd1c78d` (21 s). Browser evidence shows three courses, six assignments, two completed, two pending, two in progress, one overdue and 33% completion. Calendar, analytics and both themes rendered. These results do not establish exhaustive CRUD, security, accessibility, mobile, email or load-test coverage. Live SMTP, scheduling, complete independent code review and production hardening remain unverified. Future work should prioritize expanded negative/security and reminder tests, concurrency review and deployment hardening.

## 6. Supporting Documentation and Context Files
| SDLC phase | Supporting material |
|---|---|
| Planning | [Project plan](docs/project-plan.md) |
| Requirements | [SRS](docs/requirements.md), [personas](docs/personas.md), [stories](docs/user-stories.md), [acceptance criteria](docs/acceptance-criteria.md), [traceability](docs/traceability-matrix.md) |
| Design | [Architecture](docs/architecture.md), [UI design](docs/ui-design.md), [database](docs/database-design.md), [security](docs/security.md), [design review](docs/design-review.md) |
| Implementation | [Implementation log](docs/implementation-log.md), [UI iteration](docs/ui-redesign-log.md), source and tests |
| Testing | [Final test report](docs/final-test-report.md), [AI evaluation](docs/final-ai-evaluation.md), [Actions](https://github.com/rhammiko-hue/StudyTrack/actions) |
| Documentation | This README, [decision log](docs/decision-log.md), [AI interaction log](docs/ai-interaction-log.md), [context](CLAUDE.md), [evidence index](screenshots/README.md) |

Historical documents retain their original checkpoint status; the final test report supersedes earlier pending runtime/CI statements. Screenshots must be genuine and cover the actual prompts used across all phases, including planning. See the evidence index. 

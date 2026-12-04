# StudyTrack — Software Requirements Specification

Version 1.1 | Updated baseline | Engineering Approval 003

## Purpose and scope
A local-first Flask web application for students managing courses and assignments. All 15 approved feature groups are in scope; CSV export is excluded. Native apps, LMS integration, payments and collaboration remain excluded. Email delivery is conditional on approved configuration; no delivery is claimed.

## Actors and environment
Student (authenticated owner), anonymous visitor, and proposed reminder service. Windows/Python 3.13.7 target; Flask, SQLAlchemy, SQLite, HTML/CSS/JS, Bootstrap and Pytest.

## Requirements
| ID | Feature | Testable requirement |
|---|---|---|
| FR-01 | Registration | Valid name, normalized unique email and password of 15–128 characters create an account; invalid or duplicate input is rejected. |
| FR-02 | Login/logout | Valid credentials establish a session; invalid credentials do not; POST logout ends access. |
| FR-03 | Courses | Owner can create, list, edit and delete empty courses; nonempty course deletion is blocked. |
| FR-04 | Assignments | Owner can create, view, edit and delete assignments linked to an owned course. |
| FR-05 | Deadlines | Valid date-only deadlines are stored; incomplete tasks before today are overdue, today is due today, later is upcoming. |
| FR-06 | Priority/status | Only High, Medium, Low and Pending, In Progress, Completed are accepted; updates persist. |
| FR-07 | Dashboard | Counts match owned records; overdue overlaps incomplete statuses; completion is completed/total × 100 or zero when empty. |
| FR-08 | Search/filter/sort | Case-insensitive title/course search combines with course, priority and status filters; due-date sorting is deterministic. |
| FR-09 | Persistence | Records survive application restart using SQLite. |
| FR-10 | Calendar | Selected month displays owned assignments on their due dates; previous/next month navigation works. |
| FR-11 | Analytics | Status distribution and course completion rates match owned records, including empty courses. |
| FR-12 | Smart priority | Incomplete assignments receive deterministic explainable urgency scores; completed tasks are excluded; ties use due date then ID. |
| FR-13 | Theme | Light and dark themes are selectable and preference persists in the same browser. |
| FR-14 | Countdown | Incomplete tasks display days remaining, due today or days overdue; completed tasks display completed. |
| FR-15 | Email reminders | Opted-in users can receive a reminder for incomplete assignments due tomorrow; no duplicate reminder for the same assignment/date; opt-out suppresses delivery. Demo and SMTP approved; daily CLI run for assignments due tomorrow; verified email required for SMTP. |
| NFR-01 | Security | Passwords are hashed; protected routes require authentication; cross-user reads/writes are denied; state-changing requests require CSRF. |
| NFR-02 | Validation | Server rejects blank titles, invalid dates, invalid enum values and unauthorized course IDs; output is escaped. |
| NFR-03 | Responsive accessibility | At 375px and 1440px, core workflows remain usable; inputs have labels, keyboard focus is visible, status is not color-only. |
| NFR-04 | Integrity | Unique normalized emails and foreign keys are enforced; failed writes do not leave partial records. |
| NFR-05 | Reproducibility | Documented clean setup starts app; dependencies are recorded; secrets and personal databases excluded from Git. |
| NFR-06 | Maintainability | Separate configuration, models, routes, templates and tests; document business rules and limitations. |

## Proposed validation and business rules
- Name 1–100 characters, email up to 254, course name 1–100, course code up to 30, assignment title 1–150, description up to 2000. Trim text; reject whitespace-only required fields.
- Date-only deadlines use server local date; past dates are allowed. Ownership is derived through course.
- Proposed urgency score: deadline points 60 overdue/today, 50 tomorrow, 40 in 2–3 days, 25 in 4–7 days, 10 later; priority points 40 high, 25 medium, 10 low. Sum capped at 100. No ML or external AI API.
- Proposed email default: opt-in only, one reminder per assignment/due date, next calendar day, no credentials committed. See architecture.md and design-baseline-v3.md for CLI and delivery safeguards.
- No public deployment or production security guarantee is implied.

## Release gates
Core functionality and security first; approved enhancements remain in backlog until verified. Any deferral requires owner approval. All requirements are unimplemented/unverified at this phase.

## Approval 002 design note
Scoring formula and dual demo/SMTP modes approved. Historical note: business rules subsequently approved in Approval 003; see design-baseline-v3.md. No implementation or tests executed.

## Approval 003 additions
- FR-16: authenticated owner may delete their account after password confirmation and explicit confirmation; delete owned courses, assignments and reminder records atomically; end session. Other accounts unaffected.
- FR-17: real SMTP reminders require opt-in and verified email; signed expiring verification link, rate-limited requests, no GET mutation (GET confirmation then POST). Demo mode does not contact network.
- NFR-07: CI workflow runs tests on clean checkout with pinned dependencies; optional Codespaces configuration. Actual CI execution pending.
- Password reset excluded. Password length 15–128, scrypt; see security.md. No external tracking.
- Timezone: existing server-local calendar date retained unless owner approves proposed configurable IANA application timezone in Approval 004.

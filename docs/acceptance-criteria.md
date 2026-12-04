# StudyTrack — Acceptance Test Specification

All cases are planned, not executed. Use two isolated test accounts, temporary database, fixed reference date and mock mail transport.

- **AT-01 (FR-01):** Valid name, normalized unique email and password of 15–128 characters create an account; invalid or duplicate input is rejected. Expected result only; status: Not run.
- **AT-02 (FR-02):** Valid credentials establish a session; invalid credentials do not; POST logout ends access. Expected result only; status: Not run.
- **AT-03 (FR-03):** Owner can create, list, edit and delete empty courses; nonempty course deletion is blocked. Expected result only; status: Not run.
- **AT-04 (FR-04):** Owner can create, view, edit and delete assignments linked to an owned course. Expected result only; status: Not run.
- **AT-05 (FR-05):** Valid date-only deadlines are stored; incomplete tasks before today are overdue, today is due today, later is upcoming. Expected result only; status: Not run.
- **AT-06 (FR-06):** Only High, Medium, Low and Pending, In Progress, Completed are accepted; updates persist. Expected result only; status: Not run.
- **AT-07 (FR-07):** Counts match owned records; overdue overlaps incomplete statuses; completion is completed/total × 100 or zero when empty. Expected result only; status: Not run.
- **AT-08 (FR-08):** Case-insensitive title/course search combines with course, priority and status filters; due-date sorting is deterministic. Expected result only; status: Not run.
- **AT-09 (FR-09):** Records survive application restart using SQLite. Expected result only; status: Not run.
- **AT-10 (FR-10):** Selected month displays owned assignments on their due dates; previous/next month navigation works. Expected result only; status: Not run.
- **AT-11 (FR-11):** Status distribution and course completion rates match owned records, including empty courses. Expected result only; status: Not run.
- **AT-12 (FR-12):** Incomplete assignments receive deterministic explainable urgency scores; completed tasks are excluded; ties use due date then ID. Expected result only; status: Not run.
- **AT-13 (FR-13):** Light and dark themes are selectable and preference persists in the same browser. Expected result only; status: Not run.
- **AT-14 (FR-14):** Incomplete tasks display days remaining, due today or days overdue; completed tasks display completed. Expected result only; status: Not run.
- **AT-15 (FR-15):** Opted-in users can receive a reminder for incomplete assignments due tomorrow; no duplicate reminder for the same assignment/date; opt-out suppresses delivery. Demo and SMTP approved; daily CLI run for assignments due tomorrow; verified email required for SMTP. Expected result only; status: Not run.
- **AT-16 (NFR-01):** Passwords are hashed; protected routes require authentication; cross-user reads/writes are denied; state-changing requests require CSRF. Expected result only; status: Not run.
- **AT-17 (NFR-02):** Server rejects blank titles, invalid dates, invalid enum values and unauthorized course IDs; output is escaped. Expected result only; status: Not run.
- **AT-18 (NFR-03):** At 375px and 1440px, core workflows remain usable; inputs have labels, keyboard focus is visible, status is not color-only. Expected result only; status: Not run.
- **AT-19 (NFR-04):** Unique normalized emails and foreign keys are enforced; failed writes do not leave partial records. Expected result only; status: Not run.
- **AT-20 (NFR-05):** Documented clean setup starts app; dependencies are recorded; secrets and personal databases excluded from Git. Expected result only; status: Not run.
- **AT-21 (NFR-06):** Separate configuration, models, routes, templates and tests; document business rules and limitations. Expected result only; status: Not run.

## Additional boundary checks
- Yesterday/today/tomorrow and completed past-due assignment.
- Empty dashboard and course, combined filters, same-date sort ties.
- Cross-user GET and POST for course/assignment IDs; missing CSRF; logout; duplicate normalized email.
- Calendar month/year boundary; score ties; theme reload; mobile keyboard navigation.
- Email opt-out, completed task, repeated scheduler invocation, transport failure and no secret leakage. Mock delivery is not proof of real delivery.

## Approval 002 design note
Scoring formula and dual demo/SMTP modes approved. Historical note: business rules subsequently approved in Approval 003; see design-baseline-v3.md. No implementation or tests executed.

## Approval 003 additions (all not run)
- AT-22 / FR-16: wrong password, missing confirmation or CSRF rejects deletion; valid request removes only owner's data, including reminders, and ends session; rollback on failure.
- AT-23 / FR-17: expired/invalid token rejected; GET does not mutate; valid POST verifies account; opt-out/unverified SMTP reminder suppressed; demo makes no network calls; mocked SMTP and repeated job tests.
- AT-24 / NFR-07: clean checkout CI installs pinned dependencies and runs tests; record actual run URL/status, not predicted success.
- AT-01: 14 characters rejected; 15 accepted; 129 rejected. AT-16: rate limit, generic errors, POST logout, owner isolation, session settings. AT-18: verify 375 and 1440px, keyboard focus and text alternatives in both themes. AT-05: yesterday/today/tomorrow and completed override with injected date.

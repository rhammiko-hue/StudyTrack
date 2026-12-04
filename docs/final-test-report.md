# Final testing report — 4 December 2026

## Evidence and scope
Engineering Approval 005 authorized testing. Results below are based on actual terminal and browser screenshots supplied by the owner; no new tests were run during documentation.

| Check | Observed result |
|---|---|
| Python compilation, v4 | Passed |
| Jinja parsing, v4 | 14 templates parsed |
| Isolated logic tests, v4 | 14 passed, 0.09 s |
| Initial full suite, generation environment | Blocked at collection: missing Flask; installation blocked by DNS |
| Codespaces dependency installation and full suite | 16 passed, 1.54 s |
| Post-redesign full suite | 16 passed, 1.19 s |
| GitHub Actions run #1, main, cd1c78d | Success, 21 s |

## Automated coverage
The v4 suite contains eight high-priority urgency boundary cases, three overdue boundary cases, completed-task exclusion, empty analytics and ranking tie behavior (14 cases). Two application tests cover unauthenticated dashboard redirect, registration/login, scrypt hash, course and assignment creation, six authenticated page responses, cross-user assignment read/delete and foreign course rejection, and missing-CSRF registration rejection. The workflow test disables CSRF and rate limiting; a separate test enables CSRF. This is not exhaustive security coverage.

## Manual evidence
| Behavior | Observed evidence | Status |
|---|---|---|
| Login and dashboard | Authenticated fictional student workspace | Observed |
| Course list | Three courses | Observed |
| Assignments | Six records, status and priority labels, countdowns | Observed |
| Dashboard | 6 total, 2 completed, 2 pending, 2 in progress, 1 overdue; 33% complete | Observed, consistent |
| Priority | Overdue high-priority Database Design at 100/100 | Observed, consistent |
| Calendar | December 2026, six assignment titles on corresponding dates | Observed |
| Analytics | Status counts 2 each; course completion 0/2, 1/2, 1/2 | Observed, consistent |
| Theme | Light and dark analytics screenshots | Observed |
| Search/filter/sort | Controls visible; results not demonstrated | Partial |
| Edit/delete, persistence across restart, account deletion | Not independently demonstrated | Pending |
| Mobile/accessibility, rate limits, full CSRF/ownership coverage | Not exhaustively verified | Pending |
| Demo reminder deduplication, verified SMTP, scheduler, concurrent changes | No execution evidence supplied | Pending |

Overdue is a subset of incomplete assignments, not an extra status. No minute-level deadlines are supported. CI success is based on the supplied Actions screenshot; detailed runner logs were not inspected. The passing tests do not prove absence of defects.

## Release assessment
Suitable as a tested academic demonstration of the observed workflows, not certified production-ready. Expand tests for invalid login, all mutation routes, reminder eligibility and deduplication, calendar boundaries, and mobile keyboard accessibility before production use. Review session/token identity reuse and reminder eligibility races before deployment. These are potential risks, not verified exploits. No live SMTP delivery is claimed.

# StudyTrack — User Stories and Acceptance Criteria

Updated after Approval 003; all criteria pending execution. P0 = core/security, P1 = approved enhancement.

## US-01 — Registration
**Requirement:** FR-01 | **Priority:** P0

As a student, I want registration to work reliably so that academic information remains useful and trustworthy.

**Given** an appropriate test account and fixture (including invalid or empty cases where relevant), **when** the registration workflow is exercised, **then** valid name, normalized unique email and password of 15–128 characters create an account; invalid or duplicate input is rejected.

Acceptance test: AT-01.

## US-02 — Login/logout
**Requirement:** FR-02 | **Priority:** P0

As a student, I want login/logout to work reliably so that academic information remains useful and trustworthy.

**Given** an appropriate test account and fixture (including invalid or empty cases where relevant), **when** the login/logout workflow is exercised, **then** valid credentials establish a session; invalid credentials do not; POST logout ends access.

Acceptance test: AT-02.

## US-03 — Courses
**Requirement:** FR-03 | **Priority:** P0

As a student, I want courses to work reliably so that academic information remains useful and trustworthy.

**Given** an appropriate test account and fixture (including invalid or empty cases where relevant), **when** the courses workflow is exercised, **then** owner can create, list, edit and delete empty courses; nonempty course deletion is blocked.

Acceptance test: AT-03.

## US-04 — Assignments
**Requirement:** FR-04 | **Priority:** P0

As a student, I want assignments to work reliably so that academic information remains useful and trustworthy.

**Given** an appropriate test account and fixture (including invalid or empty cases where relevant), **when** the assignments workflow is exercised, **then** owner can create, view, edit and delete assignments linked to an owned course.

Acceptance test: AT-04.

## US-05 — Deadlines
**Requirement:** FR-05 | **Priority:** P0

As a student, I want deadlines to work reliably so that academic information remains useful and trustworthy.

**Given** an appropriate test account and fixture (including invalid or empty cases where relevant), **when** the deadlines workflow is exercised, **then** valid date-only deadlines are stored; incomplete tasks before today are overdue, today is due today, later is upcoming.

Acceptance test: AT-05.

## US-06 — Priority/status
**Requirement:** FR-06 | **Priority:** P0

As a student, I want priority/status to work reliably so that academic information remains useful and trustworthy.

**Given** an appropriate test account and fixture (including invalid or empty cases where relevant), **when** the priority/status workflow is exercised, **then** only High, Medium, Low and Pending, In Progress, Completed are accepted; updates persist.

Acceptance test: AT-06.

## US-07 — Dashboard
**Requirement:** FR-07 | **Priority:** P0

As a student, I want dashboard to work reliably so that academic information remains useful and trustworthy.

**Given** an appropriate test account and fixture (including invalid or empty cases where relevant), **when** the dashboard workflow is exercised, **then** counts match owned records; overdue overlaps incomplete statuses; completion is completed/total × 100 or zero when empty.

Acceptance test: AT-07.

## US-08 — Search/filter/sort
**Requirement:** FR-08 | **Priority:** P0

As a student, I want search/filter/sort to work reliably so that academic information remains useful and trustworthy.

**Given** an appropriate test account and fixture (including invalid or empty cases where relevant), **when** the search/filter/sort workflow is exercised, **then** case-insensitive title/course search combines with course, priority and status filters; due-date sorting is deterministic.

Acceptance test: AT-08.

## US-09 — Persistence
**Requirement:** FR-09 | **Priority:** P0

As a student, I want persistence to work reliably so that academic information remains useful and trustworthy.

**Given** an appropriate test account and fixture (including invalid or empty cases where relevant), **when** the persistence workflow is exercised, **then** records survive application restart using SQLite.

Acceptance test: AT-09.

## US-10 — Calendar
**Requirement:** FR-10 | **Priority:** P1

As a student, I want calendar to work reliably so that academic information remains useful and trustworthy.

**Given** an appropriate test account and fixture (including invalid or empty cases where relevant), **when** the calendar workflow is exercised, **then** selected month displays owned assignments on their due dates; previous/next month navigation works.

Acceptance test: AT-10.

## US-11 — Analytics
**Requirement:** FR-11 | **Priority:** P1

As a student, I want analytics to work reliably so that academic information remains useful and trustworthy.

**Given** an appropriate test account and fixture (including invalid or empty cases where relevant), **when** the analytics workflow is exercised, **then** status distribution and course completion rates match owned records, including empty courses.

Acceptance test: AT-11.

## US-12 — Smart priority
**Requirement:** FR-12 | **Priority:** P1

As a student, I want smart priority to work reliably so that academic information remains useful and trustworthy.

**Given** an appropriate test account and fixture (including invalid or empty cases where relevant), **when** the smart priority workflow is exercised, **then** incomplete assignments receive deterministic explainable urgency scores; completed tasks are excluded; ties use due date then ID.

Acceptance test: AT-12.

## US-13 — Theme
**Requirement:** FR-13 | **Priority:** P1

As a student, I want theme to work reliably so that academic information remains useful and trustworthy.

**Given** an appropriate test account and fixture (including invalid or empty cases where relevant), **when** the theme workflow is exercised, **then** light and dark themes are selectable and preference persists in the same browser.

Acceptance test: AT-13.

## US-14 — Countdown
**Requirement:** FR-14 | **Priority:** P1

As a student, I want countdown to work reliably so that academic information remains useful and trustworthy.

**Given** an appropriate test account and fixture (including invalid or empty cases where relevant), **when** the countdown workflow is exercised, **then** incomplete tasks display days remaining, due today or days overdue; completed tasks display completed.

Acceptance test: AT-14.

## US-15 — Email reminders
**Requirement:** FR-15 | **Priority:** P1

As a student, I want email reminders to work reliably so that academic information remains useful and trustworthy.

**Given** an appropriate test account and fixture (including invalid or empty cases where relevant), **when** the email reminders workflow is exercised, **then** opted-in users can receive a reminder for incomplete assignments due tomorrow; no duplicate reminder for the same assignment/date; opt-out suppresses delivery. Demo and SMTP approved; daily CLI run for assignments due tomorrow; verified email required for SMTP.

Acceptance test: AT-15.

## US-16 — Security
**Requirement:** NFR-01 | **Priority:** P0

As a project owner, I want security to work reliably so that academic information remains useful and trustworthy.

**Given** an appropriate test account and fixture (including invalid or empty cases where relevant), **when** the security workflow is exercised, **then** passwords are hashed; protected routes require authentication; cross-user reads/writes are denied; state-changing requests require CSRF.

Acceptance test: AT-16.

## US-17 — Validation
**Requirement:** NFR-02 | **Priority:** P0

As a project owner, I want validation to work reliably so that academic information remains useful and trustworthy.

**Given** an appropriate test account and fixture (including invalid or empty cases where relevant), **when** the validation workflow is exercised, **then** server rejects blank titles, invalid dates, invalid enum values and unauthorized course IDs; output is escaped.

Acceptance test: AT-17.

## US-18 — Responsive accessibility
**Requirement:** NFR-03 | **Priority:** P0

As a project owner, I want responsive accessibility to work reliably so that academic information remains useful and trustworthy.

**Given** an appropriate test account and fixture (including invalid or empty cases where relevant), **when** the responsive accessibility workflow is exercised, **then** at 375px and 1440px, core workflows remain usable; inputs have labels, keyboard focus is visible, status is not color-only.

Acceptance test: AT-18.

## US-19 — Integrity
**Requirement:** NFR-04 | **Priority:** P0

As a project owner, I want integrity to work reliably so that academic information remains useful and trustworthy.

**Given** an appropriate test account and fixture (including invalid or empty cases where relevant), **when** the integrity workflow is exercised, **then** unique normalized emails and foreign keys are enforced; failed writes do not leave partial records.

Acceptance test: AT-19.

## US-20 — Reproducibility
**Requirement:** NFR-05 | **Priority:** P0

As a project owner, I want reproducibility to work reliably so that academic information remains useful and trustworthy.

**Given** an appropriate test account and fixture (including invalid or empty cases where relevant), **when** the reproducibility workflow is exercised, **then** documented clean setup starts app; dependencies are recorded; secrets and personal databases excluded from Git.

Acceptance test: AT-20.

## US-21 — Maintainability
**Requirement:** NFR-06 | **Priority:** P0

As a project owner, I want maintainability to work reliably so that academic information remains useful and trustworthy.

**Given** an appropriate test account and fixture (including invalid or empty cases where relevant), **when** the maintainability workflow is exercised, **then** separate configuration, models, routes, templates and tests; document business rules and limitations.

Acceptance test: AT-21.

## Approval 002 design note
Scoring formula and dual demo/SMTP modes approved. Historical note: business rules subsequently approved in Approval 003; see design-baseline-v3.md. No implementation or tests executed.

## US-22 — Account deletion (FR-16, AT-22, P0)
As a student I want to delete my account and its data. Given an authenticated owner, when they submit valid password and confirmation, then owned data is deleted atomically and the session ends; wrong password or missing confirmation leaves data intact.
## US-23 — Email verification (FR-17, AT-23, P1)
As a student I want reminders sent only to my verified address. Given an unverified account, when SMTP reminders run, then no mail reminder is sent; valid unexpired verification plus consent permits eligibility.
## US-24 — Reproducible verification (NFR-07, AT-24, P0)
As a reviewer I want clean-checkout tests. Given pinned dependencies and a fresh checkout, when CI runs, then it reports actual test outcomes.

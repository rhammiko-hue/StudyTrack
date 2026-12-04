# P07: Independent Architecture and Security Review (Provisional)

## 0. Scope and Access Disclosure

**The only attachment I can see is the P07 review brief itself.** I cannot access the requirements specification, architecture document, database schema, security specification, Smart Priority Engine algorithm, data protection rules, or any ChatGPT output.

This affects what I can responsibly claim:

- I **cannot** confirm or refute any defect in the actual designs, and I have not invented any.
- Findings below are **Confirmed (from the brief)** or **Potential risk** (typical for this stack and scope, unverified against your documents).
- Sections 4 and 6 are limited to what the brief supports.

Please attach the missing documents for a full review. I am also taking today's date as December 4, 2026, so correct me if the deadline differs.

---

## 1. Executive Assessment

**Strengths (from the brief)**
- The stack is sensible and beginner-appropriate: Flask, SQLAlchemy, SQLite and Pytest.
- Human approval gates exist, and the CSV exclusion shows scope discipline.
- Security and testing are named as first-class concerns, and the scoring algorithm is a rule-based, deterministic design that can be tested.

**Weaknesses (from the brief)**
- The scope is 15 features for a beginner, and the submission deadline is **tomorrow (Dec 5)**.
- No local environment is defined, so there is no stated way to run or test code.
- Email, scheduling and a public repository combine into the highest-risk area (secrets, duplicates, abuse).
- The data protection rules are unapproved, yet they affect the schema and email design.
- Some requirements are bundled or unmeasurable.

---

## 2. Architecture and Security Findings

**F-01 | Critical | Confirmed**
- **Affected:** Review inputs
- **Issue:** The design documents were not provided.
- **Consequence:** No design-level verdict is valid.
- **Correction:** Attach all documents, or paste them as text.
- **Verification:** I can quote each document back in the review.
- **Human approval:** No.

**F-02 | Critical | Confirmed**
- **Affected:** Approved Features 1–15, deadline
- **Issue:** 15 features, with auth, email, charts and calendar, cannot be built, tested and secured in about one day by a beginner, even with AI assistance.
- **Consequence:** An incomplete, untested or insecure submission.
- **Correction:** Tier the features (see Section 5). Features 1–9 are the core, and 10–15 are completed only if time allows. Any deferral of an approved feature **must be explicitly approved and documented**, not silently dropped. Also check whether an extension is possible.
- **Verification:** A signed-off scope list exists before coding starts.
- **Human approval:** **Yes.**

**F-03 | High | Confirmed**
- **Affected:** Project context (no local environment)
- **Issue:** No stated place to run the app and Pytest.
- **Consequence:** Untested AI-generated code is submitted, and bugs surface at the deadline.
- **Correction:** Use GitHub Codespaces (browser-based) and GitHub Actions to run Pytest on every push. Pin dependencies in `requirements.txt`.
- **Verification:** A green CI run on a clean checkout.
- **Human approval:** Yes (choice of environment).

**F-04 | High | Confirmed inconsistency, plus potential risk**
- **Affected:** Feature 15 and review item 12
- **Issue:** The review scope lists "email verification," but it is not among the 15 approved features, so it is either missing or silently implied. Reminder emails also need a scheduler, and free hosting often has none.
- **Consequence:** Scope creep, or unverified email addresses receiving mail (an abuse vector).
- **Correction:** Decide explicitly whether verification is in scope. Default to **demo mode** (emails written to the console or a database table). Keep real SMTP optional and off by default. Trigger reminders via a CLI command or a manual "run reminders" action rather than a background daemon.
- **Verification:** Tests with a mocked SMTP backend, plus a test that demo mode makes no network calls.
- **Human approval:** **Yes.**

**F-05 | High | Potential risk**
- **Affected:** Feature 15 and GitHub publication
- **Issue:** Duplicate reminder prevention is not described in the brief.
- **Consequence:** Users get repeated emails on every run.
- **Correction:** A `reminder_log` table with a unique constraint on (assignment_id, reminder_type, target_deadline), checked and written transactionally.
- **Verification:** Run the reminder job twice and assert exactly one record and one email.
- **Human approval:** No.

**F-06 | High | Potential risk**
- **Affected:** Public GitHub repository
- **Issue:** Secrets or personal data could be committed.
- **Consequence:** Credential leak (SECRET_KEY, SMTP password), or a committed `.db` file containing user data.
- **Correction:** Add `.gitignore` (`.env`, `*.db`, `instance/`, `__pycache__`) *before the first commit*. Commit only `.env.example` with placeholders. Load secrets from environment variables, and fail to start in production if `SECRET_KEY` is unset. Enable GitHub secret scanning.
- **Verification:** `git ls-files` shows no secrets or database files, plus a secret-scan check in CI.
- **Human approval:** No.

**F-07 | Medium | Confirmed**
- **Affected:** Data protection rules (pending)
- **Issue:** Unapproved rules affect the user table, email handling, deletion and logging, but implementation is about to begin.
- **Consequence:** Schema rework mid-build.
- **Correction:** Approve a minimal rule set (Section 3) *before* writing models.
- **Verification:** The approved rules map to schema fields and tests.
- **Human approval:** **Yes.**

**F-08 | Medium | Confirmed**
- **Affected:** Feature 9 ("Responsive interface and security")
- **Issue:** It bundles two unrelated, unmeasurable requirements.
- **Consequence:** There is no pass/fail criterion.
- **Correction:** Split it into concrete criteria (Section 4).
- **Verification:** Each criterion has a test or a checklist item.
- **Human approval:** Yes.

**F-09 | Medium | Potential risk**
- **Affected:** Features 4, 12 and 14 (deadlines and the priority engine)
- **Issue:** Typical edge cases are often unspecified:
  - Time zones and whether the due date is a date or a datetime.
  - Whether completed items can be overdue.
  - Past due dates at creation.
  - Ties in scores.
  - Null or very distant dates.
- **Consequence:** Inconsistent overdue and score results between server and client countdowns.
- **Correction:** Store UTC, define "overdue" as `now > due AND status != completed`, and compute it server-side. The countdown in JavaScript is display-only. Inject the clock into the engine so it can be tested.
- **Verification:** Boundary tests at exactly due time, one second either side, and midnight and DST transitions. The engine stays as approved, and I am only adding test cases.
- **Human approval:** No (tests only).

**F-10 | Medium | Potential risk (core security checklist)**
These are standard risks for Flask apps, to verify once I see the designs:
- **Authorization (IDOR):** Every query must filter by `current_user.id`. Test that user B gets 404 on user A's assignment and course.
- **CSRF:** Use Flask-WTF `CSRFProtect` on all state-changing requests, including logout and delete (POST only).
- **Passwords:** Use Werkzeug's `generate_password_hash` (scrypt or PBKDF2). Never roll your own or use MD5/SHA.
- **Sessions:** Set `HttpOnly`, `SameSite=Lax`, and `Secure` in production. Regenerate the session on login. Use generic login errors and rate limiting (Flask-Limiter).
- **SQLi:** Use SQLAlchemy ORM or bound parameters only, with no string-built SQL.
- **XSS:** Keep Jinja autoescape on, and never use `|safe` on user content. Escape data passed into chart or calendar JavaScript (use `tojson`).
- **Validation:** Server-side length, type and enum checks. Never trust client-side checks.
- **Open redirect:** Validate the `next` parameter after login.
- **Human approval:** No.

**F-11 | Low | Potential risk**
- **Affected:** Dependencies
- **Issue:** Unpinned packages hurt reproducibility.
- **Correction:** Pin versions, and run `pip-audit` in CI.
- **Verification:** A clean-environment install succeeds.
- **Human approval:** No.

**F-12 | Low | Potential risk**
- **Affected:** Features 10, 11 and 13 (interface)
- **Issue:** Accessibility is not mentioned in the brief.
- **Correction:** Check color contrast in both themes, use labeled form fields, give charts a text or table alternative, and provide a keyboard-navigable calendar.
- **Verification:** A Lighthouse or axe run, plus a manual keyboard pass.
- **Human approval:** No.

---

## 3. Revised Data Protection Recommendations (for your approval)

These are general recommendations, not a critique of your pending rules, which I have not seen.

1. **Minimize data.** Collect only email, display name (optional) and password hash. Do not collect student IDs, phone numbers or institution details.
2. **Password rules.** Use a minimum of 10–12 characters with no forced complexity (per NIST guidance). Reject a small list of common passwords. Allow long passphrases.
3. **Passwords are only ever stored hashed.** Never log them or email them.
4. **Account deletion.** Provide a "delete my account" action that cascades to courses, assignments and reminder logs. The brief doesn't mention it, but it is cheap to build and strong for a data protection argument.
5. **Email use.** Use the email address only for login and reminders, with a per-user opt-in or opt-out toggle. No third-party sharing.
6. **Logging.** Never log passwords, tokens or full assignment content. Mask emails in logs.
7. **Repository.** Use fictional seed or demo data only, and never real student data.
8. **Retention.** Document that data lives only in the local SQLite file, with no analytics or trackers.

**Tradeoffs:** Stronger rules (email verification, rate limiting, deletion) cost build time against a one-day deadline. If forced to choose, prioritize items 2, 3, 6 and 7, which are cheap. Items 4 and 5 are small additions. Email verification is the most expensive, so default to demo mode unless real emailing is required.

---

## 4. Requirements Traceability Review

I cannot trace against your acceptance criteria, but from the brief:

- **Missing:** Email verification (or an explicit exclusion), account deletion, password reset (decide whether it's in or out), and non-functional requirements (performance, browser support).
- **Insufficiently testable:** "Secure", "responsive", "minimal", and "smart". Replace them with measurable criteria, for example:
  - Responsive: no horizontal scroll at 360px, 768px and 1280px.
  - Secure: every item in F-10 has a passing test.
  - Dark mode: contrast of at least 4.5:1 in both themes.
  - Priority engine: a table of input and expected score cases.
- **Needs a traceability matrix:** One row per feature, with columns for requirement ID, design element, test ID and status. I can draft it once the documents are available.

---

## 5. Implementation Roadmap

Given the Dec 5 deadline, this order protects the core and treats later tiers as stretch goals (each deferral needs your approval):

1. **Decisions (before coding):** Approve scope tiers, data protection rules, and the email mode.
2. **Repository and environment:** `.gitignore`, `.env.example`, Codespaces, pinned `requirements.txt`, and CI running Pytest.
3. **Models and app factory:** Users, courses and assignments with foreign keys and constraints.
4. **Authentication** (Feature 1) with CSRF, hashing and session settings, plus tests.
5. **Courses and assignments CRUD** (Features 2, 3 and 8) with ownership checks and IDOR tests.
6. **Status, priority and overdue logic** (Features 4 and 5) with boundary tests.
7. **Dashboard, search, filter and sort** (Features 6 and 7).
8. **Responsive UI and dark/light modes** (Features 9 and 13).
9. **Smart Priority Engine** (Feature 12), implemented exactly as approved, with edge-case tests.
10. **Countdowns, calendar and charts** (Features 14, 10 and 11).
11. **Email, demo mode first** (Feature 15), then optional SMTP, with the duplicate-prevention test.
12. **Final pass:** README, security checklist, secret scan, and a clean-clone run.

**Rule:** Do not start a step until the previous step's tests pass.

---

## 6. AI Engineering Evaluation

I cannot assess the ChatGPT-generated documents, so I am limiting this to process risks visible in the brief:

- **Single-source risk:** The designs came from one AI, and nothing shows they were checked against authoritative sources (Flask, OWASP). This review should be treated as one input, not final truth, since I can also be wrong.
- **Unapproved rules in play:** The data protection rules are pending while implementation is imminent.
- **Prompt engineering:** Give each task a narrow, explicit prompt with the expected output format and the known constraints.
- **Context engineering:** Keep a single source-of-truth specification and feed only the relevant parts into each prompt. Don't rely on long chat memory.
- **Specification engineering:** Write every requirement with an ID and a measurable acceptance test.
- **Loop engineering:** Run a tight cycle of generate, run tests in CI, review failures, then fix. Never accept code that hasn't run.
- **Human oversight:** You approve each gate. Read security-relevant code (auth, queries, email) yourself, even at a basic level, because you must be able to explain it in your submission.

---

## 7. Final Architecture Verdict

**Revise Before Implementation (provisional).**

I cannot approve designs I haven't seen. Conditions before implementation begins:

1. Provide the design documents so I can complete the review.
2. Approve a tiered scope given the Dec 5 deadline, and consider requesting an extension.
3. Approve the data protection rules (Section 3).
4. Decide the email mode and whether verification is in scope.
5. Set up the repository hygiene and CI (F-03 and F-06) before the first commit.

I can turn this into a full review with a traceability matrix once the documents are attached.
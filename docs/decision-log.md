# Engineering Decision Log

## D001 — Owner approval
Approved: secure auth, courses, assignments, overdue detection, priority/status, dashboard, search/filter/sort, SQLite, responsive security, calendar, charts, smart priority, themes, countdowns, email notifications. Excluded: CSV export. Selected minimal UI and Flask/SQLite architecture. Source: ENGINEERING APPROVAL 001 in conversation.

## Pending decisions
D002: email provider, reminder timing and scheduler; D003: proposed validation limits, course deletion policy and urgency formula; D004: detailed design and independent Claude review. No implementation authorized yet.

## D002 — Engineering Approval 002
Owner approved scoring formula and both demo/SMTP modes; requested revision of data protection rules without specifying changes. Design authorized; implementation not authorized. Revised rules in security.md are proposals. Claude review pending.

## D003 — Engineering Approval 003
Owner approved all 15 feature groups core-first, revised protection rules, account deletion, verified email for SMTP, GitHub Actions, optional Codespaces, password reset exclusion and calendar-date deadlines. Claude twice reported missing attachments; review remains provisional. Proposed configurable timezone and proceeding despite incomplete document review require Approval 004. No implementation authorized.

## Approval 004 — 2026-12-04
Owner authorizes implementation, server-local calendar date, accepts incomplete independent document review. No feature deferrals authorized. Formal testing requires separate approval.

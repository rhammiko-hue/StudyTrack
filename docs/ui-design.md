# UI design — minimal productivity workspace
Approved direction: minimal, light/dark, teal accent, neutral backgrounds, clear typography. Proposed palette light #fafaf9/#292524/#0f766e; dark #171717/#fafaf9/#5eead4. Verify contrast in both modes. Bootstrap responsive grid with custom CSS; no external font required.

## Wireframes (conceptual, not application screenshots)
```text
Desktop
+-------------+-----------------------------------------+
| StudyTrack  | My workspace             + Assignment   |
| Overview    | Total | Pending | In progress | Done   |
| Assignments | Overdue | Completion progress           |
| Courses     | Focus next (score, reason, countdown)   |
| Calendar    | Upcoming deadlines                      |
| Analytics   |                                         |
| Settings    |                                         |
+-------------+-----------------------------------------+
Mobile
+-----------------------+
| StudyTrack   Menu     |
| My workspace          |
| Total      Completed  |
| Pending    Overdue    |
| Focus next            |
| Assignment cards      |
+-----------------------+
```

| Screen | Controls and states |
|---|---|
| Login/register | Labeled fields, password guidance, generic login errors |
| Dashboard | Five counts, completion bar, ranked incomplete tasks, empty-state CTA |
| Courses | Cards, add/edit/delete, explain blocked deletion |
| Assignments | Search, combined filters, sort, status/priority text badges, countdown, details/edit/delete |
| Assignment form | Owned course selector, title, description, date, priority, status; inline errors |
| Calendar | Previous/next month, day cells, mobile agenda alternative, links to owned details |
| Analytics | Status distribution and course progress chart plus accessible numeric table |
| Settings | Theme switch, reminder opt-in, verification status, demo/SMTP mode explanation |
| Errors | 400/403/404/500 friendly messages without stack traces |

Keyboard navigation, visible focus, semantic headings, labeled controls, text status not color alone, responsive cards/tables, confirmation for destructive actions. Test at 375 and 1440 px and both themes. Theme localStorage with safe fallback if unavailable. No real user data in screenshots. Chart failure must not hide numeric statistics.

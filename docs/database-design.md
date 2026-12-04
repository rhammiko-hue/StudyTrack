# Database design — proposed schema
```mermaid
erDiagram
 USER ||--o{ COURSE : owns
 COURSE ||--o{ ASSIGNMENT : contains
 ASSIGNMENT ||--o{ REMINDER : tracks
 USER { int id PK
 string name
 string email UK
 string password_hash
 boolean reminders_enabled
 datetime email_verified_at
 }
 COURSE { int id PK
 int user_id FK
 string name
 string code
 }
 ASSIGNMENT { int id PK
 int course_id FK
 string title
 string description
 date due_date
 string priority
 string status
 datetime created_at
 datetime updated_at
 }
 REMINDER { int id PK
 int assignment_id FK
 date due_date
 string mode
 string state
 datetime created_at
 datetime sent_at
 }
```

| Table | Constraints and indexes |
|---|---|
| users | Unique normalized email, required name/hash, reminders_enabled false by default; nullable verified timestamp |
| courses | Required user FK, name 1–100, optional code <=30; index user_id |
| assignments | Required course FK, title 1–150, description <=2000, date not null, CHECK priority/status enums; index course_id/due_date |
| reminders | Required assignment FK, unique (assignment_id,due_date,mode), mode demo/smtp, state reserved/simulated/sent/failed/uncertain; timestamps UTC |

Enable SQLite foreign_keys on every connection. Course deletion RESTRICT while assignments exist; assignment deletion cascades reminder records (proposed). Never accept user_id from form. Scope assignments by join to courses.user_id. Use transactions and rollback on integrity errors; handle concurrent duplicate registration and reminder reservation. Store calendar dates without timezone; timestamps UTC. No password plaintext, SMTP secrets or email body in reminder table. Test with temporary SQLite files and foreign keys enabled. Schema changes before release may use a fresh disposable database; never silently delete user data. Email verification token is proposed as signed expiring token, no plaintext token persisted. Schema approved in principle; account deletion transaction added in Approval 003.

Account deletion: explicit transaction deletes owned reminder rows and assignments before courses and user; preserve RESTRICT on normal course deletion. Roll back all changes on failure. No cross-account cascade.

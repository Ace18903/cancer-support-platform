# Database design (draft)

```mermaid
erDiagram
  USER ||--o{ APPOINTMENT : owns
  USER ||--o{ MEDICATION : owns
  USER ||--o{ SYMPTOM : owns
  USER ||--o{ QUESTION : owns
  USER ||--o{ JOURNAL_ENTRY : owns
  USER ||--o{ CHECK_IN : owns
```

- USER: id, email (unique), password_hash, display_name (optional),
  adult_confirmed_at, consent_at, created_at
- Every other table: id, user_id (required), created_at
- APPOINTMENT: title, starts_at, location, notes
- MEDICATION: name, instructions (as entered by the patient)
- SYMPTOM: description, observed_at
- QUESTION: text, answered
- JOURNAL_ENTRY: body
- CHECK_IN: mood (optional), note (optional)

Rules: deleting a user deletes all their records.
Store times in UTC.

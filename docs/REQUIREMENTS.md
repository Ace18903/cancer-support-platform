# Requirements (MVP)

## Scope
- Users: adults (18+) living with cancer
- Language: English
- Assumed country: Tunisia

## Must have
1. Register, log in, log out
2. Delete account and all personal data
3. Manage appointments and medications
4. Record symptoms and questions for the doctor
5. Private journal and optional emotional check-in
6. Support and crisis page, always visible
7. Simple dashboard

## Should have
- Plain-language explanations of medical terms (AI)
- Summaries of text documents (AI)
- Personal goals

## Later
Emotional AI chat, photos, letters, OCR, RAG, caregiver access

## Non-functional
- Users can access only their own data
- Passwords are hashed; no health data in logs
- Works without AI
- Responsive and accessible (target: WCAG 2.2 AA)
- Synthetic data only

## Safety
- No diagnosis, prognosis or treatment advice
- Crisis resources must be verified before release

## Done when
A user can register, manage their own data, delete it,
and cannot see anyone else's. Tests prove it.

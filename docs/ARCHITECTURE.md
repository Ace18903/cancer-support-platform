# Architecture

A modular monolith: one backend application split into modules.

```mermaid
flowchart LR
  U[Browser: React] -->|HTTPS, JSON| A[FastAPI]
  A -->|SQL| D[(PostgreSQL)]
  A -.->|optional| O[Ollama]
```

- The browser never talks to the database or the AI directly.
- The backend checks identity and ownership on every request.
- If Ollama is down, everything except AI features still works.

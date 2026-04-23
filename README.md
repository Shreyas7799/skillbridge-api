
# SkillBridge Backend API

## Overview

This is a FastAPI-based backend system for managing institutions, batches, sessions, and attendance tracking.

It supports role-based access for:

* Trainers
* Students
* Institutions
* Programme Managers

---

## Tech Stack

* FastAPI
* SQLAlchemy
* SQLite (can switch to PostgreSQL)
* JWT Authentication
* Pytest

---

## Setup Instructions

```bash
git clone https://github.com/Shreyas7799/skillbridge-api.git
cd skillbridge-api
pip install -r requirements.txt
uvicorn src.main:app --reload
```

API runs at:
[http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)

---

## Authentication

### Signup

```bash
curl -X POST http://127.0.0.1:8000/auth/signup \
-H "Content-Type: application/json" \
-d '{
  "name": "Test",
  "email": "test@test.com",
  "password": "1234",
  "role": "trainer"
}'
```

### Login

```bash
curl -X POST http://127.0.0.1:8000/auth/login \
-H "Content-Type: application/json" \
-d '{
  "email": "test@test.com",
  "password": "1234"
}'
```

Use token in headers:

```
Authorization: Bearer <token>
```

---

## Core Features

### Batch Management

* Create batch
* Generate invite token
* Join batch

### Session Management

* Trainers create sessions

### Attendance

* Students mark attendance
* Validation ensures student belongs to batch

### Summary APIs

* Batch summary
* Institution summary
* Programme summary

---

## Running Tests

```bash
python -m pytest
```

---

## Design Decisions

* JWT used for stateless authentication
* Role-based access enforced via dependencies
* Modular structure (routes, models, schemas)
* SQLite used for simplicity (can scale to PostgreSQL)

---

## Notes

* Swagger UI is available for testing endpoints
* Handles invalid tokens, unauthorized access, and validation errors
* Uses Pydantic for request validation

---

## API Endpoints (Summary)

| Endpoint                       | Description        |
| ------------------------------ | ------------------ |
| POST /auth/signup              | Register user      |
| POST /auth/login               | Login              |
| POST /batches                  | Create batch       |
| POST /batches/{id}/invite      | Generate invite    |
| POST /batches/join             | Join batch         |
| POST /sessions                 | Create session     |
| POST /attendance/mark          | Mark attendance    |
| GET /batches/{id}/summary      | Batch report       |
| GET /institutions/{id}/summary | Institution report |

---

## Deployment

Can be deployed using:

* Render
* Railway
* AWS / Docker

---

## Author

Shreyas Desai

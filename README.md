# study-tracker
![CI](https://github.com/packchison/study-tracker/actions/workflows/ci.yml/badge.svg)

A REST API for recording study questions and tracking learning progress.
Users can log whether they answered correctly and how long it took, and get accuracy statistics.

## Features
- JWT authentication (login with email and password)
- Users can only access their own data (other users' resources return 404)
- Statistics endpoint: accuracy rate, total and average study time
- 21 automated tests with pytest, using a separate test database

## Tech Stack
FastAPI, PostgreSQL, SQLAlchemy 2.0, Pydantic v2, Alembic, pytest, PyJWT, Argon2 (password hashing)

## Setup
1. Create two PostgreSQL databases: `study_tracker` and `study_tracker_test`
2. Copy `.env.example` to `.env` and fill in the values
3. `pip install -r requirements.txt`
4. `alembic upgrade head`
5. `uvicorn app.main:app --reload`

Then open http://localhost:8000/docs for the interactive API documentation.

Generate a secret key: `python -c "import secrets; print(secrets.token_hex(32))"`

## Running Tests

```bash
python -m pytest
```

Tests require a separate database named `study_tracker_test`.

The tests create and drop tables in that database. Your main database is never touched.

## API Endpoints
| Method | Path | Auth | Description |
|---|---|---|---|
| POST | /api/v1/users/ | No | Register a user |
| POST | /api/v1/auth/login | No | Log in and get an access token |
| GET | /api/v1/users/me | Yes | Get the current user |
| GET, POST | /api/v1/questions/ | Yes | List / create questions |
| GET, PUT, PATCH, DELETE | /api/v1/questions/{id} | Yes | Read / update / delete a question |
| GET, POST | /api/v1/learning_records/ | Yes | List / create learning records |
| GET | /api/v1/learning_records/stats/ | Yes | Accuracy and study-time statistics |
| GET, PATCH, DELETE | /api/v1/learning_records/{id} | Yes | Read / update / delete a record |
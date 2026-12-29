# API Test Report

## Project

FastAPI Backend API

## 1. Tested Endpoints

| Method | Endpoint   | Expected Result |
| ------ | ---------- | --------------- |
| GET    | /health    | 200 OK          |
| POST   | /chat      | 200 OK          |
| POST   | /quiz      | 200 OK          |
| POST   | /summarise | 200 OK          |

## 2. Manual Tests

Tests are performed using Swagger UI at:

http://127.0.0.1:8000/docs

### Test 1: Health endpoint

Request:

GET /health

Expected response:

Status: 200 OK

```json
{
  "status": "ok",
  "version": "1.0.0",
  "timestamp": "2026-12-29T08:00:00+00:00",
  "message": "API is running"
}
```

The timestamp is generated dynamically.

### Test 2: Valid chat request

Request:

POST /chat

```json
{
  "message": "Explain Python."
}
```

Expected result: 200 OK

### Test 3: Invalid chat request

Request:

POST /chat

```json
{
  "message": ""
}
```

Expected result: 422 Unprocessable Entity.

### Test 4: Valid quiz request

Request:

POST /quiz

```json
{
  "topic": "Python",
  "num_questions": 3
}
```

Expected result: 200 OK.

### Test 5: Invalid quiz request

Request:

POST /quiz

```json
{
  "topic": "Python",
  "num_questions": 50
}
```

Expected result: 422 Unprocessable Entity.

### Test 6: Valid summarisation request

Request:

POST /summarise

```json
{
  "text": "Python is a programming language. It is used in AI.",
  "max_bullets": 2
}
```

Expected result: 200 OK.

### Test 7: Invalid summarisation request

Request:

POST /summarise

```json
{
  "text": "Python is useful.",
  "max_bullets": 20
}
```

Expected result: 422 Unprocessable Entity.

## 3. Validation Rules

| Field         | Validation                   |
| ------------- | ---------------------------- |
| message       | Required, 1-2000 characters  |
| topic         | Required, 1-100 characters   |
| num_questions | Between 1 and 20             |
| text          | Required, 1-10000 characters |
| max_bullets   | Between 1 and 10             |

## 4. Automated Tests

Automated tests use:

- Pytest
- HTTPX
- ASGITransport
- Pytest-asyncio

Run tests:

```bash
python -m pytest -v
```

Expected results:

- Health endpoint test: PASSED
- Chat validation tests: PASSED
- Quiz validation tests: PASSED
- Summarisation tests: PASSED

## 5. Conclusion

The API provides four beginner-friendly endpoints.

Request validation is handled using Pydantic.
Automated tests verify endpoint behavior and validation errors.

The initial implementation uses placeholder logic
and can be extended with an AI provider.

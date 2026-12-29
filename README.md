# FastAPI Backend Project

## Description

A beginner-friendly FastAPI backend exposing four endpoints:

- GET /health
- POST /chat
- POST /quiz
- POST /summarise

The project uses Pydantic for request validation and pytest
for automated testing.

## Technologies

- Python 3.11
- FastAPI
- Pydantic
- Uvicorn
- Pytest
- HTTPX

## Installation

Install dependencies:

```bash
pip install -r requirements.txt
```

## Run the application

```bash
uvicorn app.main:app --reload
```

## API Documentation

Open Swagger UI:

http://127.0.0.1:8000/docs

## Run automated tests

```bash
python -m pytest -v
```

## Endpoints

### GET /health

Returns API status, version and timestamp.

### POST /chat

Receives a message and returns a structured answer.

### POST /quiz

Receives a topic and number of questions.
Returns a list of quiz questions.

### POST /summarise

Receives text and a maximum number of bullets.
Returns a summary structure.

## Project status

The endpoints currently use placeholder logic.
They can be connected to an AI provider later.

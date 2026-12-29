import pytest
from httpx import AsyncClient, ASGITransport

from app.main import app


@pytest.mark.asyncio
async def test_quiz_missing_topic_returns_422():

    transport = ASGITransport(app=app)

    async with AsyncClient(
        transport=transport,
        base_url="http://test"
    ) as client:

        response = await client.post(
            "/quiz",
            json={"num_questions": 3}
        )

    assert response.status_code == 422


@pytest.mark.asyncio
async def test_quiz_too_many_questions_returns_422():

    transport = ASGITransport(app=app)

    async with AsyncClient(
        transport=transport,
        base_url="http://test"
    ) as client:

        response = await client.post(
            "/quiz",
            json={"topic": "APIs", "num_questions": 50}
        )

    assert response.status_code == 422
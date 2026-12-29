
import pytest
from httpx import AsyncClient, ASGITransport

from app.main import app


@pytest.mark.asyncio
async def test_summarise_valid_request():

    transport = ASGITransport(app=app)

    async with AsyncClient(
        transport=transport,
        base_url="http://test"
    ) as client:

        response = await client.post(
            "/summarise",
            json={
                "text": "Python is a programming language. "
                        "It is easy to learn. "
                        "It is used in AI.",
                "max_bullets": 2
            }
        )

    assert response.status_code == 200

    data = response.json()

    assert "summary" in data
    assert data["total_bullets"] == 2


@pytest.mark.asyncio
async def test_summarise_invalid_max_bullets():

    transport = ASGITransport(app=app)

    async with AsyncClient(
        transport=transport,
        base_url="http://test"
    ) as client:

        response = await client.post(
            "/summarise",
            json={
                "text": "Python is a programming language.",
                "max_bullets": 20
            }
        )

    assert response.status_code == 422

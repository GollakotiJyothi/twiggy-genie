
from fastapi.testclient import TestClient
from app.main import app
from app.orders import orders
from datetime import datetime, timedelta, timezone

client = TestClient(app)


def test_order_lifecycle():
    # Create user token
    response = client.post(
        "/api/eval/token",
        json={
            "diet": "veg",
            "allergens": [],
            "city": "Hyderabad",
            "budget": 3000
        }
    )

    assert response.status_code == 200

    token = response.json()["token"]
    headers = {"Authorization": "Bearer " + token}

    # Add item to cart
    response = client.post(
        "/api/cart/add?dish_id=D0001&quantity=1",
        headers=headers
    )

    assert response.status_code == 200

    # Preview order
    preview = client.post(
        "/api/orders/preview",
        headers=headers
    )

    assert preview.status_code == 200

    confirmation_id = preview.json()["confirmation_id"]

    # Place order
    response = client.post(
        "/api/orders/place?confirmation_id=" + confirmation_id,
        headers=headers
    )

    assert response.status_code == 200

    order_id = response.json()["order_id"]

    # Verify all lifecycle stages
    stages = [
        ("PLACED", 0),
        ("ACCEPTED", 11),
        ("PREPARING", 21),
        ("OUT_FOR_DELIVERY", 31),
        ("DELIVERED", 41)
    ]

    for expected, seconds in stages:
        orders[order_id]["created_at"] = (
            datetime.now(timezone.utc) - timedelta(seconds=seconds)
        )

        result = client.get(
            "/api/orders/track/" + order_id,
            headers=headers
        )

        assert result.status_code == 200
        actual = result.json()["status"]

        assert actual == expected, (
            f"Expected {expected}, but got {actual}"
        )

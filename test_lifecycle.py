from fastapi.testclient import TestClient
from app.main import app
from app.orders import orders
from datetime import datetime, timedelta, timezone

c = TestClient(app)

a = c.post("/api/eval/token", json={
    "diet": "veg",
    "allergens": [],
    "city": "Hyderabad",
    "budget": 3000
})

token = a.json()["token"]
headers = {"Authorization": "Bearer " + token}

c.post("/api/cart/add?dish_id=D0001&quantity=1", headers=headers)

p = c.post("/api/orders/preview", headers=headers)
r = c.post(
    "/api/orders/place?confirmation_id=" + p.json()["confirmation_id"],
    headers=headers
)

print("Place:", r.status_code, r.text)

if r.status_code == 200:
    order_id = r.json()["order_id"]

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

        result = c.get(
            "/api/orders/track/" + order_id,
            headers=headers
        )

        print("Expected:", expected, "| Actual:", result.json().get("status"))
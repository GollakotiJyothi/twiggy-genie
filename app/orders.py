
from fastapi import APIRouter, Depends, HTTPException
from app.api.auth import get_current_token
from app.cart import user_carts, dishes, restaurants
from datetime import datetime, timedelta, timezone
import uuid

router = APIRouter()

# Store order confirmations and orders
confirmations = {}
orders = {}


def update_order_status(order):
    """Update order status based on elapsed time."""

    if order["status"] == "Cancelled":
        return

    elapsed = (
        datetime.now(timezone.utc) - order["created_at"]
    ).total_seconds()

    if elapsed < 10:
        order["status"] = "PLACED"
    elif elapsed < 20:
        order["status"] = "ACCEPTED"
    elif elapsed < 30:
        order["status"] = "PREPARING"
    elif elapsed < 40:
        order["status"] = "OUT_FOR_DELIVERY"
    else:
        order["status"] = "DELIVERED"


@router.post("/orders/preview")
def preview_order(token: str = Depends(get_current_token)):

    cart = user_carts.get(token, [])

    if not cart:
        raise HTTPException(
            status_code=400,
            detail="Your cart is empty"
        )

    cart_items = []
    total_price = 0

    for item in cart:
        dish = next(
            (d for d in dishes if d["id"] == item["dish_id"]),
            None
        )

        if dish is None:
            continue

        restaurant = next(
            (r for r in restaurants if r["id"] == dish["restaurant_id"]),
            None
        )

        if restaurant is None:
            raise HTTPException(
                status_code=404,
                detail="Restaurant not found"
            )

        if restaurant.get("is_open") is not True:
            raise HTTPException(
                status_code=400,
                detail="Restaurant is currently closed"
            )

        item_total = dish["price"] * item["quantity"]
        total_price += item_total

        cart_items.append({
            "dish_id": dish["id"],
            "dish_name": dish["name"],
            "price": dish["price"],
            "quantity": item["quantity"],
            "item_total": item_total
        })

    if not cart_items:
        raise HTTPException(
            status_code=400,
            detail="No valid items in cart"
        )

    confirmation_id = str(uuid.uuid4())
    expires_at = datetime.now(timezone.utc) + timedelta(minutes=5)

    confirmations[confirmation_id] = {
        "token": token,
        "total_price": total_price,
        "expires_at": expires_at,
        "used": False,
        "items": cart_items
    }

    return {
        "message": "Order preview created. Please confirm before placing the order.",
        "confirmation_id": confirmation_id,
        "expires_at": expires_at,
        "items": cart_items,
        "total_price": total_price,
        "requires_extra_confirmation": total_price > 2000
    }


@router.post("/orders/place")
def place_order(
    confirmation_id: str,
    confirm_high_value: bool = False,
    token: str = Depends(get_current_token)
):
    confirmation = confirmations.get(confirmation_id)

    if confirmation is None:
        raise HTTPException(
            status_code=400,
            detail="Invalid confirmation ID"
        )

    if confirmation["token"] != token:
        raise HTTPException(
            status_code=403,
            detail="This confirmation does not belong to you"
        )

    if confirmation["used"]:
        raise HTTPException(
            status_code=400,
            detail="Confirmation ID already used"
        )

    if datetime.now(timezone.utc) > confirmation["expires_at"]:
        raise HTTPException(
            status_code=400,
            detail="Confirmation ID expired"
        )

    if confirmation["total_price"] > 2000 and not confirm_high_value:
        raise HTTPException(
            status_code=400,
            detail="Order exceeds ₹2000. Please confirm again."
        )

    # Check restaurant status again before placing order
    for item in confirmation["items"]:
        dish = next(
            (d for d in dishes if d["id"] == item["dish_id"]),
            None
        )

        if dish is None:
            raise HTTPException(
                status_code=404,
                detail="Dish not found"
            )

        restaurant = next(
            (r for r in restaurants if r["id"] == dish["restaurant_id"]),
            None
        )

        if restaurant is None or restaurant.get("is_open") is not True:
            raise HTTPException(
                status_code=400,
                detail="Restaurant is currently closed"
            )

    order_id = str(uuid.uuid4())[:8]

    orders[order_id] = {
        "token": token,
        "total_price": confirmation["total_price"],
        "items": confirmation["items"],
        "status": "PLACED",
        "created_at": datetime.now(timezone.utc)
    }

    confirmation["used"] = True
    user_carts[token] = []

    return {
        "message": "Order placed successfully",
        "order_id": order_id,
        "total_price": confirmation["total_price"],
        "status": "PLACED"
    }


@router.get("/orders/track/{order_id}")
def track_order(
    order_id: str,
    token: str = Depends(get_current_token)
):
    order = orders.get(order_id)

    if order is None:
        raise HTTPException(
            status_code=404,
            detail="Order not found"
        )

    if order["token"] != token:
        raise HTTPException(
            status_code=403,
            detail="You cannot track this order"
        )

    update_order_status(order)

    return {
        "order_id": order_id,
        "status": order["status"],
        "total_price": order["total_price"],
        "created_at": order["created_at"]
    }


@router.post("/orders/cancel/{order_id}")
def cancel_order(
    order_id: str,
    token: str = Depends(get_current_token)
):
    order = orders.get(order_id)

    if order is None:
        raise HTTPException(
            status_code=404,
            detail="Order not found"
        )

    if order["token"] != token:
        raise HTTPException(
            status_code=403,
            detail="You cannot cancel this order"
        )

    update_order_status(order)

    if order["status"] == "Cancelled":
        raise HTTPException(
            status_code=400,
            detail="Order already cancelled"
        )

    if order["status"] == "DELIVERED":
        raise HTTPException(
            status_code=400,
            detail="Delivered orders cannot be cancelled"
        )

    order["status"] = "Cancelled"

    return {
        "message": "Order cancelled successfully",
        "order_id": order_id,
        "status": "Cancelled"
    }

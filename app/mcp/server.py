
from mcp.server.fastmcp import FastMCP
from fastapi import HTTPException

from app.cart import (
    dishes,
    restaurants,
    add_to_cart as backend_add_to_cart,
    view_cart as backend_view_cart
)

from app.api.auth import user_profiles

from app.orders import (
    orders,
    preview_order as preview_order_backend,
    place_order as place_order_backend,
    track_order as track_order_backend,
    cancel_order as cancel_order_backend
)


mcp = FastMCP(
    "Twiggy Genie",
    json_response=True,
    port=8001
)


def validate_token(token):
    return token in user_profiles


# 1. Search restaurants
@mcp.tool()
def search_restaurants(city: str, cuisine: str = ""):
    """Search restaurants by city and optional cuisine."""

    return [
        r for r in restaurants
        if r["city"].lower() == city.lower()
        and (
            not cuisine
            or cuisine.lower() in r["cuisine"].lower()
        )
    ]


# 2. Get menu
@mcp.tool()
def get_menu(restaurant_id: str):
    """Get menu of a restaurant."""

    restaurant = next(
        (r for r in restaurants if r["id"] == restaurant_id),
        None
    )

    if restaurant is None:
        return {"error": "Restaurant not found"}

    menu = [
        dish for dish in dishes
        if dish["restaurant_id"] == restaurant_id
    ]

    return {
        "restaurant": restaurant["name"],
        "menu": menu
    }


# 3. Add to cart
@mcp.tool()
def add_to_cart(token: str, dish_id: str, quantity: int = 1):
    """Add dish with diet, allergen, budget and restaurant validation."""

    if not validate_token(token):
        return {"error": "Invalid or expired token"}

    try:
        return backend_add_to_cart(
            dish_id=dish_id,
            quantity=quantity,
            profile=user_profiles[token],
            token=token
        )

    except HTTPException as e:
        return {
            "error": e.detail,
            "status_code": e.status_code
        }


# 4. View cart
@mcp.tool()
def view_cart(token: str):
    """View authenticated user's cart."""

    if not validate_token(token):
        return {"error": "Invalid or expired token"}

    return backend_view_cart(token=token)


# 5. Preview order
@mcp.tool()
def preview_order(token: str):
    """Preview cart and generate confirmation ID."""

    if not validate_token(token):
        return {"error": "Invalid or expired token"}

    try:
        return preview_order_backend(token)

    except HTTPException as e:
        return {
            "error": e.detail,
            "status_code": e.status_code
        }


# 6. Place order
@mcp.tool()
def place_order(
    token: str,
    confirmation_id: str,
    confirm_high_value: bool = False
):
    """Place order using a valid confirmation ID."""

    if not validate_token(token):
        return {"error": "Invalid or expired token"}

    try:
        return place_order_backend(
            confirmation_id,
            confirm_high_value,
            token
        )

    except HTTPException as e:
        return {
            "error": e.detail,
            "status_code": e.status_code
        }


# 7. Track order
@mcp.tool()
def track_order(token: str, order_id: str):
    """Track an order belonging to the authenticated user."""

    if not validate_token(token):
        return {"error": "Invalid or expired token"}

    try:
        return track_order_backend(order_id, token)

    except HTTPException as e:
        return {
            "error": e.detail,
            "status_code": e.status_code
        }


# 8. Cancel order
@mcp.tool()
def cancel_order(token: str, order_id: str):
    """Cancel an order belonging to the authenticated user."""

    if not validate_token(token):
        return {"error": "Invalid or expired token"}

    try:
        return cancel_order_backend(order_id, token)

    except HTTPException as e:
        return {
            "error": e.detail,
            "status_code": e.status_code
        }


if __name__ == "__main__":
    mcp.run(transport="streamable-http")

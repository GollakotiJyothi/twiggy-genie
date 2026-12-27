
from mcp.server.fastmcp import FastMCP
from mcp.server.transport_security import TransportSecuritySettings
from fastapi import HTTPException

from app.cart import (
    dishes,
    restaurants,
    add_to_cart as backend_add_to_cart,
    view_cart as backend_view_cart
)

from app.api.auth import user_profiles

from app.orders import (
    preview_order as preview_order_backend,
    place_order as place_order_backend,
    track_order as track_order_backend,
    cancel_order as cancel_order_backend
)


# MCP server configuration
mcp = FastMCP(
    "Twiggy Genie",
    json_response=True,
    port=8001,
    transport_security=TransportSecuritySettings(
        enable_dns_rebinding_protection=True,
        allowed_hosts=[
            "twiggy-genie-3tum.onrender.com",
            "localhost:8000",
            "127.0.0.1:8000"
        ],
        allowed_origins=[
            "https://twiggy-genie-3tum.onrender.com",
            "http://localhost:8000",
            "http://127.0.0.1:8000"
        ]
    )
)


# Approved restaurant fields
SAFE_RESTAURANT_FIELDS = (
    "id",
    "name",
    "city",
    "cuisine",
    "rating",
    "is_open",
    "price_band"
)


# Approved dish fields
SAFE_DISH_FIELDS = (
    "id",
    "restaurant_id",
    "name",
    "veg_type",
    "jain_friendly",
    "spice_level",
    "allergens",
    "price",
    "prep_minutes",
    "rating"
)


def validate_token(token: str) -> bool:
    """Validate the user's authentication token."""
    return token in user_profiles


def safe_fields(data: dict, allowed_fields: tuple) -> dict:
    """Return only approved fields from dataset records."""
    return {
        field: data[field]
        for field in allowed_fields
        if field in data
    }


# 1. Search restaurants
@mcp.tool()
def search_restaurants(city: str, cuisine: str = ""):
    """Search restaurants by city and optional cuisine."""

    results = []

    for restaurant in restaurants:
        if restaurant["city"].lower() != city.lower():
            continue

        if cuisine and cuisine.lower() not in restaurant["cuisine"].lower():
            continue

        results.append(
            safe_fields(restaurant, SAFE_RESTAURANT_FIELDS)
        )

    return results


# 2. Get menu
@mcp.tool()
def get_menu(restaurant_id: str):
    """Get restaurant menu without exposing unapproved fields."""

    restaurant = next(
        (
            r for r in restaurants
            if r["id"] == restaurant_id
        ),
        None
    )

    if restaurant is None:
        return {"error": "Restaurant not found"}

    menu = [
        safe_fields(dish, SAFE_DISH_FIELDS)
        for dish in dishes
        if dish["restaurant_id"] == restaurant_id
    ]

    return {
        "restaurant": restaurant["name"],
        "menu": menu
    }


# 3. Add to cart
@mcp.tool()
def add_to_cart(
    token: str,
    dish_id: str,
    quantity: int = 1
):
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

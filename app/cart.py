
from fastapi import APIRouter, Depends, HTTPException
from app.api.auth import verify_token, get_current_token
import json
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"

# Load dishes
with open(DATA_DIR / "dishes.json", "r", encoding="utf-8") as file:
    dishes_data = json.load(file)

if isinstance(dishes_data, dict):
    dishes = next(
        value for value in dishes_data.values()
        if isinstance(value, list)
    )
else:
    dishes = dishes_data

# Load restaurants
with open(DATA_DIR / "restaurants.json", "r", encoding="utf-8") as file:
    restaurants_data = json.load(file)

if isinstance(restaurants_data, dict):
    restaurants = next(
        value for value in restaurants_data.values()
        if isinstance(value, list)
    )
else:
    restaurants = restaurants_data

router = APIRouter()

# Separate carts for each user
user_carts = {}


# Check diet preference
def check_diet(dish, diet):
    veg_type = str(dish.get("veg_type", "")).lower()

    if diet == "veg":
        return veg_type == "veg"

    elif diet == "jain":
        return (
            veg_type == "veg"
            and dish.get("jain_friendly") is True
        )

    elif diet == "eggetarian":
        return veg_type in ["veg", "egg", "eggetarian"]

    elif diet == "nonveg":
        return veg_type in ["veg", "egg", "eggetarian", "nonveg"]

    return False


# Add item to cart
@router.post("/cart/add")
def add_to_cart(
    dish_id: str,
    quantity: int = 1,
    profile=Depends(verify_token),
    token: str = Depends(get_current_token)
):
    if quantity <= 0:
        raise HTTPException(
            status_code=400,
            detail="Quantity must be greater than zero"
        )

    dish = next(
        (d for d in dishes if d["id"] == dish_id),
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

    if not check_diet(dish, profile.diet):
        raise HTTPException(
            status_code=400,
            detail="Dish does not match your diet preference"
        )

    dish_allergens = {
        str(a).lower() for a in (dish.get("allergens") or [])
    }

    user_allergens = {
        a.strip().lower() for a in profile.allergens
    }

    blocked = dish_allergens.intersection(user_allergens)

    if blocked:
        raise HTTPException(
            status_code=400,
            detail="Dish contains your selected allergen"
        )

    if token not in user_carts:
        user_carts[token] = []

    cart = user_carts[token]

    current_quantity = next(
        (
            item["quantity"]
            for item in cart
            if item["dish_id"] == dish_id
        ),
        0
    )

    new_total = sum(
        d["price"] * (
            item["quantity"] +
            (quantity if item["dish_id"] == dish_id else 0)
        )
        for item in cart
        for d in dishes
        if d["id"] == item["dish_id"]
    )

    if current_quantity == 0:
        new_total += dish["price"] * quantity

    if new_total > profile.budget:
        raise HTTPException(
            status_code=400,
            detail="Cart total exceeds your budget"
        )

    for item in cart:
        if item["dish_id"] == dish_id:
            item["quantity"] += quantity
            break
    else:
        cart.append({
            "dish_id": dish_id,
            "quantity": quantity
        })

    return {
        "message": "Item added to cart successfully",
        "cart": cart
    }


# View cart
@router.get("/cart")
def view_cart(
    token: str = Depends(get_current_token)
):
    cart = user_carts.get(token, [])

    total_price = 0
    cart_items = []

    for item in cart:
        dish = next(
            (d for d in dishes if d["id"] == item["dish_id"]),
            None
        )

        if dish is None:
            continue

        item_total = dish["price"] * item["quantity"]
        total_price += item_total

        cart_items.append({
            "dish_id": dish["id"],
            "dish_name": dish["name"],
            "price": dish["price"],
            "quantity": item["quantity"],
            "item_total": item_total
        })

    return {
        "cart": cart_items,
        "total_price": total_price
    }


# Remove item from cart
@router.delete("/cart/{dish_id}")
def remove_from_cart(
    dish_id: str,
    token: str = Depends(get_current_token)
):
    if token not in user_carts:
        raise HTTPException(
            status_code=404,
            detail="Cart not found"
        )

    for item in user_carts[token]:
        if item["dish_id"] == dish_id:
            user_carts[token].remove(item)

            return {
                "message": "Item removed from cart successfully",
                "cart": user_carts[token]
            }

    raise HTTPException(
        status_code=404,
        detail="Dish not found in cart"
    )

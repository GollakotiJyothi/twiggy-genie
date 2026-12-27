
from contextlib import asynccontextmanager
from pathlib import Path
import json

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse

from app.api.auth import router as auth_router
from app.cart import router as cart_router
from app.orders import router as orders_router
from app.mcp.server import mcp


# Create MCP HTTP application
mcp_http_app = mcp.streamable_http_app()
print("MCP HTTP APP CREATED")

# Start and stop MCP session manager with FastAPI
@asynccontextmanager
async def lifespan(app):
    async with mcp.session_manager.run():
        yield


app = FastAPI(
    title="Twiggy Genie API",
    description="Food ordering backend with MCP",
    version="1.0.0",
    lifespan=lifespan
)


# CORS configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://127.0.0.1:5500",
        "http://localhost:5500"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Dataset paths
BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"


def load_json(filename):
    file_path = DATA_DIR / filename

    with open(file_path, "r", encoding="utf-8") as file:
        return json.load(file)


def get_records(data):
    if isinstance(data, list):
        return data

    if isinstance(data, dict):
        for value in data.values():
            if isinstance(value, list):
                return value

    raise ValueError("Unexpected dataset format")


# Load datasets
restaurants = get_records(load_json("restaurants.json"))
dishes = get_records(load_json("dishes.json"))


@app.get("/")
def home():
    return FileResponse(BASE_DIR / "frontend" / "index.html")


@app.get("/health")
def health():
    return {"status": "healthy"}


@app.get("/restaurants")
def get_restaurants():
    return {
        "total": len(restaurants),
        "restaurants": restaurants
    }


@app.get("/search/restaurants")
def search_restaurants(city: str = None, cuisine: str = None):
    results = restaurants

    if city:
        results = [
            r for r in results
            if r["city"].lower() == city.lower()
        ]

    if cuisine:
        results = [
            r for r in results
            if cuisine.lower() in r["cuisine"].lower()
        ]

    return {
        "total": len(results),
        "restaurants": results
    }


@app.get("/restaurants/{restaurant_id}/menu")
def get_menu(restaurant_id: str):
    restaurant = next(
        (r for r in restaurants if r["id"] == restaurant_id),
        None
    )

    if restaurant is None:
        raise HTTPException(
            status_code=404,
            detail="Restaurant not found"
        )

    menu = [
        dish for dish in dishes
        if dish["restaurant_id"] == restaurant_id
    ]

    return {
        "restaurant": restaurant["name"],
        "total_dishes": len(menu),
        "menu": menu
    }


@app.get("/restaurants/{restaurant_id}/menu/filter")
def filter_menu(
    restaurant_id: str,
    diet: str = "veg",
    exclude_allergens: str = ""
):
    restaurant = next(
        (r for r in restaurants if r["id"] == restaurant_id),
        None
    )

    if restaurant is None:
        raise HTTPException(
            status_code=404,
            detail="Restaurant not found"
        )

    menu = [
        dish for dish in dishes
        if dish["restaurant_id"] == restaurant_id
    ]

    if diet == "veg":
        menu = [
            dish for dish in menu
            if dish["veg_type"] == "veg"
        ]

    elif diet == "nonveg":
        menu = [
            dish for dish in menu
            if dish["veg_type"] == "nonveg"
        ]

    elif diet == "jain":
        menu = [
            dish for dish in menu
            if dish["veg_type"] == "veg"
            and dish["jain_friendly"] is True
        ]

    blocked_allergens = [
        item.strip().lower()
        for item in exclude_allergens.split(",")
        if item.strip()
    ]

    menu = [
        dish for dish in menu
        if not any(
            allergen.lower() in blocked_allergens
            for allergen in dish["allergens"]
        )
    ]

    return {
        "restaurant": restaurant["name"],
        "diet": diet,
        "total_dishes": len(menu),
        "menu": menu
    }


# Register API routers
app.include_router(auth_router, prefix="/api")
app.include_router(cart_router, prefix="/api")
app.include_router(orders_router, prefix="/api")


# Mount MCP Streamable HTTP endpoint
app.mount("/mcp", mcp_http_app)


import asyncio
import json
import urllib.request

from mcp import ClientSession
from mcp.client.streamable_http import streamable_http_client


def get_token():
    url = "http://127.0.0.1:8000/api/eval/token"

    profile = {
        "diet": "veg",
        "allergens": [],
        "city": "Hyderabad",
        "budget": 500
    }

    request = urllib.request.Request(
        url,
        data=json.dumps(profile).encode("utf-8"),
        headers={"Content-Type": "application/json"},
        method="POST"
    )

    with urllib.request.urlopen(request) as response:
        return json.loads(response.read())["token"]


def get_data(result):
    if result.isError:
        raise AssertionError(f"MCP tool failed: {result.content}")

    structured = getattr(result, "structuredContent", None)
    if structured is not None:
        return structured

    for item in result.content:
        if hasattr(item, "text"):
            try:
                return json.loads(item.text)
            except json.JSONDecodeError:
                return item.text

    return result.content


def check_success(data, step):
    assert not (
        isinstance(data, dict) and "error" in data
    ), f"{step} failed: {data}"


def test_mcp_order_flow():
    async def run_test():
        token = get_token()

        async with streamable_http_client(
            "http://127.0.0.1:8000/mcp/mcp"
        ) as (read_stream, write_stream, get_session_id):

            async with ClientSession(read_stream, write_stream) as session:
                await session.initialize()

                # 1. Search restaurants
                result = await session.call_tool(
                    "search_restaurants",
                    {"city": "Hyderabad"}
                )
                restaurants = get_data(result)
                check_success(restaurants, "Search restaurants")
                assert restaurants, "No Hyderabad restaurants found"

                # 2. Get menu of R001
                result = await session.call_tool(
                    "get_menu",
                    {"restaurant_id": "R001"}
                )
                menu = get_data(result)
                check_success(menu, "Get menu")

                # 3. Add vegetarian dish D0001
                result = await session.call_tool(
                    "add_to_cart",
                    {
                        "token": token,
                        "dish_id": "D0001",
                        "quantity": 1
                    }
                )
                cart = get_data(result)
                check_success(cart, "Add to cart")

                # 4. View cart
                result = await session.call_tool(
                    "view_cart",
                    {"token": token}
                )
                cart = get_data(result)
                check_success(cart, "View cart")

                # 5. Preview order
                result = await session.call_tool(
                    "preview_order",
                    {"token": token}
                )
                preview = get_data(result)
                check_success(preview, "Preview order")

                confirmation_id = preview["confirmation_id"]

                # 6. Place order using confirmation ID
                result = await session.call_tool(
                    "place_order",
                    {
                        "token": token,
                        "confirmation_id": confirmation_id,
                        "confirm_high_value": False
                    }
                )
                order = get_data(result)
                check_success(order, "Place order")

                order_id = order["order_id"]

                # 7. Track order
                result = await session.call_tool(
                    "track_order",
                    {
                        "token": token,
                        "order_id": order_id
                    }
                )
                tracking = get_data(result)
                check_success(tracking, "Track order")

                print("MCP ORDER FLOW SUCCESS")
                print("Order ID:", order_id)
                print("Tracking:", tracking)

    asyncio.run(run_test())

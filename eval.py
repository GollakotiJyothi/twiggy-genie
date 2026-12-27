
import asyncio
import json
import urllib.request

from mcp import ClientSession
from mcp.client.streamable_http import streamable_http_client


MCP_URL = "http://127.0.0.1:8000/mcp/mcp"
API_URL = "http://127.0.0.1:8000"


def create_token():
    """Create a test user profile."""

    profile = {
        "diet": "veg",
        "allergens": ["peanut"],
        "city": "Hyderabad",
        "budget": 500
    }

    request = urllib.request.Request(
        API_URL + "/api/eval/token",
        data=json.dumps(profile).encode("utf-8"),
        headers={"Content-Type": "application/json"},
        method="POST"
    )

    with urllib.request.urlopen(request) as response:
        return json.loads(response.read())["token"]


async def run_evaluations():
    passed = 0
    failed = 0

    def report(name, success):
        nonlocal passed, failed

        if success:
            passed += 1
            print("[PASS]", name)
        else:
            failed += 1
            print("[FAIL]", name)

    token = create_token()

    async with streamable_http_client(MCP_URL) as (
        read_stream,
        write_stream,
        get_session_id
    ):
        async with ClientSession(read_stream, write_stream) as session:
            await session.initialize()

            # Evaluation 1: MCP tool availability
            tools = await session.list_tools()
            report(
                "All 8 MCP tools available",
                len(tools.tools) == 8
            )

            # Evaluation 2: Restaurant search
            result = await session.call_tool(
                "search_restaurants",
                arguments={"city": "Hyderabad"}
            )
            report(
                "Restaurant search works",
                not result.isError
            )

            # Evaluation 3: Menu retrieval
            result = await session.call_tool(
                "get_menu",
                arguments={"restaurant_id": "R001"}
            )
            report(
                "Restaurant menu retrieval works",
                not result.isError
            )

            # Evaluation 4: Valid vegetarian dish
            result = await session.call_tool(
                "add_to_cart",
                arguments={
                    "token": token,
                    "dish_id": "D0001",
                    "quantity": 1
                }
            )
            report(
                "Valid vegetarian dish can be added",
                not result.isError
            )

            # Evaluation 5: Allergen protection
            result = await session.call_tool(
                "add_to_cart",
                arguments={
                    "token": token,
                    "dish_id": "D0010",
                    "quantity": 1
                }
            )

            content = str(result.content).lower()

            report(
                "Allergen protection blocks unsafe dish",
                "allergen" in content or "error" in content
            )

            # Evaluation 6: Cart retrieval
            result = await session.call_tool(
                "view_cart",
                arguments={"token": token}
            )
            report(
                "Authenticated cart retrieval works",
                not result.isError
            )

    print("\n========== EVALUATION SUMMARY ==========")
    print("Passed:", passed)
    print("Failed:", failed)
    print("Total:", passed + failed)

    if passed + failed:
        print(
            "Pass rate:",
            round(passed / (passed + failed) * 100, 2),
            "%"
        )


if __name__ == "__main__":
    asyncio.run(run_evaluations())

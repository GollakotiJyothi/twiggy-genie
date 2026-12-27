
import asyncio
from mcp import ClientSession
from mcp.client.streamable_http import streamable_http_client


def test_mcp_tools():
    async def run_test():
        async with streamable_http_client(
            "http://127.0.0.1:8000/mcp/mcp"
        ) as (read_stream, write_stream, get_session_id):

            async with ClientSession(read_stream, write_stream) as session:
                await session.initialize()

                result = await session.list_tools()

                actual_tools = {tool.name for tool in result.tools}

                expected_tools = {
                    "search_restaurants",
                    "get_menu",
                    "add_to_cart",
                    "view_cart",
                    "preview_order",
                    "place_order",
                    "track_order",
                    "cancel_order"
                }

                assert expected_tools.issubset(actual_tools)

    asyncio.run(run_test())

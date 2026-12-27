
import asyncio
from mcp import ClientSession
from mcp.client.streamable_http import streamable_http_client

MCP_URL = "https://twiggy-genie-3tum.onrender.com/mcp/mcp"


async def main():
    print("Connecting to Render MCP server...")

    async with streamable_http_client(MCP_URL) as (
        read_stream,
        write_stream,
        get_session_id
    ):
        async with ClientSession(read_stream, write_stream) as session:
            await session.initialize()
            print("MCP CONNECTION SUCCESS")

            result = await session.list_tools()

            print("\nAvailable MCP tools:")
            for tool in result.tools:
                print("-", tool.name)

            assert len(result.tools) == 8, (
                f"Expected 8 tools, found {len(result.tools)}"
            )

            search_result = await session.call_tool(
                "search_restaurants",
                arguments={"city": "Hyderabad"}
            )

            if search_result.isError:
                raise Exception(str(search_result.content))

            print("\nRestaurant search completed.")
            print("RENDER MCP TEST PASSED")


if __name__ == "__main__":
    asyncio.run(main())

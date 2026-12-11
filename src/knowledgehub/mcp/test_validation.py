import asyncio

from knowledgehub.mcp.adapter import call_knowledgehub_tool


async def main():
    result = await call_knowledgehub_tool(
        "search_knowledge",
        {
            "query": "",
            "top_k": 5
        }
    )

    print(result)

    assert result["ok"] is False
    assert result["error_code"] == "INVALID_QUERY"

    print("Invalid argument test PASSED!")


if __name__ == "__main__":
    asyncio.run(main())
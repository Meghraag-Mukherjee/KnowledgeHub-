import asyncio

from knowledgehub.mcp.adapter import call_knowledgehub_tool


async def main():
    result = await call_knowledgehub_tool(
        "delete_claim",
        {"claim_id": "CLM-1004"}
    )

    print(result)

    assert result["ok"] is False
    assert result["error_code"] == "MCP_TOOL_NOT_ALLOWED"

    print("Invalid tool test PASSED!")


if __name__ == "__main__":
    asyncio.run(main())
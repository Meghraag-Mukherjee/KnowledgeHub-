import asyncio

from knowledgehub.tools.claims import get_claim_details
from knowledgehub.mcp.adapter import call_knowledgehub_tool


async def main():
    direct = get_claim_details("CLM-1004")

    via_mcp = await call_knowledgehub_tool(
        "get_claim_details",
        {"claim_id": "CLM-1004"}
    )

    assert direct == via_mcp

    print("Direct vs MCP comparison PASSED!")


if __name__ == "__main__":
    asyncio.run(main())
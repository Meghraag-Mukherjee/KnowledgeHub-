import asyncio

from knowledgehub.tools.claims import get_claim_details
from knowledgehub.mcp.adapter import call_knowledgehub_tool


async def main():

    direct = get_claim_details("CLM-1004")

    mcp = await call_knowledgehub_tool(
        "get_claim_details",
        {"claim_id": "CLM-1004"}
    )

    assert direct == mcp

    print("Direct result matches MCP result!")
    print("Claim ID:", mcp["claim"]["claim_id"])


if __name__ == "__main__":
    asyncio.run(main())
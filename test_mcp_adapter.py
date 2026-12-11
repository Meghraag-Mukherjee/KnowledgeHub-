import asyncio

from knowledgehub.mcp.adapter import call_knowledgehub_tool


async def main():

    result = await call_knowledgehub_tool(
        "get_claim_details",
        {
            "claim_id": "CLM-1004"
        }
    )

    print("Success:", result["ok"])

    if result["ok"]:
        print("Claim:", result["claim"]["claim_id"])
        print("Policy:", result["claim"]["policy_number"])
        print("Status:", result["claim"]["claim_status"])


if __name__ == "__main__":
    asyncio.run(main())
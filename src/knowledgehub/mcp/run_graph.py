import asyncio

from knowledgehub.workflows.mcp_graph import mcp_graph


async def main():

    result = await mcp_graph.ainvoke({
        "claim_id": "CLM-1004",
        "claim_result": None
    })

    print("Claim result:")
    print(result["claim_result"])


if __name__ == "__main__":
    asyncio.run(main())
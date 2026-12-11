import asyncio

from knowledgehub.mcp.research import research_claim


async def main():

    result = await research_claim(
    "CLM-1004",
    max_tool_calls=2
)

    print(result)


if __name__ == "__main__":
    asyncio.run(main())
import asyncio
import json

from knowledgehub.mcp.research import research_claim


async def main():

    result = await research_claim(
        "CLM-1004",
        max_tool_calls=5
    )

    print(
        json.dumps(
            result,
            indent=4,
            default=str
        )
    )


if __name__ == "__main__":
    asyncio.run(main())
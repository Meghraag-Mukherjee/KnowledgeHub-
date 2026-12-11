import asyncio
import json
import os
import sys

from pathlib import Path

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client


ROOT = Path(__file__).resolve().parents[3]


async def run_mcp_client():

    server_params = StdioServerParameters(
        command=sys.executable,
        args=[
            "-m",
            "knowledgehub.mcp.server"
        ],
        env={
            **os.environ,
            "PYTHONPATH": str(ROOT / "src")
        }
    )

    async with stdio_client(server_params) as (read, write):

        async with ClientSession(read, write) as session:

            await session.initialize()

            # 1. Discover available tools
            tools = await session.list_tools()

            print("\nAVAILABLE MCP TOOLS")

            for tool in tools.tools:

                print("\nName:", tool.name)
                print("Description:", tool.description)
                print(
                    "Input schema:",
                    json.dumps(tool.inputSchema, indent=2)
                )

            # 2. Invoke claim lookup
            claim_result = await session.call_tool(
                "get_claim_details",
                arguments={
                    "claim_id": "CLM-1004"
                }
            )

            print("\nCLAIM RESULT")
            print(claim_result.model_dump_json(indent=2))

            # 3. Invoke knowledge search
            knowledge_result = await session.call_tool(
                "search_knowledge",
                arguments={
                    "query": (
                        "What documents are required "
                        "before surveyor inspection?"
                    ),
                    "source_types": ["sop"],
                    "top_k": 5
                }
            )

            print("\nKNOWLEDGE RESULT")
            print(knowledge_result.model_dump_json(indent=2))


if __name__ == "__main__":
    asyncio.run(run_mcp_client())
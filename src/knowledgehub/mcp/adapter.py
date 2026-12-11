import os
import sys
import json

from pathlib import Path

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client


ROOT = Path(__file__).resolve().parents[3]


async def call_knowledgehub_tool(
    tool_name: str,
    arguments: dict
) -> dict:

    allowed_tools = {
        "get_claim_details",
        "lookup_policy_coverage",
        "search_knowledge"
    }

    # Only approved MCP tools can be called
    if tool_name not in allowed_tools:
        return {
            "ok": False,
            "error_code": "MCP_TOOL_NOT_ALLOWED"
        }

    server_params = StdioServerParameters(
        command=sys.executable,
        args=["-m", "knowledgehub.mcp.server"],
        env={
            **os.environ,
            "PYTHONPATH": str(ROOT / "src")
        }
    )

    async with stdio_client(server_params) as (read, write):

        async with ClientSession(read, write) as session:

            await session.initialize()

            result = await session.call_tool(
                tool_name,
                arguments=arguments
            )

            if result.isError:
                return {
                    "ok": False,
                    "error_code": "MCP_TOOL_ERROR"
                }

            # Some MCP servers return structured content
            if result.structuredContent is not None:
                return result.structuredContent

            # Your server returns JSON inside text blocks
            for block in result.content:

                if block.type == "text":

                    try:
                        return json.loads(block.text)

                    except json.JSONDecodeError:
                        continue

            return {
                "ok": False,
                "error_code": "INVALID_MCP_RESPONSE"
            }
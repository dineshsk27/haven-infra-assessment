import asyncio
import sys
from pathlib import Path

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client


def test_stdio_tool():
    asyncio.run(exercise_server())


async def exercise_server():
    params = StdioServerParameters(
        command=sys.executable, args=["-m", "mcp_server"],
        env={"HAVEN_PLAN_DIR": str(Path("fixtures").resolve())},
    )
    async with stdio_client(params) as streams, ClientSession(*streams) as session:
        await session.initialize()
        assert [t.name for t in (await session.list_tools()).tools] == ["check_plan"]
        result = await session.call_tool("check_plan", {"plan_path": "plan.json"})
        assert not result.isError
        assert result.structuredContent["result"] == [
            "aws_lambda_function.mls_feed_sync",
            "aws_s3_bucket.listing_media",
            "aws_s3_bucket.scratch",
        ]
        denied = await session.call_tool("check_plan", {"plan_path": "../README.md"})
        assert denied.isError

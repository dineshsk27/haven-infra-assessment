import json
import os
from pathlib import Path

from mcp.server.fastmcp import FastMCP

from scripts.cost_tag_check import missing_addresses

server = FastMCP("Haven")
ROOT = Path(os.environ.get("HAVEN_PLAN_DIR", Path(__file__).resolve().parents[1] / "fixtures")).resolve()
LIMIT = 10 * 1024 * 1024


@server.tool()
def check_plan(plan_path: str) -> list[str]:
    """Return addresses missing landlord_account_id in a JSON plan under HAVEN_PLAN_DIR."""
    try:
        path = (ROOT / plan_path).resolve(strict=True)
        if not path.is_relative_to(ROOT) or path.suffix != ".json" or not path.is_file():
            raise ValueError
        with path.open("rb") as source:
            data = source.read(LIMIT + 1)
        if len(data) > LIMIT:
            raise ValueError
        return missing_addresses(json.loads(data))
    except (OSError, RuntimeError, ValueError, KeyError, TypeError):
        raise ValueError("Expected a valid JSON plan under the plan directory (max 10 MiB)") from None


if __name__ == "__main__":
    server.run(transport="stdio")

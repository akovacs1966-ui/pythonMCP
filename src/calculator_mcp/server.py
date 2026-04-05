from __future__ import annotations

import ast
import json
import operator
from pathlib import Path
import sys
from typing import Any
from urllib.error import HTTPError, URLError
from urllib.request import urlopen

from mcp.server.fastmcp import FastMCP

mcp = FastMCP("calculator")
PROJECT_ROOT = Path(__file__).resolve().parents[2]
SUPPORT_PLAYBOOK_PATH = PROJECT_ROOT / "resource_exampe.md"
WEBINAR_PROMPT_PATH = PROJECT_ROOT / "prompt.md"
WEATHER_WEBHOOK_URL = "http://localhost:5678/webhook/dca42caf-6c52-4e1e-bf7c-9fc7e14f3ece"

_BINARY_OPERATORS: dict[type[ast.operator], Any] = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.FloorDiv: operator.floordiv,
    ast.Mod: operator.mod,
    ast.Pow: operator.pow,
}

_UNARY_OPERATORS: dict[type[ast.unaryop], Any] = {
    ast.UAdd: operator.pos,
    ast.USub: operator.neg,
}


def _evaluate(node: ast.AST) -> float | int:
    if isinstance(node, ast.Expression):
        return _evaluate(node.body)

    if isinstance(node, ast.Constant) and isinstance(node.value, (int, float)):
        return node.value

    if isinstance(node, ast.BinOp):
        operator_fn = _BINARY_OPERATORS.get(type(node.op))
        if operator_fn is None:
            raise ValueError("Unsupported operator in expression.")
        return operator_fn(_evaluate(node.left), _evaluate(node.right))

    if isinstance(node, ast.UnaryOp):
        operator_fn = _UNARY_OPERATORS.get(type(node.op))
        if operator_fn is None:
            raise ValueError("Unsupported unary operator in expression.")
        return operator_fn(_evaluate(node.operand))

    raise ValueError("Only numbers, parentheses, and basic arithmetic operators are allowed.")


@mcp.tool()
def calculate(expression: str) -> dict[str, float | int | str]:
    """Evaluate a math expression like '(2 + 3) * 4' safely."""
    try:
        parsed = ast.parse(expression, mode="eval")
        result = _evaluate(parsed)
    except ZeroDivisionError as exc:
        raise ValueError("Division by zero is not allowed.") from exc
    except SyntaxError as exc:
        raise ValueError("Invalid expression syntax.") from exc

    return {
        "expression": expression,
        "result": result,
    }


@mcp.tool()
def get_weather() -> dict[str, Any]:
    """Fetch the current weather from the local webhook."""
    try:
        with urlopen(WEATHER_WEBHOOK_URL, timeout=10) as response:
            raw_body = response.read().decode("utf-8")
    except HTTPError as exc:
        raise ValueError(f"Weather webhook returned HTTP {exc.code}.") from exc
    except URLError as exc:
        raise ValueError(f"Could not reach weather webhook: {exc.reason}") from exc

    try:
        weather_data = json.loads(raw_body)
    except json.JSONDecodeError:
        weather_data = {"raw": raw_body}

    return {
        "source": WEATHER_WEBHOOK_URL,
        "weather": weather_data,
    }


@mcp.resource(
    "docs://customer-support-playbook",
    name="customer-support-playbook",
    title="Customer Support Playbook",
    description="Internal support guide loaded from resource_exampe.md.",
    mime_type="text/markdown",
)
def customer_support_playbook() -> str:
    """Return the sample customer support playbook as an MCP resource."""
    return SUPPORT_PLAYBOOK_PATH.read_text(encoding="utf-8")


@mcp.prompt(
    name="webinar_to_blog_post",
    title="Webinar to Blog Post",
    description="Turn a webinar transcript into a blog post prompt.",
)
def webinar_to_blog_post(
    webinar_title: str,
    webinar_date: str,
    speakers: str,
    transcript: str,
) -> str:
    """Render the webinar-to-blog-post prompt template."""
    template = WEBINAR_PROMPT_PATH.read_text(encoding="utf-8")
    return (
        template.replace("{{ webinar_title }}", webinar_title)
        .replace("{{ webinar_date }}", webinar_date)
        .replace("{{ speakers }}", speakers)
        .replace("{{ transcript }}", transcript)
    )


def main() -> None:
    if sys.stdin.isatty():
        print(
            "This MCP server uses stdio and should be started by an MCP client, "
            "such as VS Code or MCP Inspector.",
            file=sys.stderr,
        )
        print(
            "Use MCP Inspector with: "
            "npx -y @modelcontextprotocol/inspector uv --directory . run python -m calculator_mcp.server",
            file=sys.stderr,
        )
        return

    try:
        mcp.run(transport="stdio")
    except KeyboardInterrupt:
        print("Calculator MCP server stopped.", file=sys.stderr)


if __name__ == "__main__":
    main()

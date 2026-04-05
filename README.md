# Calculator MCP Server

This repository contains a minimal Python MCP server that exposes:

- one tool: `calculate`
- one tool: `get_weather`
- one resource: `docs://customer-support-playbook`
- one prompt: `webinar_to_blog_post`

## What it does

The server provides a safe calculator tool that evaluates arithmetic expressions such as:

- `2 + 2`
- `(5 * 3) - 1`
- `2 ** 8`
- `10 / 4`

Supported operators:

- `+`
- `-`
- `*`
- `/`
- `//`
- `%`
- `**`
- parentheses

It also provides a weather tool:

- `get_weather`

That tool calls this local webhook and returns the response:

- `http://localhost:5678/webhook/dca42caf-6c52-4e1e-bf7c-9fc7e14f3ece`

The server also exposes a simple direct resource:

- `docs://customer-support-playbook`

That resource returns the contents of [resource_exampe.md](c:\4IG\kepzes\UdemyAiAgents\pythonMCP\resource_exampe.md), so an MCP client can read it as structured context.

The server also exposes a simple prompt template:

- `webinar_to_blog_post`

That prompt reads [prompt.md](c:\4IG\kepzes\UdemyAiAgents\pythonMCP\prompt.md) and fills in these arguments:

- `webinar_title`
- `webinar_date`
- `speakers`
- `transcript`

## Project structure

- `src/calculator_mcp/server.py` contains the MCP server, calculator tool, and resource
- `prompt.md` contains the prompt template exposed by the server
- `resource_exampe.md` contains the sample Markdown content served by the resource
- `.vscode/mcp.json` configures the server for VS Code
- `pyproject.toml` defines the Python package and dependencies

## Setup

Install dependencies with `uv`:

```powershell
uv sync
```

## Run the server directly

```powershell
uv run python -m calculator_mcp.server
```

This is a `stdio` MCP server. If you launch it manually in PowerShell, the script now prints a short guidance message and exits instead of waiting for terminal input.

That is intentional, because pressing Enter in a normal terminal sends plain text to `stdin`, which a `stdio` MCP server will try to parse as JSON-RPC.

## Run the quick tests

```powershell
uv run python -m unittest discover -s tests
```

## Test with MCP Inspector

Start the inspector and point it at the local server:

```powershell
npx -y @modelcontextprotocol/inspector uv --directory . run python -m calculator_mcp.server
```

In the Inspector UI, connect to the server and call the `calculate` tool with an input like:

```json
{
  "expression": "(2 + 3) * 4"
}
```

You can also call the weather tool with no arguments:

```json
{}
```

You can also open the Resources tab and read:

```text
docs://customer-support-playbook
```

And in the Prompts tab, you can call:

```text
webinar_to_blog_post
```

with arguments like:

```json
{
  "webinar_title": "How AI Agents Improve Support",
  "webinar_date": "2026-04-05",
  "speakers": "Jane Doe, John Smith",
  "transcript": "Welcome everyone to today's webinar..."
}
```

If you stop the server with `Ctrl+C`, it should now exit cleanly without the long traceback you saw before.

## Use from VS Code

This workspace includes `.vscode/mcp.json`, so VS Code can launch the server with stdio transport from the workspace root.

If VS Code asks you to trust or start the MCP server, approve it and then you should see the `calculator-mcp` server and its `calculate` tool.
You should also see the `get_weather` tool for the local weather webhook.

You should also see the `docs://customer-support-playbook` resource and be able to read its Markdown contents from the client.
You should also see the `webinar_to_blog_post` prompt and be able to run it with the template arguments.

## Sample client configs

- `claude_desktop_config.sample.json` shows how to register the server in Claude Desktop
- `mcp-server-config.sample.json` is a generic stdio MCP config example using the absolute workspace path

If you move this project, update the absolute path in those files.

## Notes

- The calculator only allows numeric constants and basic arithmetic operators.
- Invalid expressions return an error instead of executing arbitrary Python code.
- The weather tool calls a local webhook and returns either parsed JSON or raw text.
- The resource is intentionally simple and reads its content from `resource_exampe.md`.
- The prompt is intentionally simple and reads its template from `prompt.md`.

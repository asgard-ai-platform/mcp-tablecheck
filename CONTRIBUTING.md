# Contributing to MCP TableCheck

Thank you for your interest in contributing!

## Development Setup

```bash
git clone https://github.com/asgard-ai-platform/mcp-tablecheck.git
cd mcp-tablecheck
uv venv && source .venv/bin/activate
uv pip install -e .
cp .env.example .env
# Fill in your TableCheck API key
```

## Testing

```bash
python scripts/auth/test_connection.py   # Verify credentials
python tests/test_all_tools.py           # Run tool loading tests
```

## Adding a Tool

1. Choose the appropriate module in `tools/` (e.g., `booking_tools.py`)
2. Use `api_get()`, `api_post()`, `api_put()`, or `api_delete()` from `tools/base_tool.py`
3. Decorate with `@mcp.tool(annotations=ToolAnnotations(...))` and use Pydantic `Field()` for parameters
4. Add the tool to the count in `mcp_server.py` import comment
5. Update `_spec/api-tools-list.md` and `_spec/tool-manifest.json`

## Pull Request Guidelines

- Keep PRs focused on a single change
- Tool descriptions in English, docstrings in Chinese
- Test tool loading with `python tests/test_all_tools.py`
- Update CHANGELOG.md

## Tool Annotations

Each tool must include `ToolAnnotations` with appropriate hints:

| Hint | GET/Query | POST/Create | PUT/Update | DELETE |
|------|-----------|-------------|------------|--------|
| `readOnlyHint` | `True` | `False` | `False` | `False` |
| `destructiveHint` | — | `False` | `False` | `True` |
| `idempotentHint` | — | `False` | `True` | `True` |
| `openWorldHint` | `True` | `True` | `True` | `True` |

# Inspect an earlier revision

[All examples](../README.md) / [Editor and prototypes](README.md) · **Read only**

## Prompt

> List the board history and read the version I select without restoring it.

## What to verify

Use a version ID from the list. Compare with the current file before deciding whether to restore.

## MCP arguments

[How to run examples](../README.md#how-to-use-the-examples) · Replace `BOARD_ID`, `VERSION_ID` with values from the selected file or prior results.

### 1. [`versions`](https://github.com/Hitet/mcp/blob/main/docs/tools.md#versions)

```json
{
  "id": "BOARD_ID"
}
```

### 2. [`versions`](https://github.com/Hitet/mcp/blob/main/docs/tools.md#versions)

```json
{
  "id": "BOARD_ID",
  "action": "read",
  "version_id": "VERSION_ID"
}
```

Next → [Review feedback](comments.md)

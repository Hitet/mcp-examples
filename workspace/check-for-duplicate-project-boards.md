# Check for duplicate project boards

[All examples](../README.md) / [Workspace search and handoffs](README.md) · **Read only**

## Prompt

> Search for boards containing migration. Inspect the two I select and compare their objects and connectors. Do not change either.

## What to verify

A matching title alone is insufficient. Compare decision nodes, labels and outgoing edges before calling them duplicates.

## MCP arguments

[How to run examples](../README.md#how-to-use-the-examples) · Replace `BOARD_A_ID`, `BOARD_B_ID` with values from the selected file or prior results.

### 1. [`search`](https://github.com/Hitet/mcp/blob/main/docs/tools.md#search)

```json
{
  "query": "migration",
  "kind": "board"
}
```

### 2. [`get_file`](https://github.com/Hitet/mcp/blob/main/docs/tools.md#get_file)

```json
{
  "id": "BOARD_A_ID",
  "detail": "full"
}
```

### 3. [`get_file`](https://github.com/Hitet/mcp/blob/main/docs/tools.md#get_file)

```json
{
  "id": "BOARD_B_ID",
  "detail": "full"
}
```

Next → [Find a missing project plan](find-a-missing-project-plan.md)

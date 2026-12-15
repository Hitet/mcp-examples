# Check for duplicate project boards

[All examples](../README.md) / [Workspace search and handoffs](README.md) · **Read only**

## Prompt

> Search for boards containing migration. Inspect the two I select and compare their objects and connectors. Do not change either.

## What to verify

A matching title alone is insufficient. Compare decision nodes, labels and outgoing edges before calling them duplicates.

## MCP arguments

Replace `BOARD_A_ID`, `BOARD_B_ID` with values from your selected files or earlier results. Use each block as the arguments for its named tool. [How to run examples](../README.md#how-to-use-the-examples)

### 1. [`search`](https://github.com/Hitet/mcp/blob/main/docs/discovery.md#search)

```json
{
  "query": "migration",
  "kind": "board"
}
```

### 2. [`get_file`](https://github.com/Hitet/mcp/blob/main/docs/discovery.md#get_file)

```json
{
  "id": "BOARD_A_ID"
}
```

### 3. [`get_file`](https://github.com/Hitet/mcp/blob/main/docs/discovery.md#get_file)

```json
{
  "id": "BOARD_B_ID"
}
```

**Next in this collection** · [Find a missing project plan](find-a-missing-project-plan.md)

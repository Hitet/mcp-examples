# Find a missing project plan

[All examples](../README.md) / [Workspace search and handoffs](README.md) · **Read only**

## Prompt

> Search my Hitet docs for launch plan. If nothing matches, try just launch. Show matches and ask me to choose before opening one.

## What to verify

Run the second search only if necessary. Check the file title and matching passage. Archived files are excluded.

## MCP arguments

[How to run examples](../README.md#how-to-use-the-examples) · Replace `DOC_ID` with values from the selected file or prior results.

### 1. [`search`](https://github.com/Hitet/mcp/blob/main/docs/tools.md#search)

```json
{
  "query": "launch plan",
  "kind": "doc"
}
```

### 2. [`search`](https://github.com/Hitet/mcp/blob/main/docs/tools.md#search)

```json
{
  "query": "launch",
  "kind": "doc"
}
```

### 3. [`get_file`](https://github.com/Hitet/mcp/blob/main/docs/tools.md#get_file)

```json
{
  "id": "DOC_ID",
  "detail": "full"
}
```

Next → [Resume work after a break](resume-work-after-a-break.md)

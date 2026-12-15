# Find a missing project plan

[All examples](../README.md) / [Workspace search and handoffs](README.md) · **Read only**

## Prompt

> Search my Hitet docs for launch plan. If nothing matches, try just launch. Show matches and ask me to choose before opening one.

## What to verify

Run the second search only if necessary. Check the file title and matching passage. Archived files are excluded.

## MCP arguments

Replace `DOC_ID` with values from your selected files or earlier results. Use each block as the arguments for its named tool. [How to run examples](../README.md#how-to-use-the-examples)

### 1. [`search`](https://github.com/Hitet/mcp/blob/main/docs/discovery.md#search)

```json
{
  "query": "launch plan",
  "kind": "doc"
}
```

### 2. [`search`](https://github.com/Hitet/mcp/blob/main/docs/discovery.md#search)

```json
{
  "query": "launch",
  "kind": "doc"
}
```

### 3. [`get_file`](https://github.com/Hitet/mcp/blob/main/docs/discovery.md#get_file)

```json
{
  "id": "DOC_ID"
}
```

**Next in this collection** · [Resume work after a break](resume-work-after-a-break.md)

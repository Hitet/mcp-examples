# Resume work after a break

[All examples](../README.md) / [Workspace search and handoffs](README.md) · **Read only**

## Prompt

> List my eight most recently accessed files. Ask which to open, then summarize the next unresolved decision without editing.

## What to verify

Recent activity can include views. Do not infer authorship or completion from the order.

## MCP arguments

Replace `FILE_ID` with values from your selected files or earlier results. Use each block as the arguments for its named tool. [How to run examples](../README.md#how-to-use-the-examples)

### 1. [`list_recent`](https://github.com/Hitet/mcp/blob/main/docs/discovery.md#list_recent)

```json
{
  "limit": 8
}
```

### 2. [`get_file`](https://github.com/Hitet/mcp/blob/main/docs/discovery.md#get_file)

```json
{
  "id": "FILE_ID"
}
```

**Next in this collection** · [Choose a team workspace for meeting notes](choose-a-team-workspace-for-meeting-notes.md)

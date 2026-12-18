# Resume work after a break

[All examples](../README.md) / [Workspace search and handoffs](README.md) · **Read only**

## Prompt

> List my eight most recently accessed files. Ask which to open, then summarize the next unresolved decision without editing.

## What to verify

Recent activity can include views. Do not infer authorship or completion from the order.

## MCP arguments

[How to run examples](../README.md#how-to-use-the-examples) · Replace `FILE_ID` with values from the selected file or prior results.

### 1. [`list_files`](https://github.com/Hitet/mcp/blob/main/docs/tools.md#list_files)

```json
{
  "view": "recent",
  "limit": 8
}
```

### 2. [`get_file`](https://github.com/Hitet/mcp/blob/main/docs/tools.md#get_file)

```json
{
  "id": "FILE_ID",
  "detail": "full"
}
```

Next → [Choose a team workspace for meeting notes](choose-a-team-workspace-for-meeting-notes.md)

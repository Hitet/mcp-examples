# Choose a team workspace for meeting notes

[All examples](../README.md) / [Workspace search and handoffs](README.md) · **Writes to Hitet**

## Prompt

> Show the workspaces where I can create a file. Wait for my selection, then create a blank weekly notes doc with sections for decisions and owners.

## What to verify

Verify the chosen workspace ID before creating the doc. Omitting it would save to the personal workspace.

## MCP arguments

Replace `WORKSPACE_ID` with values from your selected files or earlier results. Use each block as the arguments for its named tool. [How to run examples](../README.md#how-to-use-the-examples)

### 1. [`list_workspaces`](https://github.com/Hitet/mcp/blob/main/docs/discovery.md#list_workspaces)

```json
{}
```

### 2. [`create_doc`](https://github.com/Hitet/mcp/blob/main/docs/documents.md#create_doc)

```json
{
  "workspace_id": "WORKSPACE_ID",
  "title": "Weekly notes",
  "markdown": "## Decisions\n\n## Owners\n\n## Open questions"
}
```

**Next in this collection** · [Compare two versions of a proposal](compare-two-versions-of-a-proposal.md)

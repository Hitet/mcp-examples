# Summarize a Kanban board for a weekly update

[All examples](../README.md) / [Multi-file workflows and maintenance](README.md) · **Writes to Hitet**

## Prompt

> Read the delivery board. Draft a weekly update grouped by completed, blocked and open work. After my review append it to the team log.

## What to verify

Check the log for an existing update first. Use a blocker only when explicitly recorded. A current snapshot alone cannot establish when a card moved.

## MCP arguments

Replace `KANBAN_ID`, `DOC_ID` with values from your selected files or earlier results. Use each block as the arguments for its named tool. [How to run examples](../README.md#how-to-use-the-examples)

### 1. [`get_file`](https://github.com/Hitet/mcp/blob/main/docs/discovery.md#get_file)

```json
{
  "id": "KANBAN_ID"
}
```

### 2. [`get_file`](https://github.com/Hitet/mcp/blob/main/docs/discovery.md#get_file)

```json
{
  "id": "DOC_ID"
}
```

### 3. [`append_to_doc`](https://github.com/Hitet/mcp/blob/main/docs/documents.md#append_to_doc)

```json
{
  "doc_id": "DOC_ID",
  "markdown": "## Delivery snapshot\n\n- Completed: Prepare fixtures\n- Blocked: Translation review (waiting for copy)\n- Open: Check links"
}
```

**Next in this collection** · [Turn a process diagram into a runbook](turn-a-process-diagram-into-a-runbook.md)

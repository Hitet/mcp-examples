# Summarize a Kanban board for a weekly update

[All examples](../README.md) / [Multi-file workflows and maintenance](README.md) · **Writes to Hitet**

## Prompt

> Read the delivery board. Draft a weekly update grouped by completed, blocked and open work. After my review append it to the team log.

## What to verify

Check the log for an existing update first. Use a blocker only when explicitly recorded. A current snapshot alone cannot establish when a card moved.

## MCP arguments

[How to run examples](../README.md#how-to-use-the-examples) · Replace `KANBAN_ID`, `DOC_ID` with values from the selected file or prior results.

### 1. [`get_file`](https://github.com/Hitet/mcp/blob/main/docs/tools.md#get_file)

```json
{
  "id": "KANBAN_ID",
  "detail": "full"
}
```

### 2. [`get_file`](https://github.com/Hitet/mcp/blob/main/docs/tools.md#get_file)

```json
{
  "id": "DOC_ID",
  "detail": "full"
}
```

### 3. [`edit_file`](https://github.com/Hitet/mcp/blob/main/docs/tools.md#edit_file)

```json
{
  "id": "DOC_ID",
  "operations": [
    {
      "op": "add",
      "type": "markdown",
      "props": {
        "text": "## Delivery snapshot\n\n- Completed: Prepare fixtures\n- Blocked: Translation review (waiting for copy)\n- Open: Check links"
      }
    }
  ]
}
```

Next → [Turn a process diagram into a runbook](turn-a-process-diagram-into-a-runbook.md)

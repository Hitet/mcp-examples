# System architecture map

[All examples](../README.md) / [Software engineering](README.md) · **Creates files**

## Prompt

> Create a standalone Hitet mind map titled "System architecture map". Use these branches: Query layer (Filters, Pagination); Storage (Current database, Shadow replica); Observability (Mismatch counts, Tail latency). Add a separate Review branch with the question “Which boundary owns normalization of dates?”

## What to verify

Check for four first-level branches. "Shadow replica" should belong under "Storage". Leave the review question open until you have evidence.

## MCP arguments

[How to run examples](../README.md#how-to-use-the-examples) · Replace `MINDMAP_ID` with values from the selected file or prior results.

### 1. [`create_file`](https://github.com/Hitet/mcp/blob/main/docs/tools.md#create_file)

```json
{
  "kind": "mindmap",
  "title": "System architecture map",
  "content": "System architecture map\n- Query layer\n  - Filters\n  - Pagination\n- Storage\n  - Current database\n  - Shadow replica\n- Observability\n  - Mismatch counts\n  - Tail latency",
  "operations": [
    {
      "op": "update",
      "id": "file",
      "props": {
        "layout": "map"
      }
    }
  ]
}
```

### 2. [`edit_file`](https://github.com/Hitet/mcp/blob/main/docs/tools.md#edit_file)

```json
{
  "id": "MINDMAP_ID",
  "operations": [
    {
      "op": "add",
      "type": "outline",
      "props": {
        "text": "Review\n  Which boundary owns normalization of dates?"
      }
    }
  ]
}
```

Next → [Architecture decision record](architecture-decision-record.md)

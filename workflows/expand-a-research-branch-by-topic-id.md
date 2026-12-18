# Expand a research branch by topic ID

[All examples](../README.md) / [Multi-file workflows and maintenance](README.md) · **Writes to Hitet**

## Prompt

> Read the research map. Locate Mobile under Signup, then add Keyboard and Autofill beneath that exact topic.

## What to verify

When Mobile occurs twice, verify the parent in the outline. Replace TOPIC_ID with the selected node ID.

## MCP arguments

[How to run examples](../README.md#how-to-use-the-examples) · Replace `MINDMAP_ID`, `TOPIC_ID` with values from the selected file or prior results.

### 1. [`get_file`](https://github.com/Hitet/mcp/blob/main/docs/tools.md#get_file)

```json
{
  "id": "MINDMAP_ID",
  "detail": "full"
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
        "text": "Keyboard\nAutofill"
      },
      "parent": "TOPIC_ID"
    }
  ]
}
```

Next → [Move a task without losing assignments](move-a-task-without-losing-assignments.md)

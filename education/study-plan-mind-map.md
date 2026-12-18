# Study plan mind map

[All examples](../README.md) / [Teaching and learning](README.md) · **Creates files**

## Prompt

> Create a standalone Hitet mind map titled "Study plan mind map". Use these branches: Reading charts (Axes and units, Legends); Comparing values (Absolute difference, Relative change); Explaining results (One-sentence summary, Limits of the data). Add a separate Review branch with the question “Which task shows understanding beyond naming chart types?”

## What to verify

Check for four first-level branches. "Relative change" should belong under "Comparing values". Leave the review question open until you have evidence.

## MCP arguments

[How to run examples](../README.md#how-to-use-the-examples) · Replace `MINDMAP_ID` with values from the selected file or prior results.

### 1. [`create_file`](https://github.com/Hitet/mcp/blob/main/docs/tools.md#create_file)

```json
{
  "kind": "mindmap",
  "title": "Study plan mind map",
  "content": "Study plan mind map\n- Reading charts\n  - Axes and units\n  - Legends\n- Comparing values\n  - Absolute difference\n  - Relative change\n- Explaining results\n  - One-sentence summary\n  - Limits of the data",
  "operations": [
    {
      "op": "update",
      "id": "file",
      "props": {
        "layout": "down"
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
        "text": "Review\n  Which task shows understanding beyond naming chart types?"
      }
    }
  ]
}
```

Next → [Lesson plan for a chart workshop](lesson-plan-for-a-chart-workshop.md)

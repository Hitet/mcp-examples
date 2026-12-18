# Build a retrospective action plan from sticky notes

[All examples](../README.md) / [Multi-file workflows and maintenance](README.md) · **Writes to Hitet**

## Prompt

> Read my retrospective board. Group repeated observations. After I approve one theme, create a small experiment board with a measurable review step.

## What to verify

Three notes about slow review can come from one person. Count observations separately from participants.

## MCP arguments

[How to run examples](../README.md#how-to-use-the-examples) · Replace `BOARD_ID` with values from the selected file or prior results.

### 1. [`get_file`](https://github.com/Hitet/mcp/blob/main/docs/tools.md#get_file)

```json
{
  "id": "BOARD_ID",
  "detail": "full"
}
```

### 2. [`create_file`](https://github.com/Hitet/mcp/blob/main/docs/tools.md#create_file)

```json
{
  "kind": "kanban",
  "title": "Review turnaround experiment",
  "operations": [
    {
      "op": "add",
      "type": "list",
      "props": {
        "title": "Try"
      },
      "key": "list0"
    },
    {
      "op": "add",
      "type": "card",
      "props": {
        "title": "Reserve one daily review slot",
        "checklist": [
          {
            "text": "Record baseline time"
          },
          {
            "text": "Pilot for five days"
          },
          {
            "text": "Compare median wait"
          }
        ]
      },
      "parent": "list0"
    },
    {
      "op": "add",
      "type": "list",
      "props": {
        "title": "Measure"
      },
      "key": "list1"
    },
    {
      "op": "add",
      "type": "list",
      "props": {
        "title": "Decide"
      },
      "key": "list2"
    }
  ]
}
```

Next → [Create a decision log with a linked board](create-a-decision-log-with-a-linked-board.md)

# Build a retrospective action plan from sticky notes

[All examples](../README.md) / [Multi-file workflows and maintenance](README.md) · **Writes to Hitet**

## Prompt

> Read my retrospective board. Group repeated observations. After I approve one theme, create a small experiment board with a measurable review step.

## What to verify

Three notes about slow review can come from one person. Count observations separately from participants.

## MCP arguments

Replace `BOARD_ID` with values from your selected files or earlier results. Use each block as the arguments for its named tool. [How to run examples](../README.md#how-to-use-the-examples)

### 1. [`get_file`](https://github.com/Hitet/mcp/blob/main/docs/discovery.md#get_file)

```json
{
  "id": "BOARD_ID"
}
```

### 2. [`create_kanban`](https://github.com/Hitet/mcp/blob/main/docs/kanban.md#create_kanban)

```json
{
  "title": "Review turnaround experiment",
  "lists": [
    {
      "title": "Try",
      "cards": [
        {
          "title": "Reserve one daily review slot",
          "checklist": [
            "Record baseline time",
            "Pilot for five days",
            "Compare median wait"
          ]
        }
      ]
    },
    {
      "title": "Measure"
    },
    {
      "title": "Decide"
    }
  ]
}
```

**Next in this collection** · [Create a decision log with a linked board](create-a-decision-log-with-a-linked-board.md)

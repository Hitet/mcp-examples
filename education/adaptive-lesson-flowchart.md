# Adaptive lesson flowchart

[All examples](../README.md) / [Teaching and learning](README.md) · **Creates files**

An instructor is planning a short course on interpreting charts. Build practice around mistakes learners actually make.

## Prompt

> Draw "Adaptive lesson flowchart" in Hitet. Start at "Show sample chart" and ask "Identifies the units?". Yes leads to "Compare trends". No leads to "Review axis labels" and then back to the decision. Add this review reminder beside the flow: Use a different chart for the retry to check transfer.

## What to verify

Follow both exits from "Identifies the units?". Only "Review axis labels" should loop back. The reminder belongs beside the flow.

## MCP arguments

Replace `BOARD_ID` with values from your selected files or earlier results. Use each block as the arguments for its named tool. [How to run examples](../README.md#how-to-use-the-examples)

### 1. [`create_board`](https://github.com/Hitet/mcp/blob/main/docs/boards.md#create_board)

```json
{
  "title": "Adaptive lesson flowchart",
  "flowchart": {
    "direction": "TB",
    "nodes": [
      {
        "id": "begin",
        "label": "Show sample chart",
        "shape": "start"
      },
      {
        "id": "gate",
        "label": "Identifies the units?",
        "shape": "decision"
      },
      {
        "id": "pass",
        "label": "Compare trends",
        "shape": "end"
      },
      {
        "id": "retry",
        "label": "Review axis labels",
        "shape": "process"
      }
    ],
    "edges": [
      {
        "from": "begin",
        "to": "gate"
      },
      {
        "from": "gate",
        "to": "pass",
        "label": "Yes"
      },
      {
        "from": "gate",
        "to": "retry",
        "label": "No"
      },
      {
        "from": "retry",
        "to": "gate"
      }
    ]
  }
}
```

### 2. [`add_to_board`](https://github.com/Hitet/mcp/blob/main/docs/boards.md#add_to_board)

```json
{
  "board_id": "BOARD_ID",
  "stickies": [
    {
      "text": "Use a different chart for the retry to check transfer.",
      "color": "yellow"
    }
  ]
}
```

**Next in this collection** · [Study plan mind map](study-plan-mind-map.md)

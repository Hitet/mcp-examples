# Database migration decision flow

[All examples](../README.md) / [Software engineering](README.md) · **Creates files**

A reporting service is switching to a new data store. Keep the release reversible until output matches.

## Prompt

> Draw "Database migration decision flow" in Hitet. Start at "Compare shadow reads" and ask "Reports match?". Yes leads to "Switch reads". No leads to "Investigate mismatches" and then back to the decision. Add this review reminder beside the flow: Keep writes on the original path until parity is verified.

## What to verify

Follow both exits from "Reports match?". Only "Investigate mismatches" should loop back. The reminder belongs beside the flow.

## MCP arguments

Replace `BOARD_ID` with values from your selected files or earlier results. Use each block as the arguments for its named tool. [How to run examples](../README.md#how-to-use-the-examples)

### 1. [`create_board`](https://github.com/Hitet/mcp/blob/main/docs/boards.md#create_board)

```json
{
  "title": "Database migration decision flow",
  "flowchart": {
    "direction": "LR",
    "nodes": [
      {
        "id": "begin",
        "label": "Compare shadow reads",
        "shape": "start"
      },
      {
        "id": "gate",
        "label": "Reports match?",
        "shape": "decision"
      },
      {
        "id": "pass",
        "label": "Switch reads",
        "shape": "end"
      },
      {
        "id": "retry",
        "label": "Investigate mismatches",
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
      "text": "Keep writes on the original path until parity is verified.",
      "color": "yellow"
    }
  ]
}
```

**Next in this collection** · [System architecture map](system-architecture-map.md)

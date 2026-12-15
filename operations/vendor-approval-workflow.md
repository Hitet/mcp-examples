# Vendor approval workflow

[All examples](../README.md) / [Operations and procurement](README.md) · **Creates files**

A studio is choosing a print supplier for a small pilot. Keep evaluation criteria consistent between vendors.

## Prompt

> Draw "Vendor approval workflow" in Hitet. Start at "Receive sample" and ask "Meets print specification?". Yes leads to "Order pilot batch". No leads to "Request revised proof" and then back to the decision. Add this review reminder beside the flow: Keep a dated sample identifier with each decision.

## What to verify

Follow both exits from "Meets print specification?". Only "Request revised proof" should loop back. The reminder belongs beside the flow.

## MCP arguments

Replace `BOARD_ID` with values from your selected files or earlier results. Use each block as the arguments for its named tool. [How to run examples](../README.md#how-to-use-the-examples)

### 1. [`create_board`](https://github.com/Hitet/mcp/blob/main/docs/boards.md#create_board)

```json
{
  "title": "Vendor approval workflow",
  "flowchart": {
    "direction": "TB",
    "nodes": [
      {
        "id": "begin",
        "label": "Receive sample",
        "shape": "start"
      },
      {
        "id": "gate",
        "label": "Meets print specification?",
        "shape": "decision"
      },
      {
        "id": "pass",
        "label": "Order pilot batch",
        "shape": "end"
      },
      {
        "id": "retry",
        "label": "Request revised proof",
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
      "text": "Keep a dated sample identifier with each decision.",
      "color": "yellow"
    }
  ]
}
```

**Next in this collection** · [Supplier evaluation criteria](supplier-evaluation-criteria.md)

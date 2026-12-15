# Checkout validation flow

[All examples](../README.md) / [Design and accessibility](README.md) · **Creates files**

A design team is revising a checkout form. Test comprehension with a keyboard and a small screen.

## Prompt

> Draw "Checkout validation flow" in Hitet. Start at "Submit address" and ask "Fields complete?". Yes leads to "Show order review". No leads to "Focus first error" and then back to the decision. Add this review reminder beside the flow: Keep entered values available when the user corrects an error.

## What to verify

Follow both exits from "Fields complete?". Only "Focus first error" should loop back. The reminder belongs beside the flow.

## MCP arguments

Replace `BOARD_ID` with values from your selected files or earlier results. Use each block as the arguments for its named tool. [How to run examples](../README.md#how-to-use-the-examples)

### 1. [`create_board`](https://github.com/Hitet/mcp/blob/main/docs/boards.md#create_board)

```json
{
  "title": "Checkout validation flow",
  "flowchart": {
    "direction": "LR",
    "nodes": [
      {
        "id": "begin",
        "label": "Submit address",
        "shape": "start"
      },
      {
        "id": "gate",
        "label": "Fields complete?",
        "shape": "decision"
      },
      {
        "id": "pass",
        "label": "Show order review",
        "shape": "end"
      },
      {
        "id": "retry",
        "label": "Focus first error",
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
      "text": "Keep entered values available when the user corrects an error.",
      "color": "yellow"
    }
  ]
}
```

**Next in this collection** · [Design system inventory](design-system-inventory.md)

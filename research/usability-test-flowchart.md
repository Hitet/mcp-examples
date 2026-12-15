# Usability test flowchart

[All examples](../README.md) / [User research](README.md) · **Creates files**

Investigate why readers abandon a newsletter signup. Keep participant identities out of shared notes.

## Prompt

> Draw "Usability test flowchart" in Hitet. Start at "Show landing page" and ask "Finds signup unaided?". Yes leads to "Observe submission". No leads to "Ask where they looked" and then back to the decision. Add this review reminder beside the flow: Do not reveal the button before recording the first attempt.

## What to verify

Follow both exits from "Finds signup unaided?". Only "Ask where they looked" should loop back. The reminder belongs beside the flow.

## MCP arguments

Replace `BOARD_ID` with values from your selected files or earlier results. Use each block as the arguments for its named tool. [How to run examples](../README.md#how-to-use-the-examples)

### 1. [`create_board`](https://github.com/Hitet/mcp/blob/main/docs/boards.md#create_board)

```json
{
  "title": "Usability test flowchart",
  "flowchart": {
    "direction": "LR",
    "nodes": [
      {
        "id": "begin",
        "label": "Show landing page",
        "shape": "start"
      },
      {
        "id": "gate",
        "label": "Finds signup unaided?",
        "shape": "decision"
      },
      {
        "id": "pass",
        "label": "Observe submission",
        "shape": "end"
      },
      {
        "id": "retry",
        "label": "Ask where they looked",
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
      "text": "Do not reveal the button before recording the first attempt.",
      "color": "yellow"
    }
  ]
}
```

**Next in this collection** · [Customer journey map](customer-journey-map.md)

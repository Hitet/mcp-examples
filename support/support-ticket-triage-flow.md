# Support ticket triage flow

[All examples](../README.md) / [Customer support](README.md) · **Creates files**

A support team is reducing repeat contacts about missing exports. Separate reproduction work from customer communication.

## Prompt

> Draw "Support ticket triage flow" in Hitet. Start at "Review export issue" and ask "Reproducible with sample data?". Yes leads to "Send to engineering". No leads to "Request minimal steps" and then back to the decision. Add this review reminder beside the flow: Remove customer data before sharing a reproduction.

## What to verify

Follow both exits from "Reproducible with sample data?". Only "Request minimal steps" should loop back. The reminder belongs beside the flow.

## MCP arguments

Replace `BOARD_ID` with values from your selected files or earlier results. Use each block as the arguments for its named tool. [How to run examples](../README.md#how-to-use-the-examples)

### 1. [`create_board`](https://github.com/Hitet/mcp/blob/main/docs/boards.md#create_board)

```json
{
  "title": "Support ticket triage flow",
  "flowchart": {
    "direction": "LR",
    "nodes": [
      {
        "id": "begin",
        "label": "Review export issue",
        "shape": "start"
      },
      {
        "id": "gate",
        "label": "Reproducible with sample data?",
        "shape": "decision"
      },
      {
        "id": "pass",
        "label": "Send to engineering",
        "shape": "end"
      },
      {
        "id": "retry",
        "label": "Request minimal steps",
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
      "text": "Remove customer data before sharing a reproduction.",
      "color": "yellow"
    }
  ]
}
```

**Next in this collection** · [Help center structure](help-center-structure.md)

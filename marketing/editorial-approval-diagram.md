# Editorial approval diagram

[All examples](../README.md) / [Content and marketing](README.md) · **Creates files**

A small editorial team is preparing a comparison guide. Review claims before scheduling distribution.

## Prompt

> Draw "Editorial approval diagram" in Hitet. Start at "Submit draft" and ask "Claims supported?". Yes leads to "Schedule article". No leads to "Request sources" and then back to the decision. Add this review reminder beside the flow: Check the dates of price comparisons before approval.

## What to verify

Follow both exits from "Claims supported?". Only "Request sources" should loop back. The reminder belongs beside the flow.

## MCP arguments

Replace `BOARD_ID` with values from your selected files or earlier results. Use each block as the arguments for its named tool. [How to run examples](../README.md#how-to-use-the-examples)

### 1. [`create_board`](https://github.com/Hitet/mcp/blob/main/docs/boards.md#create_board)

```json
{
  "title": "Editorial approval diagram",
  "flowchart": {
    "direction": "TB",
    "nodes": [
      {
        "id": "begin",
        "label": "Submit draft",
        "shape": "start"
      },
      {
        "id": "gate",
        "label": "Claims supported?",
        "shape": "decision"
      },
      {
        "id": "pass",
        "label": "Schedule article",
        "shape": "end"
      },
      {
        "id": "retry",
        "label": "Request sources",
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
      "text": "Check the dates of price comparisons before approval.",
      "color": "yellow"
    }
  ]
}
```

**Next in this collection** · [SEO topic cluster map](seo-topic-cluster-map.md)

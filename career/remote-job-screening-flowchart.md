# Remote job screening flowchart

[All examples](../README.md) / [Career planning and job search](README.md) · **Creates files**

A job seeker is moving into product analytics. Keep employer requirements separate from personal preferences.

## Prompt

> Draw "Remote job screening flowchart" in Hitet. Start at "Read listing" and ask "Location and hours fit?". Yes leads to "Review skill match". No leads to "Record reason to skip" and then back to the decision. Add this review reminder beside the flow: Check eligibility against the original posting before investing time.

## What to verify

Follow both exits from "Location and hours fit?". Only "Record reason to skip" should loop back. The reminder belongs beside the flow.

## MCP arguments

Replace `BOARD_ID` with values from your selected files or earlier results. Use each block as the arguments for its named tool. [How to run examples](../README.md#how-to-use-the-examples)

### 1. [`create_board`](https://github.com/Hitet/mcp/blob/main/docs/boards.md#create_board)

```json
{
  "title": "Remote job screening flowchart",
  "flowchart": {
    "direction": "TB",
    "nodes": [
      {
        "id": "begin",
        "label": "Read listing",
        "shape": "start"
      },
      {
        "id": "gate",
        "label": "Location and hours fit?",
        "shape": "decision"
      },
      {
        "id": "pass",
        "label": "Review skill match",
        "shape": "end"
      },
      {
        "id": "retry",
        "label": "Record reason to skip",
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
      "text": "Check eligibility against the original posting before investing time.",
      "color": "yellow"
    }
  ]
}
```

**Next in this collection** · [Career roadmap for product analytics](career-roadmap-for-product-analytics.md)

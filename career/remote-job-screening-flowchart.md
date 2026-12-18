# Remote job screening flowchart

[All examples](../README.md) / [Career planning and job search](README.md) · **Creates files**

## Prompt

> Draw "Remote job screening flowchart" in Hitet. Start at "Read listing" and ask "Location and hours fit?". Yes leads to "Review skill match". No leads to "Record reason to skip" and then back to the decision. Add this review reminder beside the flow: Check eligibility against the original posting before investing time.

## What to verify

Follow both exits from "Location and hours fit?". Only "Record reason to skip" should loop back. The reminder belongs beside the flow.

## MCP arguments

[How to run examples](../README.md#how-to-use-the-examples) · Replace `BOARD_ID` with values from the selected file or prior results.

### 1. [`create_file`](https://github.com/Hitet/mcp/blob/main/docs/tools.md#create_file)

```json
{
  "kind": "board",
  "title": "Remote job screening flowchart",
  "operations": [
    {
      "op": "add",
      "type": "flowchart",
      "props": {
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
  ]
}
```

### 2. [`edit_file`](https://github.com/Hitet/mcp/blob/main/docs/tools.md#edit_file)

```json
{
  "id": "BOARD_ID",
  "operations": [
    {
      "op": "add",
      "type": "sticky",
      "props": {
        "text": "Check eligibility against the original posting before investing time.",
        "tone": "yellow"
      }
    }
  ]
}
```

Next → [Career roadmap for product analytics](career-roadmap-for-product-analytics.md)

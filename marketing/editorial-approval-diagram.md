# Editorial approval diagram

[All examples](../README.md) / [Content and marketing](README.md) · **Creates files**

## Prompt

> Draw "Editorial approval diagram" in Hitet. Start at "Submit draft" and ask "Claims supported?". Yes leads to "Schedule article". No leads to "Request sources" and then back to the decision. Add this review reminder beside the flow: Check the dates of price comparisons before approval.

## What to verify

Follow both exits from "Claims supported?". Only "Request sources" should loop back. The reminder belongs beside the flow.

## MCP arguments

[How to run examples](../README.md#how-to-use-the-examples) · Replace `BOARD_ID` with values from the selected file or prior results.

### 1. [`create_file`](https://github.com/Hitet/mcp/blob/main/docs/tools.md#create_file)

```json
{
  "kind": "board",
  "title": "Editorial approval diagram",
  "operations": [
    {
      "op": "add",
      "type": "flowchart",
      "props": {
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
        "text": "Check the dates of price comparisons before approval.",
        "tone": "yellow"
      }
    }
  ]
}
```

Next → [SEO topic cluster map](seo-topic-cluster-map.md)

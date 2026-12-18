# Adaptive lesson flowchart

[All examples](../README.md) / [Teaching and learning](README.md) · **Creates files**

## Prompt

> Draw "Adaptive lesson flowchart" in Hitet. Start at "Show sample chart" and ask "Identifies the units?". Yes leads to "Compare trends". No leads to "Review axis labels" and then back to the decision. Add this review reminder beside the flow: Use a different chart for the retry to check transfer.

## What to verify

Follow both exits from "Identifies the units?". Only "Review axis labels" should loop back. The reminder belongs beside the flow.

## MCP arguments

[How to run examples](../README.md#how-to-use-the-examples) · Replace `BOARD_ID` with values from the selected file or prior results.

### 1. [`create_file`](https://github.com/Hitet/mcp/blob/main/docs/tools.md#create_file)

```json
{
  "kind": "board",
  "title": "Adaptive lesson flowchart",
  "operations": [
    {
      "op": "add",
      "type": "flowchart",
      "props": {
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
        "text": "Use a different chart for the retry to check transfer.",
        "tone": "yellow"
      }
    }
  ]
}
```

Next → [Study plan mind map](study-plan-mind-map.md)

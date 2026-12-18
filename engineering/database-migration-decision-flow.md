# Database migration decision flow

[All examples](../README.md) / [Software engineering](README.md) · **Creates files**

## Prompt

> Draw "Database migration decision flow" in Hitet. Start at "Compare shadow reads" and ask "Reports match?". Yes leads to "Switch reads". No leads to "Investigate mismatches" and then back to the decision. Add this review reminder beside the flow: Keep writes on the original path until parity is verified.

## What to verify

Follow both exits from "Reports match?". Only "Investigate mismatches" should loop back. The reminder belongs beside the flow.

## MCP arguments

[How to run examples](../README.md#how-to-use-the-examples) · Replace `BOARD_ID` with values from the selected file or prior results.

### 1. [`create_file`](https://github.com/Hitet/mcp/blob/main/docs/tools.md#create_file)

```json
{
  "kind": "board",
  "title": "Database migration decision flow",
  "operations": [
    {
      "op": "add",
      "type": "flowchart",
      "props": {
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
        "text": "Keep writes on the original path until parity is verified.",
        "tone": "yellow"
      }
    }
  ]
}
```

Next → [System architecture map](system-architecture-map.md)

# Vendor approval workflow

[All examples](../README.md) / [Operations and procurement](README.md) · **Creates files**

## Prompt

> Draw "Vendor approval workflow" in Hitet. Start at "Receive sample" and ask "Meets print specification?". Yes leads to "Order pilot batch". No leads to "Request revised proof" and then back to the decision. Add this review reminder beside the flow: Keep a dated sample identifier with each decision.

## What to verify

Follow both exits from "Meets print specification?". Only "Request revised proof" should loop back. The reminder belongs beside the flow.

## MCP arguments

[How to run examples](../README.md#how-to-use-the-examples) · Replace `BOARD_ID` with values from the selected file or prior results.

### 1. [`create_file`](https://github.com/Hitet/mcp/blob/main/docs/tools.md#create_file)

```json
{
  "kind": "board",
  "title": "Vendor approval workflow",
  "operations": [
    {
      "op": "add",
      "type": "flowchart",
      "props": {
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
        "text": "Keep a dated sample identifier with each decision.",
        "tone": "yellow"
      }
    }
  ]
}
```

Next → [Supplier evaluation criteria](supplier-evaluation-criteria.md)

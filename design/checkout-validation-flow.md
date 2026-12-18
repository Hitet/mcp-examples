# Checkout validation flow

[All examples](../README.md) / [Design and accessibility](README.md) · **Creates files**

## Prompt

> Draw "Checkout validation flow" in Hitet. Start at "Submit address" and ask "Fields complete?". Yes leads to "Show order review". No leads to "Focus first error" and then back to the decision. Add this review reminder beside the flow: Keep entered values available when the user corrects an error.

## What to verify

Follow both exits from "Fields complete?". Only "Focus first error" should loop back. The reminder belongs beside the flow.

## MCP arguments

[How to run examples](../README.md#how-to-use-the-examples) · Replace `BOARD_ID` with values from the selected file or prior results.

### 1. [`create_file`](https://github.com/Hitet/mcp/blob/main/docs/tools.md#create_file)

```json
{
  "kind": "board",
  "title": "Checkout validation flow",
  "operations": [
    {
      "op": "add",
      "type": "flowchart",
      "props": {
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
        "text": "Keep entered values available when the user corrects an error.",
        "tone": "yellow"
      }
    }
  ]
}
```

Next → [Design system inventory](design-system-inventory.md)

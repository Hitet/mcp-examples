# Usability test flowchart

[All examples](../README.md) / [User research](README.md) · **Creates files**

## Prompt

> Draw "Usability test flowchart" in Hitet. Start at "Show landing page" and ask "Finds signup unaided?". Yes leads to "Observe submission". No leads to "Ask where they looked" and then back to the decision. Add this review reminder beside the flow: Do not reveal the button before recording the first attempt.

## What to verify

Follow both exits from "Finds signup unaided?". Only "Ask where they looked" should loop back. The reminder belongs beside the flow.

## MCP arguments

[How to run examples](../README.md#how-to-use-the-examples) · Replace `BOARD_ID` with values from the selected file or prior results.

### 1. [`create_file`](https://github.com/Hitet/mcp/blob/main/docs/tools.md#create_file)

```json
{
  "kind": "board",
  "title": "Usability test flowchart",
  "operations": [
    {
      "op": "add",
      "type": "flowchart",
      "props": {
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
        "text": "Do not reveal the button before recording the first attempt.",
        "tone": "yellow"
      }
    }
  ]
}
```

Next → [Customer journey map](customer-journey-map.md)

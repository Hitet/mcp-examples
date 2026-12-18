# SWOT analysis workshop

[All examples](../README.md) / [Whiteboard layouts and visual workshops](README.md) · **Creates files**

## Prompt

> Create a Hitet SWOT canvas with four colored quadrants. Use an in-house editor, limited translation time, a partner newsletter and a competing launch as sample entries.

## What to verify

Strengths and weaknesses describe internal factors. Opportunities and threats describe the environment. Replace the four samples during the workshop.

## MCP arguments

[How to run examples](../README.md#how-to-use-the-examples)

### 1. [`create_file`](https://github.com/Hitet/mcp/blob/main/docs/tools.md#create_file)

```json
{
  "kind": "board",
  "title": "SWOT workshop",
  "operations": [
    {
      "op": "add",
      "type": "sticky",
      "props": {
        "text": "Strengths\nIn-house editor",
        "x": 0,
        "y": 0,
        "width": 260,
        "height": 180,
        "fill": "#bbf7d0"
      }
    },
    {
      "op": "add",
      "type": "sticky",
      "props": {
        "text": "Weaknesses\nLimited translation time",
        "x": 300,
        "y": 0,
        "width": 260,
        "height": 180,
        "fill": "#fecaca"
      }
    },
    {
      "op": "add",
      "type": "sticky",
      "props": {
        "text": "Opportunities\nPartner newsletter",
        "x": 0,
        "y": 220,
        "width": 260,
        "height": 180,
        "fill": "#bfdbfe"
      }
    },
    {
      "op": "add",
      "type": "sticky",
      "props": {
        "text": "Threats\nCompeting launch",
        "x": 300,
        "y": 220,
        "width": 260,
        "height": 180,
        "fill": "#fde68a"
      }
    }
  ]
}
```

Next → [Start stop continue retrospective](start-stop-continue-retrospective.md)

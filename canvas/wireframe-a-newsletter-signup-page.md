# Wireframe a newsletter signup page

[All examples](../README.md) / [Whiteboard layouts and visual workshops](README.md) · **Creates files**

## Prompt

> Sketch a low-fidelity signup panel with a heading, an email placeholder and a Subscribe button.

## What to verify

These are editable shapes. The button is illustrative. Use a Hitet form to collect real answers.

## MCP arguments

[How to run examples](../README.md#how-to-use-the-examples)

### 1. [`create_file`](https://github.com/Hitet/mcp/blob/main/docs/tools.md#create_file)

```json
{
  "kind": "board",
  "title": "Newsletter wireframe",
  "operations": [
    {
      "op": "add",
      "type": "text",
      "props": {
        "text": "Weekly design notes",
        "x": 40,
        "y": 40,
        "width": 320,
        "height": 50
      }
    },
    {
      "op": "add",
      "type": "rectangle",
      "props": {
        "text": "Email address",
        "x": 40,
        "y": 115,
        "width": 320,
        "height": 56
      }
    },
    {
      "op": "add",
      "type": "pill",
      "props": {
        "text": "Subscribe",
        "x": 40,
        "y": 195,
        "width": 160,
        "height": 50,
        "fill": "#bfdbfe"
      }
    }
  ]
}
```

Next → [Brainstorm beside a mind map](brainstorm-beside-a-mind-map.md)

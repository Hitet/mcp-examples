# Hybrid event readiness flow

[All examples](../README.md) / [Event planning](README.md) · **Creates files**

## Prompt

> Draw "Hybrid event readiness flow" in Hitet. Start at "Run audio check" and ask "Remote audience can hear?". Yes leads to "Start session". No leads to "Switch audio source" and then back to the decision. Add this review reminder beside the flow: Repeat the check from a participant device.

## What to verify

Follow both exits from "Remote audience can hear?". Only "Switch audio source" should loop back. The reminder belongs beside the flow.

## MCP arguments

[How to run examples](../README.md#how-to-use-the-examples) · Replace `BOARD_ID` with values from the selected file or prior results.

### 1. [`create_file`](https://github.com/Hitet/mcp/blob/main/docs/tools.md#create_file)

```json
{
  "kind": "board",
  "title": "Hybrid event readiness flow",
  "operations": [
    {
      "op": "add",
      "type": "flowchart",
      "props": {
        "direction": "LR",
        "nodes": [
          {
            "id": "begin",
            "label": "Run audio check",
            "shape": "start"
          },
          {
            "id": "gate",
            "label": "Remote audience can hear?",
            "shape": "decision"
          },
          {
            "id": "pass",
            "label": "Start session",
            "shape": "end"
          },
          {
            "id": "retry",
            "label": "Switch audio source",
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
        "text": "Repeat the check from a participant device.",
        "tone": "yellow"
      }
    }
  ]
}
```

Next → [Conference planning map](conference-planning-map.md)

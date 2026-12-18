# Feature rollout flowchart

[All examples](../README.md) / [Product management](README.md) · **Creates files**

## Prompt

> Draw "Feature rollout flowchart" in Hitet. Start at "Enroll pilot" and ask "Activation improves?". Yes leads to "Expand cohort". No leads to "Interview drop-offs" and then back to the decision. Add this review reminder beside the flow: Pause if support tickets rise even when activation improves.

## What to verify

Follow both exits from "Activation improves?". Only "Interview drop-offs" should loop back. The reminder belongs beside the flow.

## MCP arguments

[How to run examples](../README.md#how-to-use-the-examples) · Replace `BOARD_ID` with values from the selected file or prior results.

### 1. [`create_file`](https://github.com/Hitet/mcp/blob/main/docs/tools.md#create_file)

```json
{
  "kind": "board",
  "title": "Feature rollout flowchart",
  "operations": [
    {
      "op": "add",
      "type": "flowchart",
      "props": {
        "direction": "TB",
        "nodes": [
          {
            "id": "begin",
            "label": "Enroll pilot",
            "shape": "start"
          },
          {
            "id": "gate",
            "label": "Activation improves?",
            "shape": "decision"
          },
          {
            "id": "pass",
            "label": "Expand cohort",
            "shape": "end"
          },
          {
            "id": "retry",
            "label": "Interview drop-offs",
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
        "text": "Pause if support tickets rise even when activation improves.",
        "tone": "yellow"
      }
    }
  ]
}
```

Next → [Product discovery tree](product-discovery-tree.md)

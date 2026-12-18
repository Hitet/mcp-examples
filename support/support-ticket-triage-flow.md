# Support ticket triage flow

[All examples](../README.md) / [Customer support](README.md) · **Creates files**

## Prompt

> Draw "Support ticket triage flow" in Hitet. Start at "Review export issue" and ask "Reproducible with sample data?". Yes leads to "Send to engineering". No leads to "Request minimal steps" and then back to the decision. Add this review reminder beside the flow: Remove customer data before sharing a reproduction.

## What to verify

Follow both exits from "Reproducible with sample data?". Only "Request minimal steps" should loop back. The reminder belongs beside the flow.

## MCP arguments

[How to run examples](../README.md#how-to-use-the-examples) · Replace `BOARD_ID` with values from the selected file or prior results.

### 1. [`create_file`](https://github.com/Hitet/mcp/blob/main/docs/tools.md#create_file)

```json
{
  "kind": "board",
  "title": "Support ticket triage flow",
  "operations": [
    {
      "op": "add",
      "type": "flowchart",
      "props": {
        "direction": "LR",
        "nodes": [
          {
            "id": "begin",
            "label": "Review export issue",
            "shape": "start"
          },
          {
            "id": "gate",
            "label": "Reproducible with sample data?",
            "shape": "decision"
          },
          {
            "id": "pass",
            "label": "Send to engineering",
            "shape": "end"
          },
          {
            "id": "retry",
            "label": "Request minimal steps",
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
        "text": "Remove customer data before sharing a reproduction.",
        "tone": "yellow"
      }
    }
  ]
}
```

Next → [Help center structure](help-center-structure.md)

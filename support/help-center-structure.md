# Help center structure

[All examples](../README.md) / [Customer support](README.md) · **Creates files**

## Prompt

> Create a standalone Hitet mind map titled "Help center structure". Use these branches: Getting started (First export, Supported formats); Troubleshooting (Blank rows, Wrong date range); Escalation (Sample file, Expected output). Add a separate Review branch with the question “Can a reader distinguish missing data from a filter error?”

## What to verify

Check for four first-level branches. "Wrong date range" should belong under "Troubleshooting". Leave the review question open until you have evidence.

## MCP arguments

[How to run examples](../README.md#how-to-use-the-examples) · Replace `MINDMAP_ID` with values from the selected file or prior results.

### 1. [`create_file`](https://github.com/Hitet/mcp/blob/main/docs/tools.md#create_file)

```json
{
  "kind": "mindmap",
  "title": "Help center structure",
  "content": "Help center structure\n- Getting started\n  - First export\n  - Supported formats\n- Troubleshooting\n  - Blank rows\n  - Wrong date range\n- Escalation\n  - Sample file\n  - Expected output",
  "operations": [
    {
      "op": "update",
      "id": "file",
      "props": {
        "layout": "map"
      }
    }
  ]
}
```

### 2. [`edit_file`](https://github.com/Hitet/mcp/blob/main/docs/tools.md#edit_file)

```json
{
  "id": "MINDMAP_ID",
  "operations": [
    {
      "op": "add",
      "type": "outline",
      "props": {
        "text": "Review\n  Can a reader distinguish missing data from a filter error?"
      }
    }
  ]
}
```

Next → [Support handoff template](support-handoff-template.md)

# Supplier evaluation criteria

[All examples](../README.md) / [Operations and procurement](README.md) · **Creates files**

## Prompt

> Create a standalone Hitet mind map titled "Supplier evaluation criteria". Use these branches: Quality (Color match, Paper weight); Delivery (Lead time, Packaging); Service (Proof turnaround, Correction process). Add a separate Review branch with the question “Which requirement disqualifies a supplier regardless of price?”

## What to verify

Check for four first-level branches. "Packaging" should belong under "Delivery". Leave the review question open until you have evidence.

## MCP arguments

[How to run examples](../README.md#how-to-use-the-examples) · Replace `MINDMAP_ID` with values from the selected file or prior results.

### 1. [`create_file`](https://github.com/Hitet/mcp/blob/main/docs/tools.md#create_file)

```json
{
  "kind": "mindmap",
  "title": "Supplier evaluation criteria",
  "content": "Supplier evaluation criteria\n- Quality\n  - Color match\n  - Paper weight\n- Delivery\n  - Lead time\n  - Packaging\n- Service\n  - Proof turnaround\n  - Correction process",
  "operations": [
    {
      "op": "update",
      "id": "file",
      "props": {
        "layout": "right"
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
        "text": "Review\n  Which requirement disqualifies a supplier regardless of price?"
      }
    }
  ]
}
```

Next → [Standard operating procedure for sample review](standard-operating-procedure-for-sample-review.md)

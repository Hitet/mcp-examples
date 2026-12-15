# Supplier evaluation criteria

[All examples](../README.md) / [Operations and procurement](README.md) · **Creates files**

A studio is choosing a print supplier for a small pilot. Keep evaluation criteria consistent between vendors.

## Prompt

> Create a standalone Hitet mind map titled "Supplier evaluation criteria". Use these branches: Quality (Color match, Paper weight); Delivery (Lead time, Packaging); Service (Proof turnaround, Correction process). Add a separate Review branch with the question “Which requirement disqualifies a supplier regardless of price?”

## What to verify

Check for four first-level branches. "Packaging" should belong under "Delivery". Leave the review question open until you have evidence.

## MCP arguments

Replace `MINDMAP_ID` with values from your selected files or earlier results. Use each block as the arguments for its named tool. [How to run examples](../README.md#how-to-use-the-examples)

### 1. [`create_mindmap`](https://github.com/Hitet/mcp/blob/main/docs/mind-maps.md#create_mindmap)

```json
{
  "outline": "Supplier evaluation criteria\n- Quality\n  - Color match\n  - Paper weight\n- Delivery\n  - Lead time\n  - Packaging\n- Service\n  - Proof turnaround\n  - Correction process",
  "layout": "right"
}
```

### 2. [`add_to_mindmap`](https://github.com/Hitet/mcp/blob/main/docs/mind-maps.md#add_to_mindmap)

```json
{
  "mindmap_id": "MINDMAP_ID",
  "outline": "- Review\n  - Which requirement disqualifies a supplier regardless of price?"
}
```

**Next in this collection** · [Standard operating procedure for sample review](standard-operating-procedure-for-sample-review.md)

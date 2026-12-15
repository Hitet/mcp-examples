# Compare two versions of a proposal

[All examples](../README.md) / [Workspace search and handoffs](README.md) · **Read only**

## Prompt

> Read the two Hitet docs I select. Show a table of scope changes, new commitments and missing decisions. Quote a short supporting line for each difference.

## What to verify

Compare content, not just titles. Report which document you treated as the baseline. The assistant performs the comparison.

## MCP arguments

Replace `BASELINE_DOC_ID`, `REVISED_DOC_ID` with values from your selected files or earlier results. Use each block as the arguments for its named tool. [How to run examples](../README.md#how-to-use-the-examples)

### 1. [`get_file`](https://github.com/Hitet/mcp/blob/main/docs/discovery.md#get_file)

```json
{
  "id": "BASELINE_DOC_ID"
}
```

### 2. [`get_file`](https://github.com/Hitet/mcp/blob/main/docs/discovery.md#get_file)

```json
{
  "id": "REVISED_DOC_ID"
}
```

**Next in this collection** · [Check for duplicate project boards](check-for-duplicate-project-boards.md)

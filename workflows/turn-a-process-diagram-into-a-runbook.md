# Turn a process diagram into a runbook

[All examples](../README.md) / [Multi-file workflows and maintenance](README.md) · **Writes to Hitet**

## Prompt

> Read the approval board, trace labeled arrows and create a runbook with each decision and retry path. Flag unlabeled exits for review.

## What to verify

Compare the runbook against every outgoing connector. This sample assumes a single approval gate.

## MCP arguments

Replace `BOARD_ID` with values from your selected files or earlier results. Use each block as the arguments for its named tool. [How to run examples](../README.md#how-to-use-the-examples)

### 1. [`get_file`](https://github.com/Hitet/mcp/blob/main/docs/discovery.md#get_file)

```json
{
  "id": "BOARD_ID"
}
```

### 2. [`create_doc`](https://github.com/Hitet/mcp/blob/main/docs/documents.md#create_doc)

```json
{
  "title": "Approval runbook",
  "markdown": "1. Prepare the draft.\n2. Request approval.\n3. If approved, publish.\n4. Otherwise revise and return to step 2."
}
```

**Next in this collection** · [Expand a research branch by topic ID](expand-a-research-branch-by-topic-id.md)

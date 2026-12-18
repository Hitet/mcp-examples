# Turn a process diagram into a runbook

[All examples](../README.md) / [Multi-file workflows and maintenance](README.md) · **Writes to Hitet**

## Prompt

> Read the approval board, trace labeled arrows and create a runbook with each decision and retry path. Flag unlabeled exits for review.

## What to verify

Compare the runbook against every outgoing connector. This sample assumes a single approval gate.

## MCP arguments

[How to run examples](../README.md#how-to-use-the-examples) · Replace `BOARD_ID` with values from the selected file or prior results.

### 1. [`get_file`](https://github.com/Hitet/mcp/blob/main/docs/tools.md#get_file)

```json
{
  "id": "BOARD_ID",
  "detail": "full"
}
```

### 2. [`create_file`](https://github.com/Hitet/mcp/blob/main/docs/tools.md#create_file)

```json
{
  "kind": "doc",
  "title": "Approval runbook",
  "content": "1. Prepare the draft.\n2. Request approval.\n3. If approved, publish.\n4. Otherwise revise and return to step 2."
}
```

Next → [Expand a research branch by topic ID](expand-a-research-branch-by-topic-id.md)

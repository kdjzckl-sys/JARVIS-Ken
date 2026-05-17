# Agent Build Task Template

Use when designing or building an AI agent, tool, or automated workflow.

## Optimized Prompt skeleton

Agent: [name + one-line purpose]
Trigger: [how it's invoked]
Inputs: [what the user/system provides]
Steps:
1. [step]
2. [step]
3. [step]
Outputs: [exact format/sections]
Constraints: [latency, tools allowed, refusal rules]
Acceptance criteria:
- [observable behavior 1]
- [observable behavior 2]

## Rules

- Define inputs and outputs as schemas, not prose.
- List steps as imperatives, not narration.
- Specify which tools the agent may/may not use.
- Always include acceptance criteria — otherwise the agent drifts.
- Drop philosophy ("the agent should think like..."). Replace with rules.

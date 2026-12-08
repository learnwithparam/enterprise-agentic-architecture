# Pin the model with Agent SDK options

## 1. Hook & Goal

**The problem:** the eval gate passed on Claude Haiku 5.5. Production must run that exact model with that
exact prompt. Nothing from the machine it runs on may change what the agent can do. That means a
developer's `~/.claude` settings, plugins, MCP servers or slash commands. Nothing may change which model a
background call uses either.

**Before:** the Agent SDK starts the Claude Code runtime with whatever settings it finds. A plugin adds a
tool. A settings file switches the small model. So the run that passed the gate is not the run in
production.

**After:** `agents._options` builds every agent's `ClaudeAgentOptions` the same way. It has `model` pinned,
`setting_sources=[]`, `strict_mcp_config=True`, no plugins, slash commands disabled, built-in tools off. The background model environment variables are pinned to the same id. Every result is checked for the
models it used. The cost comes from the tokens, at Haiku 5.5 prices.

**Your goal:** By the end of this lab you can do the following.

- Prove that every agent runs on an allowed model with nothing loaded from your machine.
- Compute the bill for a call from its token counts.

## 2. Picture & Mental Model

```mermaid
flowchart LR
    A[Agent options built in one place] --> B[Model pinned and settings sources empty]
    B --> C[No plugins and no slash commands]
    B --> D[Background model variables set to the same id]
    C --> E[Run on claude-haiku-5-5 only]
    D --> E
    E --> F[Any other model in the result is refused]
```

> **Shows:** the path one request takes in this lab, from the first check to the result.

| Check | What the test proves |
|---|---|
| 1 | All three agents run on `claude-haiku-5-5` with no local settings, plugins or stray MCP servers. |
| 2 | A result that touched any other model is refused, in replay and live. |
| 3 | Changing a system prompt changes the recording key, so an old recording cannot pass for the new prompt. |
| 4 | The bill comes from token counts at $0.10 per million input and $0.50 per million output tokens. |

## 3. Hands-On Steps

Before you start: [uv](https://docs.astral.sh/uv/) only. No Floci or API key is needed.

The first 2 steps are the `# Step` comments in `check_models`. Read each one in the code, then run the lab.

### Step 1: Find every model the run used that is not on the list.

Open `src/hcpagents/agents.py` and find `def check_models`. The comment `# Step 1: Find every model the run used that is not on the list.` is inside it.

**Expect:** you find the comment `# Step 1: Find every model the run used that is not on the list.` in `check_models`.

**Fix if stuck:** search `src/hcpagents/agents.py` for `# Step 1`.

### Step 2: Refuse the run and name those models.

Open `src/hcpagents/agents.py` and find `def check_models`. The comment `# Step 2: Refuse the run and name those models.` is inside it.

**Expect:** you find the comment `# Step 2: Refuse the run and name those models.` in `check_models`.

**Fix if stuck:** search `src/hcpagents/agents.py` for `# Step 2`.

### Step 3: Run the lab

```bash
make lab N=pin-the-model-with-agent-sdk-options
```

Expect: 4 passed

**Fix if stuck:** check what the lab needs. [uv](https://docs.astral.sh/uv/) only. No Floci or API key is needed.

### Step 4: Break it and watch the test fail

In `src/hcpagents/agents.py`, change `setting_sources=[]` to `setting_sources=["user"]` and rerun the
lab. The isolation test fails: the agent would now load your own Claude settings. Put it back.

**Expect:** The isolation test fails: the agent would now load your own Claude settings.

**Fix if stuck:** put the code back as it was, then run `make lab N=pin-the-model-with-agent-sdk-options` again. It must pass.

## 4. Code Pointer

- `src/hcpagents/agents.py`: `ALLOWED_MODELS`, `PRICES`, `_options`, `check_models`, `recording_key`, `Spend`.
- `docs/adr/0007-model-allowlist-and-isolated.md` and `docs/adr/0006-replay-recordings.md`.

The same options are used with `CLAUDE_CODE_USE_BEDROCK=1` and a Bedrock inference profile for Haiku 5.5 in
the client's region. The spend cap per case and per session stays in code. The runtime's own budget is a
backstop, not the control.

## 5. Self-Check

**Question:** Why does a prompt change make old recordings useless?

**Answer:** The prompt is part of the recording key, so an old recording cannot pass for the new prompt.

**Question:** What goes wrong if the agent loads your own Claude settings?

**Answer:** Your settings could change its model or tools, so the run is no longer the one we tested.

### Try next

Pick a learner issue. Write the test that fails first, then fix it.

- [#19 Test the container choice](https://github.com/learnwithparam/enterprise-agentic-architecture/issues/19)
- [Every open learner issue](https://github.com/learnwithparam/enterprise-agentic-architecture/issues?q=is%3Aopen+label%3Aassignment)

### New words

- **Agent SDK**: The kit that runs the Claude Code engine from your code.
- **pinned**: Fixed to one value so it cannot change.
- **setting sources**: The places where the engine looks for settings.
- **recording key**: The fingerprint that matches a saved run to its prompt.

**Next:** [Pick the model with a router](../pick-the-model-with-a-router/)

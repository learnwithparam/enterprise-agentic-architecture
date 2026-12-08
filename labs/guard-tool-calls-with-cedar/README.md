# Guard tool calls with Cedar

## 1. Hook & Goal

**The problem:** the assembler agent searches approved content for a German Veltrona case. It must never read
US or Japanese content for that case. It must never call a tool that is not on its list. Every call it
makes must be on the audit trail with the reason, whether the call was allowed or refused.

**Before:** the agent has a search tool and a prompt that says "only use German content". A prompt is a
request, not a control.

**After:** an Agent SDK `PreToolUse` hook runs `guards.pre_tool` before every call. The guard checks the
allowlist and the case's country and product in code. Then it asks Amazon Verified Permissions. There,
`policies/cedar/agents.cedar` says the same thing in a language Compliance can read. Either check alone can
refuse.

**Your goal:** By the end of this lab you can do the following.

- Run a tool call through two checks: the code guard and Cedar.
- Prove that Verified Permissions refuses another country on its own.

## 2. Picture & Mental Model

```mermaid
flowchart TD
    A[Agent asks to call a tool] --> B[PreToolUse hook runs guards pre_tool]
    B --> C{Tool on the allowlist}
    C -->|no| D[Deny and record the refusal]
    C -->|yes| E{Country and product match the case}
    E -->|no| D
    E -->|yes| F[Verified Permissions checks the Cedar policies]
    F -->|deny| D
    F -->|allow| G[Tool runs and the call is recorded]
```

> **Shows:** the path one request takes in this lab, from the first check to the result.

![Agent calls and guards](../../docs/product-walkthrough-shots/case-guards-desktop.webp)

> **Shows:** Agent calls and guards. Every tool call shows Allowed and the Cedar policy that allowed it.

| Check | What the test proves |
|---|---|
| 1 | The case's own country and product pass both checks, and the reason names the policy file. |
| 2 | Verified Permissions refuses another country on its own, so a bug in the code guard is not enough. |
| 3 | A tool off the allowlist is refused before the policy store is even asked. |

## 3. Hands-On Steps

Before you start: Docker, [uv](https://docs.astral.sh/uv/) and `make up` (Floci and the policy store).

The first 4 steps are the `# Step` comments in `pre_tool`. Read each one in the code, then run the lab.

### Step 1: Refuse a tool that is not on the allowlist.

Open `src/hcpagents/guards.py` and find `def pre_tool`. The comment `# Step 1: Refuse a tool that is not on the allowlist.` is inside it.

**Expect:** you find the comment `# Step 1: Refuse a tool that is not on the allowlist.` in `pre_tool`.

**Fix if stuck:** search `src/hcpagents/guards.py` for `# Step 1`.

### Step 2: Find the country and product the call is about.

Open `src/hcpagents/guards.py` and find `def pre_tool`. The comment `# Step 2: Find the country and product the call is about.` is inside it.

**Expect:** you find the comment `# Step 2: Find the country and product the call is about.` in `pre_tool`.

**Fix if stuck:** search `src/hcpagents/guards.py` for `# Step 2`.

### Step 3: Refuse a call for another country or product.

Open `src/hcpagents/guards.py` and find `def pre_tool`. The comment `# Step 3: Refuse a call for another country or product.` is inside it.

**Expect:** you find the comment `# Step 3: Refuse a call for another country or product.` in `pre_tool`.

**Fix if stuck:** search `src/hcpagents/guards.py` for `# Step 3`.

### Step 4: Ask Cedar if this agent may call this tool.

Open `src/hcpagents/guards.py` and find `def pre_tool`. The comment `# Step 4: Ask Cedar if this agent may call this tool.` is inside it.

**Expect:** you find the comment `# Step 4: Ask Cedar if this agent may call this tool.` in `pre_tool`.

**Fix if stuck:** search `src/hcpagents/guards.py` for `# Step 4`.

### Step 5: Run the lab

```bash
make up    # Floci and the policy store
make lab N=guard-tool-calls-with-cedar
```

Expect: 3 passed

**Fix if stuck:** check what the lab needs. Docker, [uv](https://docs.astral.sh/uv/) and `make up` (Floci and the policy store).

### Step 6: Break it and watch the test fail

In `policies/cedar/agents.cedar`, replace the `when { ... }` block with `when { principal.kind == "agent" };`
and rerun the lab. The store is keyed on a hash of the Cedar files, so the edited policy is the one in force. The "another country" test fails. Put the block back.

**Expect:** The "another country" test fails.

**Fix if stuck:** put the code back as it was, then run `make lab N=guard-tool-calls-with-cedar` again. It must pass.

## 4. Code Pointer

- `src/hcpagents/guards.py` and `src/hcpagents/authz.py`.
- `policies/cedar/agents.cedar`.
- The `pre` hook inside `agents._options` in `src/hcpagents/agents.py`, which turns a refusal into
  `permissionDecision: deny` for the SDK.

The same policy store and the same `is_authorized` call are used. The entities come from the identity
provider's claims. Each decision lands on the ledger with the policy file that made it.

## 5. Self-Check

**Question:** Why check in Cedar when the code already checks the country?

**Answer:** So one bug in the code guard is not enough to leak another country's content.

**Question:** What happens to a tool that is not on the allowlist?

**Answer:** It is refused before the policy store is even asked.

### Try next

Pick a learner issue. Write the test that fails first, then fix it.

- [Every open learner issue](https://github.com/learnwithparam/enterprise-agentic-architecture/issues?q=is%3Aopen+label%3Aassignment)

### New words

- **Cedar**: A readable language for writing permission rules.
- **PreToolUse hook**: Code that runs before an agent calls a tool and may refuse the call.
- **allowlist**: The short list of tools an agent may use.
- **Verified Permissions**: The AWS service that checks Cedar rules.

**Next:** [Prove the audit trail with a hash chain](../prove-the-audit-trail-with-a-hash-chain/)

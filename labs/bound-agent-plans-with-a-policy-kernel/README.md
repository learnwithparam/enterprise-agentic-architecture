# Bound agent plans with a policy kernel

## 1. Hook & Goal

**The problem:** the inquiry agent plans its own steps toward answering a doctor. A planning agent is only
safe to run on a regulated message if some part of the system is not negotiable whatever it plans.

**Before:** the agent calls tools in whatever order the model picks. A plan that skips the adverse-event
screen produces a fluent reply and no safety report.

**After:** agents choose how to do a step. The kernel owns which steps exist, their order, which facts each
may set, and how many cycles a loop may take. Every step is checked before it runs and every route before
it is returned. A violation fails closed to a reviewer, with nothing drafted or sent.

**Your goal:** By the end of this lab you can do the following.

- Explain how a kernel keeps a plan in order.
- Prove that a late step cannot rewrite the adverse event fact.

## 2. Picture & Mental Model

```mermaid
flowchart TD
    A[Agent picks how to do the next step] --> B[Kernel checks the step]
    B -->|next in order and no route yet| C[Step runs and sets only its declared facts]
    B -->|out of order or unknown| F[Fail closed to a reviewer]
    C --> D[Kernel checks the route the facts imply]
    D -->|route matches| E[Route returned]
    D -->|route differs| F
```

> **Shows:** the path one request takes in this lab, from the first check to the result.

| Check | What the test proves |
|---|---|
| 1 | A step cannot run before the one ahead of it, and an unknown step is refused. |
| 2 | A step sets exactly the facts it declares, so a late step cannot rewrite the adverse-event fact. |
| 3 | A planning loop stops at its limit. |
| 4 | A violation becomes a review route, never a send. |

## 3. Hands-On Steps

Before you start: [uv](https://docs.astral.sh/uv/) only. No Floci or API key is needed.

The first 4 steps are the `# Step` comments in `advance`. Read each one in the code, then run the lab.

### Step 1: The step may set only its own facts.

Open `src/hcpagents/kernel.py` and find `def advance`. The comment `# Step 1: The step may set only its own facts.` is inside it.

**Expect:** you find the comment `# Step 1: The step may set only its own facts.` in `advance`.

**Fix if stuck:** search `src/hcpagents/kernel.py` for `# Step 1`.

### Step 2: Record the facts and the finished step.

Open `src/hcpagents/kernel.py` and find `def advance`. The comment `# Step 2: Record the facts and the finished step.` is inside it.

**Expect:** you find the comment `# Step 2: Record the facts and the finished step.` in `advance`.

**Fix if stuck:** search `src/hcpagents/kernel.py` for `# Step 2`.

### Step 3: Ask the graph if the facts imply a route.

Open `src/hcpagents/kernel.py` and find `def advance`. The comment `# Step 3: Ask the graph if the facts imply a route.` is inside it.

**Expect:** you find the comment `# Step 3: Ask the graph if the facts imply a route.` in `advance`.

**Fix if stuck:** search `src/hcpagents/kernel.py` for `# Step 3`.

### Step 4: The kernel checks that route again.

Open `src/hcpagents/kernel.py` and find `def advance`. The comment `# Step 4: The kernel checks that route again.` is inside it.

**Expect:** you find the comment `# Step 4: The kernel checks that route again.` in `advance`.

**Fix if stuck:** search `src/hcpagents/kernel.py` for `# Step 4`.

### Step 5: Run the lab

```bash
make lab N=bound-agent-plans-with-a-policy-kernel
```

Expect: 5 passed

**Fix if stuck:** check what the lab needs. [uv](https://docs.astral.sh/uv/) only. No Floci or API key is needed.

### Step 6: Break it and watch the test fail

In `src/hcpagents/kernel.py`, delete the `if node != ORDER[len(done)]:` check in `check_step`. The
out-of-order test fails: a plan could now run retrieval before the safety screen. Put it back.

**Expect:** The out-of-order test fails: a plan could now run retrieval before the safety screen.

**Fix if stuck:** put the code back as it was, then run `make lab N=bound-agent-plans-with-a-policy-kernel` again. It must pass.

## 4. Code Pointer

- `src/hcpagents/kernel.py`: `check_step`, `check_facts`, `check_attempt`, `check_route`, `escalation`.
- `src/hcpagents/graph.py`: the table the kernel derives its order and facts from.
- `docs/adr/0013-a-policy-kernel-bounds-every-plan.md` and `docs/adr/0014-langgraph-plans-inside-one-kernel-step.md`.

LangGraph runs each agent's reasoning graph inside one kernel step, and a test walks every transition
of the graph through the kernel (`tests/test_kernel.py`).

## 5. Self-Check

**Question:** A plan tries to run retrieval before the safety screen. What happens?

**Answer:** The kernel refuses the step because it is out of order.

**Question:** What does a rule break turn into?

**Answer:** A review route. It never becomes a send.

### Try next

Pick a learner issue. Write the test that fails first, then fix it.

- [Every open learner issue](https://github.com/learnwithparam/enterprise-agentic-architecture/issues?q=is%3Aopen+label%3Aassignment)

### New words

- **policy kernel**: The fixed code that decides which steps may run and in what order.
- **fail closed**: When a check fails, stop and hand the case to a person.
- **route**: The place a case is sent next, such as send or reviewer.
- **fact**: A value a step sets, such as whether a message holds an adverse event.

**Next:** [Arbitrate agents with a supervisor](../arbitrate-agents-with-a-supervisor/)

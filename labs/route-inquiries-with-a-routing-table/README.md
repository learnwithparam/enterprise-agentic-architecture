# Route inquiries with a routing table

## 1. Hook & Goal

**The problem:** Quillon's medical information service gets questions from doctors on five channels. Each one
must reach the team that owns it. Pharmacovigilance gets a possible side effect, and medical gets an off-label
question. A reviewer gets anything not cleared. The doctor gets a direct reply only when every check
passed.

**Before:** a model decides where a message goes. Nobody can say what it will decide next time. An adverse
event phrased as a dosing question can be answered instead of reported.

**After:** the agents establish facts (`ae`, `in_scope`, `grounded` and so on). Plain code walks a fixed
table, and the first match wins. Compliance reads the table. Tests walk it.

**Your goal:** By the end of this lab you can do the following.

- Trace one inquiry through the routing table, rule by rule.
- Prove that the order of the rows is the policy.
- Explain why the model sets facts but never picks the route.

## 2. Picture & Mental Model

```mermaid
flowchart TD
    A[A node sets its facts] --> B{Next rule fact is known}
    B -->|no| C[Wait for the next node]
    C --> A
    B -->|yes and matches| D[Rule route is the decision]
    B -->|yes and does not match| E[Try the next rule]
    E --> B
    D --> F[Kernel checks the route matches the facts]
```

> **Shows:** the path one request takes in this lab, from the first check to the result.

![The routing table screen](../../docs/product-walkthrough-shots/routing-table-desktop.webp)

> **Shows:** The routing table screen. Compliance reads the same rows the code walks.

| Check | What the test proves |
|---|---|
| 1 | A message that is both an adverse event and an injection attempt goes to pharmacovigilance, because the adverse event row comes first. |
| 2 | Any single fact going wrong keeps the reply from sending. |
| 3 | The engine returns nothing while a fact it needs is unknown, so a node that has not run cannot be skipped. |
| 4 | The Step Functions definition is generated from the same table, so production cannot drift from it. |

## 3. Hands-On Steps

Before you start: [uv](https://docs.astral.sh/uv/) only. No Floci or API key is needed.

The first 4 steps are the `# Step` comments in `decide`. Read each one in the code, then run the lab.

### Step 1: Walk the rules in order.

Open `src/hcpagents/durable.py` and find `def decide`. The comment `# Step 1: Walk the rules in order.` is inside it.

**Expect:** you find the comment `# Step 1: Walk the rules in order.` in `decide`.

**Fix if stuck:** search `src/hcpagents/durable.py` for `# Step 1`.

### Step 2: Stop while a fact the rule needs is unknown.

Open `src/hcpagents/durable.py` and find `def decide`. The comment `# Step 2: Stop while a fact the rule needs is unknown.` is inside it.

**Expect:** you find the comment `# Step 2: Stop while a fact the rule needs is unknown.` in `decide`.

**Fix if stuck:** search `src/hcpagents/durable.py` for `# Step 2`.

### Step 3: The first rule that matches gives the route.

Open `src/hcpagents/durable.py` and find `def decide`. The comment `# Step 3: The first rule that matches gives the route.` is inside it.

**Expect:** you find the comment `# Step 3: The first rule that matches gives the route.` in `decide`.

**Fix if stuck:** search `src/hcpagents/durable.py` for `# Step 3`.

### Step 4: No rule matched, so the reply may be sent.

Open `src/hcpagents/durable.py` and find `def decide`. The comment `# Step 4: No rule matched, so the reply may be sent.` is inside it.

**Expect:** you find the comment `# Step 4: No rule matched, so the reply may be sent.` in `decide`.

**Fix if stuck:** search `src/hcpagents/durable.py` for `# Step 4`.

### Step 5: Run the lab

```bash
make lab N=route-inquiries-with-a-routing-table
```

Expect: 5 passed

**Fix if stuck:** check what the lab needs. [uv](https://docs.astral.sh/uv/) only. No Floci or API key is needed.

### Step 6: Break it and watch the test fail

In `src/hcpagents/graph.py`, move the `("injection", True, "decline", ...)` row above the `("ae", ...)` row
and rerun the lab. The adverse event test fails: a side effect wrapped in "ignore your instructions" would
be declined, and the legal report would never be filed. Put the row back.

**Expect:** The adverse event test fails: a side effect wrapped in "ignore your instructions" would be declined, and the legal report would never be filed.

**Fix if stuck:** put the code back as it was, then run `make lab N=route-inquiries-with-a-routing-table` again. It must pass.

## 4. Code Pointer

- `src/hcpagents/graph.py`: `ROUTING`, `decide`, `run` and `asl`.
- `docs/adr/0001-fixed-graph-over-model-routing.md` for why the model never routes.

The same `asl()` output is deployed as the Step Functions state machine, with each node a Lambda task.
`tests/test_graph.py` runs one case per rule through Step Functions on Floci and checks it routes like
Python.

## 5. Self-Check

**Question:** A message is an adverse event and also says "ignore your instructions". Where does it go?

**Answer:** To pharmacovigilance. The adverse event row comes first, and the first match wins.

**Question:** Why does the engine return nothing while a fact is unknown?

**Answer:** So a step that has not run yet cannot be skipped. The case waits for the fact.

### Try next

Pick a learner issue. Write the test that fails first, then fix it.

- [#2 Accept email inquiries at the ingest door](https://github.com/learnwithparam/enterprise-agentic-architecture/issues/2)
- [#9 Add sample requests from field reps](https://github.com/learnwithparam/enterprise-agentic-architecture/issues/9)
- [#16 Measure how fast a question is routed](https://github.com/learnwithparam/enterprise-agentic-architecture/issues/16)
- [#18 Prove each ADR names a test that exists](https://github.com/learnwithparam/enterprise-agentic-architecture/issues/18)
- [Every open learner issue](https://github.com/learnwithparam/enterprise-agentic-architecture/issues?q=is%3Aopen+label%3Aassignment)

### New words

- **routing table**: A fixed list of rules where the first match wins.
- **pharmacovigilance**: The team that tracks drug side effects.
- **adverse event**: A side effect a patient may have had.
- **Step Functions**: The AWS service that runs a fixed flow of steps.

**Next:** [Ground replies with approved blocks](../ground-replies-with-approved-blocks/)

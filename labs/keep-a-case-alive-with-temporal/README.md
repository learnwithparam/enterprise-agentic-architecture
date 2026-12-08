# Keep a case alive with Temporal

## 1. Hook & Goal

**The problem:** a draft waits for a German reviewer, and the reviewer is on leave. Medical information must
find out within the deadline, and the case must still be there when the reviewer comes back.

**Before:** the wait lives in a process. A deploy or a crash forgets who was waiting, and nobody is told
the draft is overdue.

**After:** the wait is a Temporal workflow with a deadline. When the deadline passes it escalates once,
writes `review_overdue` to the ledger, and keeps waiting. A late decision still lands (ADR 0016 and 0017).

**Your goal:** By the end of this lab you can do the following.

- Run a durable case that waits for a human.
- Prove that an overdue review is escalated once and a late decision still lands.

## 2. Picture & Mental Model

```mermaid
sequenceDiagram
    participant W as Inquiry workflow
    participant R as Review workflow
    participant L as Ledger
    participant H as Reviewer
    W->>R: hand the draft over with a deadline
    R->>R: wait for a decision or the deadline
    R->>L: review_overdue (once)
    R->>R: keep waiting, the case stays open
    H->>R: reject, late
    R->>L: rejected
```

> **Shows:** the path one request takes in this lab, from the first check to the result.

![The review bench](../../docs/product-walkthrough-shots/review-bench-desktop.webp)

> **Shows:** The review bench. Drafts wait here for a medical reviewer in the same country.

| Check | What the test proves |
|---|---|
| 1 | A review nobody decides is escalated exactly once, one second after a one second deadline. |
| 2 | Escalation does not close the case: a decision a second later still lands, and the case records when it was escalated. |

## 3. Hands-On Steps

Before you start: Docker, [uv](https://docs.astral.sh/uv/) and `make up` (Postgres, Floci and Temporal). No API key: model
calls replay from `recordings/`.

The first 3 steps are the `# Step` comments in `run`. Read each one in the code, then run the lab.

### Step 1: Take the deadline from the caller, or use the default.

Open `src/hcpagents/cases.py` and find `def run`. The comment `# Step 1: Take the deadline from the caller, or use the default.` is inside it.

**Expect:** you find the comment `# Step 1: Take the deadline from the caller, or use the default.` in `run`.

**Fix if stuck:** search `src/hcpagents/cases.py` for `# Step 1`.

### Step 2: Wait for a person to close the case until the deadline.

Open `src/hcpagents/cases.py` and find `def run`. The comment `# Step 2: Wait for a person to close the case until the deadline.` is inside it.

**Expect:** you find the comment `# Step 2: Wait for a person to close the case until the deadline.` in `run`.

**Fix if stuck:** search `src/hcpagents/cases.py` for `# Step 2`.

### Step 3: At the deadline, escalate the case and keep waiting.

Open `src/hcpagents/cases.py` and find `def run`. The comment `# Step 3: At the deadline, escalate the case and keep waiting.` is inside it.

**Expect:** you find the comment `# Step 3: At the deadline, escalate the case and keep waiting.` in `run`.

**Fix if stuck:** search `src/hcpagents/cases.py` for `# Step 3`.

### Step 4: Run the lab

```bash
make up
make lab N=keep-a-case-alive-with-temporal
```

Expect: `2 passed`

**Fix if stuck:** check what the lab needs. Docker, [uv](https://docs.astral.sh/uv/) and `make up` (Postgres, Floci and Temporal). No API key: model
calls replay from `recordings/`.

### Step 5: Break it and watch the test fail

In `src/hcpagents/workflows.py`, delete the `await workflow.execute_activity("escalate_case", ...)` call.
The first test fails: no `review_overdue` ever reaches the ledger, so nobody learns the draft is stuck. Put it back.

**Expect:** The first test fails: no `review_overdue` ever reaches the ledger, so nobody learns the draft is stuck.

**Fix if stuck:** put the code back as it was, then run `make lab N=keep-a-case-alive-with-temporal` again. It must pass.

## 4. Code Pointer

- `src/hcpagents/workflows.py`: `ReviewWorkflow.run` and `InquiryWorkflow`.
- `src/hcpagents/activities.py`: `escalate_case`.
- `docs/adr/0016-temporal-owns-the-life-of-a-case.md` and `docs/adr/0017-a-reviewer-wait-is-a-workflow-with-a-deadline-and-a-signature.md`.

A worker per tenant queue, and a deadline in days, not seconds. Temporal keeps the wait across deploys.

## 5. Self-Check

**Question:** Nobody decides a review in time. How many times is it escalated?

**Answer:** Exactly once.

**Question:** Does escalation close the case?

**Answer:** No. A decision that comes later still lands, and the case records when it was escalated.

### Try next

Pick a learner issue. Write the test that fails first, then fix it.

- [#21 Test the answer-in-minutes goal](https://github.com/learnwithparam/enterprise-agentic-architecture/issues/21)
- [#28 Feed failed events into the dead letter queue](https://github.com/learnwithparam/enterprise-agentic-architecture/issues/28)
- [Every open learner issue](https://github.com/learnwithparam/enterprise-agentic-architecture/issues?q=is%3Aopen+label%3Aassignment)

### New words

- **Temporal**: A tool that keeps a long task alive across crashes and deploys.
- **workflow**: A task that Temporal runs and remembers.
- **escalate**: Tell someone that a task is overdue.
- **signal**: A message sent to a running workflow.

**Next:** [Isolate tenants with row level security](../isolate-tenants-with-row-level-security/)

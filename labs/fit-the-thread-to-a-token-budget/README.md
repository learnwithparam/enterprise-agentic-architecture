# Fit the thread to a token budget

## 1. Hook & Goal

**The problem:** a doctor writes back in the same thread for weeks. Quillon's agents read the question and the
messages before it. A model reads only so much, and every token costs money. The thread must fit a budget,
and it must never lose the question or the latest message.

**Before:** the whole thread goes to the model. A long thread is slow, costs more and can push the question
out of the window.

**After:** the case counts tokens for every model call. It keeps the question and the newest message, then
adds older messages from the newest back while they fit. The oldest go first. Nothing is summarised by a
model, so nothing is invented. The ledger says how many messages were left out, and the full thread stays in the case.

The plain safety rules still read the whole thread, so a side effect in an old message is found.

**Your goal:** By the end of this lab you can do the following.

- Explain which turns go first when a thread is too long.
- Prove that the question is never cut.

## 2. Picture & Mental Model

```mermaid
flowchart TD
    A[Question and thread] --> B{Question and newest message fit}
    B -->|no| H[A person takes the case]
    B -->|yes| C[Add the next older message]
    C --> D{Still under the budget}
    D -->|yes| C
    D -->|no| E[Stop. Older messages are left out]
    E --> F[The model reads the kept messages and the question]
```

> **Shows:** the path one request takes in this lab, from the first check to the result.

| Check | What the test proves |
|---|---|
| 1 | Old turns are dropped first, and the newest turn stays. |
| 2 | A thread that fits is kept whole, and an inquiry with no thread is sent word for word. |
| 3 | A question that cannot fit goes to a person. It is not cut. |

## 3. Hands-On Steps

Before you start: [uv](https://docs.astral.sh/uv/) only. No Floci or API key is needed.

The first 2 steps are the `# Step` comments in `fit_thread`. Read each one in the code, then run the lab.

### Step 1: The question and the newest message must stay.

Open `src/hcpagents/agent_context.py` and find `def fit_thread`. The comment `# Step 1: The question and the newest message must stay.` is inside it.

**Expect:** you find the comment `# Step 1: The question and the newest message must stay.` in `fit_thread`.

**Fix if stuck:** search `src/hcpagents/agent_context.py` for `# Step 1`.

### Step 2: Walk back from the newest message and stop at the first one that does not fit.

Open `src/hcpagents/agent_context.py` and find `def fit_thread`. The comment `# Step 2: Walk back from the newest message and stop at the first one that does not fit.` is inside it.

**Expect:** you find the comment `# Step 2: Walk back from the newest message and stop at the first one that does not fit.` in `fit_thread`.

**Fix if stuck:** search `src/hcpagents/agent_context.py` for `# Step 2`.

### Step 3: Run the lab

```bash
make lab N=fit-the-thread-to-a-token-budget
```

Expect: 5 passed

**Fix if stuck:** check what the lab needs. [uv](https://docs.astral.sh/uv/) only. No Floci or API key is needed.

### Step 4: Break it and watch the test fail

In `src/hcpagents/agent_context.py`, change `for turn in reversed(thread[:-1]):` to
`for turn in thread[:-1]:`. The first test fails: the oldest turns would be kept and the newest dropped.
Put it back.

**Expect:** The first test fails: the oldest turns would be kept and the newest dropped.

**Fix if stuck:** put the code back as it was, then run `make lab N=fit-the-thread-to-a-token-budget` again. It must pass.

## 4. Code Pointer

- `src/hcpagents/agent_context.py`: `count_tokens`, `fit_thread` and `model_text`.
- `src/hcpagents/case_core.py`: `thread_text` and the `input_tokens_est` on every model call.

`tests/test_live_g_context.py` runs a real case. It checks the model prompt stays under the budget and that
the ledger entry `context_trimmed` names how many messages were dropped.

## 5. Self-Check

**Question:** A thread is too long. Which turns are dropped?

**Answer:** The oldest turns. The newest turn stays.

**Question:** The question alone does not fit. What happens?

**Answer:** It goes to a person. It is not cut.

### Try next

Pick a learner issue. Write the test that fails first, then fix it.

- [Every open learner issue](https://github.com/learnwithparam/enterprise-agentic-architecture/issues?q=is%3Aopen+label%3Aassignment)

### New words

- **token**: A small piece of text that a model counts and charges for.
- **token budget**: The most tokens one model call may use.
- **thread**: The chain of messages in one case.
- **context window**: The amount of text a model can read at once.

**Next:** [Cap model calls per case and day](../cap-model-calls-per-case-and-day/)

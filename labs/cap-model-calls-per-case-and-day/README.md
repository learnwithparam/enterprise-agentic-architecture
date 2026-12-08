# Cap model calls per case and per day

## 1. Hook & Goal

**The problem:** two agents that keep handing work to each other, or one case that keeps retrying, can spend a
tenant's money while nobody watches. The cost per case is already capped. This lab caps the count of calls
too, and the count of calls a tenant makes in a day.

**Before:** the only brake is money, and it is checked in one process. A restart forgets it.

**After:** a case may run at most six agent runs and twelve model calls, retries included. A tenant may make
at most 5000 calls a day. The case counts come from the saved case. The day count is a document in the
tenant's own store, so a new worker sees the same numbers.

Past a cap, no call is made. The ledger gets an
entry named `cap_refused` with the reason, and the case goes to a person with the rule `cap_exceeded`.

**Your goal:** By the end of this lab you can do the following.

- Explain the three caps on model calls.
- Prove that each cap refuses on its own and names itself.

## 2. Picture & Mental Model

```mermaid
flowchart TD
    A[An agent is about to call a model] --> B{Hop cap or call cap reached}
    B -->|yes| R[Ledger entry cap_refused. A person takes the case]
    B -->|no| C{Tenant day cap reached}
    C -->|yes| R
    C -->|no| D[Make the call and add its attempts to today]
```

> **Shows:** the path one request takes in this lab, from the first check to the result.

| Check | What the test proves |
|---|---|
| 1 | A case under every cap may call. |
| 2 | The hop cap, the call cap and the day cap each refuse on their own and name themselves. |
| 3 | A retry on Sonnet counts as a call. |

## 3. Hands-On Steps

Before you start: [uv](https://docs.astral.sh/uv/) only. No Floci or API key is needed.

The first 2 steps are the `# Step` comments in `check`. Read each one in the code, then run the lab.

### Step 1: The hops and the calls of this one case.

Open `src/hcpagents/agent_caps.py` and find `def check`. The comment `# Step 1: The hops and the calls of this one case.` is inside it.

**Expect:** you find the comment `# Step 1: The hops and the calls of this one case.` in `check`.

**Fix if stuck:** search `src/hcpagents/agent_caps.py` for `# Step 1`.

### Step 2: The tenant's calls today, read from the store so a restart cannot hide them.

Open `src/hcpagents/agent_caps.py` and find `def check`. The comment `# Step 2: The tenant's calls today, read from the store so a restart cannot hide them.` is inside it.

**Expect:** you find the comment `# Step 2: The tenant's calls today, read from the store so a restart cannot hide them.` in `check`.

**Fix if stuck:** search `src/hcpagents/agent_caps.py` for `# Step 2`.

### Step 3: Run the lab

```bash
make lab N=cap-model-calls-per-case-and-day
```

Expect: 5 passed

**Fix if stuck:** check what the lab needs. [uv](https://docs.astral.sh/uv/) only. No Floci or API key is needed.

### Step 4: Break it and watch the test fail

In `src/hcpagents/agent_caps.py`, change `if calls_today() >= day_cap:` to `if False:`. The day cap test
fails: a tenant could spend with no daily limit. Put it back.

**Expect:** The day cap test fails: a tenant could spend with no daily limit.

**Fix if stuck:** put the code back as it was, then run `make lab N=cap-model-calls-per-case-and-day` again. It must pass.

## 4. Code Pointer

- `src/hcpagents/agent_caps.py`: the three caps: `check`, `reserve` and `settle`.
- `src/hcpagents/case_core.py`: `refuse_over_cap`, which runs before every model call.

`tests/test_live_g_caps.py` runs a real case. It shows the model is never called after a refusal and that the
kernel turns the refusal into a review with the rule `cap_exceeded`.

## 5. Self-Check

**Question:** Does a retry on Sonnet count against the cap?

**Answer:** Yes. It counts as a call.

**Question:** What happens with no day cap?

**Answer:** A tenant could spend with no daily limit.

### Try next

Pick a learner issue. Write the test that fails first, then fix it.

- [Every open learner issue](https://github.com/learnwithparam/enterprise-agentic-architecture/issues?q=is%3Aopen+label%3Aassignment)

### New words

- **cap**: A hard limit on how many times something may happen.
- **hop**: One agent run inside a case.
- **ledger**: The saved record of what the system did.
- **tenant**: One client company whose data is kept apart from the others.

**Next:** [Redraft a failed check once](../redraft-a-failed-check-once/)

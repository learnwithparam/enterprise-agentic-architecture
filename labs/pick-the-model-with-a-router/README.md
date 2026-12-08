# Pick the model with a router

## 1. Hook & Goal

**The problem:** Quillon's medical information service makes thousands of cheap calls, such as screening a message. It also makes a few hard ones (plan a multi-question reply, settle a conflict). Paying for the strong model
on every call wastes money, and using the cheap one for everything misses the hard cases.

**Before:** one model name in a config file. A schema failure retries the same model until the budget is
gone.

**After:** a pure function decides from the task class, the risk, the budget left on the case and what
earlier tries returned. Haiku 5.5 is the default, and Sonnet 5.5 takes planning and any failed Haiku try. After Sonnet fails or the budget runs out a person takes the case. It can only return one of two ids.

**Your goal:** By the end of this lab you can do the following.

- Trace how a call moves from Haiku to Sonnet to a person.
- Prove that no input ever picks a model outside the allowlist.

## 2. Picture & Mental Model

```mermaid
flowchart TD
    A[Task class risk budget and earlier tries] --> B{Sonnet already failed}
    B -->|yes| H[A person takes the case]
    B -->|no| C{Planning task or failed Haiku try}
    C -->|no| D[Haiku 5.5]
    C -->|yes| E{Budget covers one Sonnet call}
    E -->|no| H
    E -->|yes| F[Sonnet 5.5]
```

> **Shows:** the path one request takes in this lab, from the first check to the result.

![The agents screen](../../docs/product-walkthrough-shots/agents-desktop.webp)

> **Shows:** The agents screen. Each agent shows its model, its calls and its cost.

| Check | What the test proves |
|---|---|
| 1 | Each task class lands on the model the table says, and an unknown class is an error. |
| 2 | A schema failure escalates exactly once, and a second failure goes to a person. |
| 3 | A case without budget for a Sonnet call goes to a person instead of spending. |
| 4 | No input produces a model outside the allowlist. |

## 3. Hands-On Steps

Before you start: [uv](https://docs.astral.sh/uv/) only. No Floci or API key is needed.

The first 6 steps are the `# Step` comments in `route`. Read each one in the code, then run the lab.

### Step 1: Refuse a task or a risk that is not known.

Open `src/hcpagents/router.py` and find `def route`. The comment `# Step 1: Refuse a task or a risk that is not known.` is inside it.

**Expect:** you find the comment `# Step 1: Refuse a task or a risk that is not known.` in `route`.

**Fix if stuck:** search `src/hcpagents/router.py` for `# Step 1`.

### Step 2: A person takes the call once Sonnet has failed it.

Open `src/hcpagents/router.py` and find `def route`. The comment `# Step 2: A person takes the call once Sonnet has failed it.` is inside it.

**Expect:** you find the comment `# Step 2: A person takes the call once Sonnet has failed it.` in `route`.

**Fix if stuck:** search `src/hcpagents/router.py` for `# Step 2`.

### Step 3: Work out if an earlier try calls for Sonnet.

Open `src/hcpagents/router.py` and find `def route`. The comment `# Step 3: Work out if an earlier try calls for Sonnet.` is inside it.

**Expect:** you find the comment `# Step 3: Work out if an earlier try calls for Sonnet.` in `route`.

**Fix if stuck:** search `src/hcpagents/router.py` for `# Step 3`.

### Step 4: Narrow work stays on Haiku.

Open `src/hcpagents/router.py` and find `def route`. The comment `# Step 4: Narrow work stays on Haiku.` is inside it.

**Expect:** you find the comment `# Step 4: Narrow work stays on Haiku.` in `route`.

**Fix if stuck:** search `src/hcpagents/router.py` for `# Step 4`.

### Step 5: A person takes the call when the budget is too low for Sonnet.

Open `src/hcpagents/router.py` and find `def route`. The comment `# Step 5: A person takes the call when the budget is too low for Sonnet.` is inside it.

**Expect:** you find the comment `# Step 5: A person takes the call when the budget is too low for Sonnet.` in `route`.

**Fix if stuck:** search `src/hcpagents/router.py` for `# Step 5`.

### Step 6: Pick Sonnet and say why.

Open `src/hcpagents/router.py` and find `def route`. The comment `# Step 6: Pick Sonnet and say why.` is inside it.

**Expect:** you find the comment `# Step 6: Pick Sonnet and say why.` in `route`.

**Fix if stuck:** search `src/hcpagents/router.py` for `# Step 6`.

### Step 7: Run the lab

```bash
make lab N=pick-the-model-with-a-router
```

Expect: 7 passed

**Fix if stuck:** check what the lab needs. [uv](https://docs.astral.sh/uv/) only. No Floci or API key is needed.

### Step 8: Break it and watch the test fail

In `src/hcpagents/router.py`, change `if SONNET in tried:` to `if False:`. The two-failure test fails: a
case would loop on Sonnet forever instead of reaching a person. Put it back.

**Expect:** The two-failure test fails: a case would loop on Sonnet forever instead of reaching a person.

**Fix if stuck:** put the code back as it was, then run `make lab N=pick-the-model-with-a-router` again. It must pass.

## 4. Code Pointer

- `src/hcpagents/router.py`: `route`, the task classes and the budget floor.
- `docs/adr/0008-model-router.md` for why the router is a function and the gate runs it whole.

Every routing decision is traced with its reason. The AI gateway meters each call by tenant, agent
and release, so the cost of the router itself shows on the Releases page.

## 5. Self-Check

**Question:** A call fails its schema on Haiku, then again on Sonnet. What happens next?

**Answer:** The case goes to a person. It never loops on Sonnet.

**Question:** A case has no budget left for a Sonnet call. What happens?

**Answer:** It goes to a person instead of spending.

### Try next

Pick a learner issue. Write the test that fails first, then fix it.

- [#27 Match the agent roster to the code](https://github.com/learnwithparam/enterprise-agentic-architecture/issues/27)
- [Every open learner issue](https://github.com/learnwithparam/enterprise-agentic-architecture/issues?q=is%3Aopen+label%3Aassignment)

### New words

- **router**: A function that picks which model handles a call.
- **task class**: The kind of job a call does, such as screening or planning.
- **escalate**: Move up to the stronger model.
- **allowlist**: The short list of models the system may call.

**Next:** [Bound agent plans with a policy kernel](../bound-agent-plans-with-a-policy-kernel/)

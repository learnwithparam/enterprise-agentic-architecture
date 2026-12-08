# Redraft a failed check once

## 1. Hook & Goal

**The problem:** an agent picks approved blocks for a doctor's question. Sometimes the pick fails the grounding
check, for example because a block was withdrawn a minute ago. The system should try to fix it, and it should
not try forever.

**Before:** a failed check sends the case to a reviewer at once. A cheap fix that the model could have made
costs a person's time. The opposite risk is a loop that keeps asking the model until it says yes.

**After:** a failed check gets exactly one redraft. The model picks blocks again and is told what failed. The
same check reads the new pick. If it fails again, or the model returns no usable block, the case is not
grounded and the routing table sends it to a reviewer. The model only picks ids and never writes the reply.

A refused pick is also told why. The plan may drop an id that no search returned for this product and country. Then the next try names the refused id and says to choose only ids a search returns.

**Your goal:** By the end of this lab you can do the following.

- Explain why a failed check gets one redraft and no more.
- Prove that a second failure goes to a person.

## 2. Picture & Mental Model

```mermaid
flowchart TD
    A[Blocks are picked] --> B{Grounding check passes}
    B -->|yes| S[Reply is grounded]
    B -->|no| C[One redraft with the problems named]
    C --> D{Usable blocks and the check passes}
    D -->|yes| S
    D -->|no| H[Not grounded. A reviewer takes the case]
```

> **Shows:** the path one request takes in this lab, from the first check to the result.

![A draft that waits for a reviewer](../../docs/product-walkthrough-shots/case-review-desktop.webp)

> **Shows:** A draft that waits for a reviewer. This is where a reply lands after a failed redraft.

| Check | What the test proves |
|---|---|
| 1 | A grounded reply is never redrafted. |
| 2 | A failed reply is redrafted once, and a second failure is not retried. |
| 3 | A redraft that returns no usable block leaves the case ungrounded. |
| 4 | A refused id is named in the next prompt, and a clean pick adds nothing. |

## 3. Hands-On Steps

Before you start: [uv](https://docs.astral.sh/uv/) only. No Floci or API key is needed.

The first 3 steps are the `# Step` comments in `verify_with_one_redraft`. Read each one in the code, then run the lab.

### Step 1: Check the first reply.

Open `src/hcpagents/agent_redraft.py` and find `def verify_with_one_redraft`. The comment `# Step 1: Check the first reply.` is inside it.

**Expect:** you find the comment `# Step 1: Check the first reply.` in `verify_with_one_redraft`.

**Fix if stuck:** search `src/hcpagents/agent_redraft.py` for `# Step 1`.

### Step 2: Redraft once, told what failed.

Open `src/hcpagents/agent_redraft.py` and find `def verify_with_one_redraft`. The comment `# Step 2: Redraft once, told what failed.` is inside it.

**Expect:** you find the comment `# Step 2: Redraft once, told what failed.` in `verify_with_one_redraft`.

**Fix if stuck:** search `src/hcpagents/agent_redraft.py` for `# Step 2`.

### Step 3: Check the redraft. Its verdict stands, grounded or not.

Open `src/hcpagents/agent_redraft.py` and find `def verify_with_one_redraft`. The comment `# Step 3: Check the redraft. Its verdict stands, grounded or not.` is inside it.

**Expect:** you find the comment `# Step 3: Check the redraft. Its verdict stands, grounded or not.` in `verify_with_one_redraft`.

**Fix if stuck:** search `src/hcpagents/agent_redraft.py` for `# Step 3`.

### Step 4: Run the lab

```bash
make lab N=redraft-a-failed-check-once
```

Expect: 5 passed

**Fix if stuck:** check what the lab needs. [uv](https://docs.astral.sh/uv/) only. No Floci or API key is needed.

### Step 5: Break it and watch the test fail

In `src/hcpagents/agent_redraft.py`, change `if not new_ids:` to `if False:` and rerun the lab. The test for
no usable block fails: an empty redraft would be checked as a reply with no answer in it. Put it back.

**Expect:** The test for no usable block fails: an empty redraft would be checked as a reply with no answer in it.

**Fix if stuck:** put the code back as it was, then run `make lab N=redraft-a-failed-check-once` again. It must pass.

## 4. Code Pointer

- `src/hcpagents/agent_redraft.py`: `verify_with_one_redraft` and `usable_ids`.
- `src/hcpagents/plan.py`: `_prompt`, which adds the refused ids to a retry.

`tests/test_live_g_redraft.py` runs a real case through the assembler agent. It checks that the redraft is
written to the ledger with its problems and that a failed redraft routes to a reviewer.

## 5. Self-Check

**Question:** A reply passes its grounding check. Is it redrafted?

**Answer:** No. Only a failed reply gets a redraft.

**Question:** The redraft fails too. What happens?

**Answer:** It is not retried again. A person takes it.

### Try next

Pick a learner issue. Write the test that fails first, then fix it.

- [Every open learner issue](https://github.com/learnwithparam/enterprise-agentic-architecture/issues?q=is%3Aopen+label%3Aassignment)

### New words

- **redraft**: Try the pick again once, told what failed.
- **grounded**: Backed by approved text.
- **usable id**: A block id that a search returned for this product and country.
- **reviewer**: The person who checks a draft before it goes out.

**Next:** [Tokenise phi with a vault](../tokenise-phi-with-a-vault/)

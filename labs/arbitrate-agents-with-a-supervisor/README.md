# Arbitrate agents with a supervisor

## 1. Hook & Goal

**The problem:** marketing plans an email, a rep plans a visit and the inquiry agent has a reply ready. All three are for the same doctor in the same week. Someone has to decide which goes, and Compliance has to read why.

**Before:** each team sends on its own schedule, or one agent asks another in free text and nobody can
replay the conversation.

**After:** proposals are rows. Two may fall within three days of each other. Then the supervisor applies one
rule: a touch that answers the doctor's own need beats a promotional one, then the earlier date wins. The
loser is held, not deleted, and keeps the id of the proposal it yielded to. No model is asked.

**Your goal:** By the end of this lab you can do the following.

- Explain how plain rules settle two touches to one doctor.
- Prove that the result does not depend on arrival order.

## 2. Picture & Mental Model

```mermaid
flowchart LR
    A[Proposals for one doctor] --> B[Pairs within three days]
    B --> C[Rank non promotional first then earlier date]
    C --> D[Lower ranked touch is held]
    D --> E[Held touch keeps the id it yielded to]
    B --> F[Far apart touches pass untouched]
```

> **Shows:** the path one request takes in this lab, from the first check to the result.

![HCP 360](../../docs/product-walkthrough-shots/hcp-360-desktop.webp)

> **Shows:** HCP 360. A planned campaign email is held because the doctor hit the contact cap.

| Check | What the test proves |
|---|---|
| 1 | A reply to the doctor beats a campaign, whichever was planned first. |
| 2 | Between equals the earlier date wins, and far-apart touches do not conflict at all. |
| 3 | The result does not depend on the order proposals arrive in. |

## 3. Hands-On Steps

Before you start: [uv](https://docs.astral.sh/uv/) only. No Floci or API key is needed.

The first 3 steps are the `# Step` comments in `arbitrate`. Read each one in the code, then run the lab.

### Step 1: Go through the plans from the best to the worst.

Open `src/hcpagents/supervisor.py` and find `def arbitrate`. The comment `# Step 1: Go through the plans from the best to the worst.` is inside it.

**Expect:** you find the comment `# Step 1: Go through the plans from the best to the worst.` in `arbitrate`.

**Fix if stuck:** search `src/hcpagents/supervisor.py` for `# Step 1`.

### Step 2: Find a better plan that clashes and has not lost itself.

Open `src/hcpagents/supervisor.py` and find `def arbitrate`. The comment `# Step 2: Find a better plan that clashes and has not lost itself.` is inside it.

**Expect:** you find the comment `# Step 2: Find a better plan that clashes and has not lost itself.` in `arbitrate`.

**Fix if stuck:** search `src/hcpagents/supervisor.py` for `# Step 2`.

### Step 3: If there is one, this plan gives way to it.

Open `src/hcpagents/supervisor.py` and find `def arbitrate`. The comment `# Step 3: If there is one, this plan gives way to it.` is inside it.

**Expect:** you find the comment `# Step 3: If there is one, this plan gives way to it.` in `arbitrate`.

**Fix if stuck:** search `src/hcpagents/supervisor.py` for `# Step 3`.

### Step 4: Run the lab

```bash
make lab N=arbitrate-agents-with-a-supervisor
```

Expect: 4 passed

**Fix if stuck:** check what the lab needs. [uv](https://docs.astral.sh/uv/) only. No Floci or API key is needed.

### Step 5: Break it and watch the test fail

In `src/hcpagents/supervisor.py`, change `bool(p.get("promotional"))` to `False` in `_rank`. The first
test fails: a campaign planned earlier would now silence a doctor's own question. Put it back.

**Expect:** The first test fails: a campaign planned earlier would now silence a doctor's own question.

**Fix if stuck:** put the code back as it was, then run `make lab N=arbitrate-agents-with-a-supervisor` again. It must pass.

## 4. Code Pointer

- `src/hcpagents/supervisor.py`: `arbitrate`.
- `docs/adr/0023-the-coordinator-holds-and-the-supervisor-settles.md` and `docs/adr/0032-agents-talk-through-state-and-events-not-to-each-other.md`.

The outreach coordinator feeds the supervisor from the HCP 360 record. An open medical case blocks
promotion outright, and every held touch carries its rule and source interactions on the ledger.

## 5. Self-Check

**Question:** A reply to the doctor and a campaign email clash. Which one wins?

**Answer:** The reply. It beats a campaign, whichever was planned first.

**Question:** Why is this a rule and not a model choice?

**Answer:** Compliance can read a rule and a test can walk it. A model may decide differently next time.

### Try next

Pick a learner issue. Write the test that fails first, then fix it.

- [#23 Prove duplicate touches are held across teams](https://github.com/learnwithparam/enterprise-agentic-architecture/issues/23)
- [Every open learner issue](https://github.com/learnwithparam/enterprise-agentic-architecture/issues?q=is%3Aopen+label%3Aassignment)

### New words

- **supervisor**: The code that picks which of two clashing proposals goes first.
- **proposal**: A planned touch to a doctor, saved as a row.
- **promotional**: A touch that sells, not one that answers a doctor's own question.
- **held**: Put on hold, not deleted.

**Next:** [Keep a case alive with temporal](../keep-a-case-alive-with-temporal/)

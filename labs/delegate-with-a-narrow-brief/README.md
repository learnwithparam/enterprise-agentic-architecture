# Delegate with a narrow brief

## 1. Hook & Goal

**The problem:** a lead agent for Quillon's medical information service gets a doctor's question about storing
Veltrona. It hands that one sub-question to a specialist step. The specialist must never see the doctor's
contacts, consent or other cases, and the lead must never use an answer it has not checked.

**Before:** the whole case goes to every helper, so a helper can leak a doctor's private notes. The lead trusts whatever comes back, even a block from another country.

**After:** the lead builds a brief for this question only: the facts of one country and the current blocks of
one product. The specialist gets a copy of the brief. The lead then accepts an answer only if each block is
in the brief and still current. Every outcome goes on the ledger.

**Your goal:** By the end of this lab you can do the following.

- Explain what a narrow brief hides from a helper.
- Prove that a helper cannot widen its own context.

## 2. Picture & Mental Model

```mermaid
flowchart LR
    A[Question from a doctor] --> B[Lead builds a brief]
    B --> C[Specialist sees only the brief]
    C --> D[Lead checks each block]
    D -->|in the brief and current| E[Answer is used]
    D -->|anything else| F[Answer is refused]
    E --> G[Ledger]
    F --> G
```

> **Shows:** the path one request takes in this lab, from the first check to the result.

| Check | What the test proves |
|---|---|
| 1 | The brief for a German storage question holds one block, and no United States or Ombrexa block. |
| 2 | The specialist step never sees the doctor's name, email, registry id, consent or the case id. |
| 3 | A block outside the brief is refused, so a helper cannot widen its own context. |
| 4 | A block withdrawn after the brief was built is refused at the check. |

## 3. Hands-On Steps

Before you start: [uv](https://docs.astral.sh/uv/) only. No Floci or API key is needed.

The first 5 steps are the `# Step` comments in `delegate`. Read each one in the code, then run the lab.

### Step 1: The brief holds one country and one product, and no doctor.

Open `src/hcpagents/delegation.py` and find `def delegate`. The comment `# Step 1: The brief holds one country and one product, and no doctor.` is inside it.

**Expect:** you find the comment `# Step 1: The brief holds one country and one product, and no doctor.` in `delegate`.

**Fix if stuck:** search `src/hcpagents/delegation.py` for `# Step 1`.

### Step 2: The specialist gets a copy of the brief and nothing else.

Open `src/hcpagents/delegation.py` and find `def delegate`. The comment `# Step 2: The specialist gets a copy of the brief and nothing else.` is inside it.

**Expect:** you find the comment `# Step 2: The specialist gets a copy of the brief and nothing else.` in `delegate`.

**Fix if stuck:** search `src/hcpagents/delegation.py` for `# Step 2`.

### Step 3: The lead refuses a block that is not in the brief or not current.

Open `src/hcpagents/delegation.py` and find `def delegate`. The comment `# Step 3: The lead refuses a block that is not in the brief or not current.` is inside it.

**Expect:** you find the comment `# Step 3: The lead refuses a block that is not in the brief or not current.` in `delegate`.

**Fix if stuck:** search `src/hcpagents/delegation.py` for `# Step 3`.

### Step 4: Write the outcome to the ledger.

Open `src/hcpagents/delegation.py` and find `def delegate`. The comment `# Step 4: Write the outcome to the ledger.` is inside it.

**Expect:** you find the comment `# Step 4: Write the outcome to the ledger.` in `delegate`.

**Fix if stuck:** search `src/hcpagents/delegation.py` for `# Step 4`.

### Step 5: A bad answer gives no block.

Open `src/hcpagents/delegation.py` and find `def delegate`. The comment `# Step 5: A bad answer gives no block.` is inside it.

**Expect:** you find the comment `# Step 5: A bad answer gives no block.` in `delegate`.

**Fix if stuck:** search `src/hcpagents/delegation.py` for `# Step 5`.

### Step 6: Run the lab

```bash
make lab N=delegate-with-a-narrow-brief
```

Expect: 4 passed

**Fix if stuck:** check what the lab needs. [uv](https://docs.astral.sh/uv/) only. No Floci or API key is needed.

### Step 7: Break it and watch the test fail

In `src/hcpagents/delegation.py`, change `if block_id not in allowed:` to `if False:`. Step 3 fails: the
lead would use a United States block for a German doctor. Put it back.

**Expect:** Step 3 fails: the lead would use a United States block for a German doctor.

**Fix if stuck:** put the code back as it was, then run `make lab N=delegate-with-a-narrow-brief` again. It must pass.

## 4. Code Pointer

- `src/hcpagents/context.py`: `for_question`.
- `src/hcpagents/delegation.py`: `specialist`, `check` and `delegate`.
- `docs/adr/0032-agents-talk-through-state-and-events-not-to-each-other.md`.

`outreach.ask_for_content` is the lead's entry point. It reads the content store as it is now. The ledger entry names the case, the blocks and every problem, so Compliance can replay the delegation.

## 5. Self-Check

**Question:** A helper tries to use a block that is not in its brief. What happens?

**Answer:** The lead refuses it at the check.

**Question:** Does the helper see the doctor's name?

**Answer:** No. It never sees the name, email, registry id, consent or case id.

### Try next

Pick a learner issue. Write the test that fails first, then fix it.

- [Every open learner issue](https://github.com/learnwithparam/enterprise-agentic-architecture/issues?q=is%3Aopen+label%3Aassignment)

### New words

- **brief**: The small set of facts handed to a helper for one question.
- **specialist**: A helper step that answers one sub-question.
- **block**: A piece of approved text that a reply may quote.
- **ledger**: The saved record of what the system did.

**Next:** [Fit the thread to a token budget](../fit-the-thread-to-a-token-budget/)

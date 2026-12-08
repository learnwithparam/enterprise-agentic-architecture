# Watch with the sentinel and the steward

## 1. Hook & Goal

**The problem:** a field rep writes "patient developed a rash" in a CRM note. Nobody asked a question, but a
legal reporting clock has started. And when Legal withdraws a content block, every draft that quoted it
must stop being sendable.

**Before:** both depend on someone remembering to look.

**After:** a sentinel reads every channel on its own and raises a safety signal once per event. A steward
watches content and invalidates drafts the moment a block is withdrawn (ADR 0018 and 0024).

**Your goal:** By the end of this lab you can do the following.

- Trace a safety signal that arrives with nobody asking.
- Prove that a withdrawn block blocks the drafts that quoted it.

## 2. Picture & Mental Model

```mermaid
flowchart LR
    C[CRM, portal, contact centre] -->|signed, lands once| Q[(Event queue)]
    Q --> S[Sentinel: safety screen]
    S -->|signal| PV[Pharmacovigilance intake]
    W[Withdraw a block] --> T[Steward workflow]
    T -->|draft_invalidated| D[Drafts that quoted it]
```

> **Shows:** the path one request takes in this lab, from the first check to the result.

![An adverse event case](../../docs/product-walkthrough-shots/case-adverse-event-desktop.webp)

> **Shows:** An adverse event case. Pharmacovigilance owns it and the AI writes no reply.

| Check | What the test proves |
|---|---|
| 1 | A rash in a rep's note reaches pharmacovigilance, and nobody called anything. |
| 2 | Reading the same event twice raises one signal. |
| 3 | Withdrawing a block makes the steward invalidate the draft that quoted it, so approval is blocked. |

## 3. Hands-On Steps

Before you start: Docker, [uv](https://docs.astral.sh/uv/) and `make up` (Postgres, Floci and Temporal). No API key.

The first 5 steps are the `# Step` comments in `_perceive`. Read each one in the code, then run the lab.

### Step 1: Read the note and run the safety screen.

Open `src/hcpagents/sentinel.py` and find `def _perceive`. The comment `# Step 1: Read the note and run the safety screen.` is inside it.

**Expect:** you find the comment `# Step 1: Read the note and run the safety screen.` in `_perceive`.

**Fix if stuck:** search `src/hcpagents/sentinel.py` for `# Step 1`.

### Step 2: A note with no hit is left alone.

Open `src/hcpagents/sentinel.py` and find `def _perceive`. The comment `# Step 2: A note with no hit is left alone.` is inside it.

**Expect:** you find the comment `# Step 2: A note with no hit is left alone.` in `_perceive`.

**Fix if stuck:** search `src/hcpagents/sentinel.py` for `# Step 2`.

### Step 3: Hand the signal to pharmacovigilance.

Open `src/hcpagents/sentinel.py` and find `def _perceive`. The comment `# Step 3: Hand the signal to pharmacovigilance.` is inside it.

**Expect:** you find the comment `# Step 3: Hand the signal to pharmacovigilance.` in `_perceive`.

**Fix if stuck:** search `src/hcpagents/sentinel.py` for `# Step 3`.

### Step 4: Freeze contact with that doctor.

Open `src/hcpagents/sentinel.py` and find `def _perceive`. The comment `# Step 4: Freeze contact with that doctor.` is inside it.

**Expect:** you find the comment `# Step 4: Freeze contact with that doctor.` in `_perceive`.

**Fix if stuck:** search `src/hcpagents/sentinel.py` for `# Step 4`.

### Step 5: Write the signal to the ledger.

Open `src/hcpagents/sentinel.py` and find `def _perceive`. The comment `# Step 5: Write the signal to the ledger.` is inside it.

**Expect:** you find the comment `# Step 5: Write the signal to the ledger.` in `_perceive`.

**Fix if stuck:** search `src/hcpagents/sentinel.py` for `# Step 5`.

### Step 6: Run the lab

```bash
make up
make lab N=watch-with-the-sentinel-and-steward
```

Expect: `3 passed`

**Fix if stuck:** check what the lab needs. Docker, [uv](https://docs.astral.sh/uv/) and `make up` (Postgres, Floci and Temporal). No API key.

### Step 7: Break it and watch the test fail

In `src/hcpagents/sentinel.py`, change `hits = rules.safety_screen(row["body"]) if row else []` to
`hits = []`. The first test fails: the rash note is read and nothing reaches pharmacovigilance. Put it back.

**Expect:** The first test fails: the rash note is read and nothing reaches pharmacovigilance.

**Fix if stuck:** put the code back as it was, then run `make lab N=watch-with-the-sentinel-and-steward` again. It must pass.

## 4. Code Pointer

- `src/hcpagents/sentinel.py` and `src/hcpagents/events.py`.
- `src/hcpagents/workflows.py`: `ContentStewardWorkflow`.
- `docs/adr/0018-a-steward-watches-content-and-a-cache-only-ever-forgets.md` and `docs/adr/0024-the-sentinel-reads-every-channel.md`.

Per tenant queues, a dead letter queue for events that keep failing, and an alarm on the dead letters.

## 5. Self-Check

**Question:** A rep's note mentions a rash. Who acts first?

**Answer:** The sentinel. It sends the note to pharmacovigilance without anyone calling it.

**Question:** The same event is read twice. How many signals are raised?

**Answer:** One.

### Try next

Pick a learner issue. Write the test that fails first, then fix it.

- [#17 Prove the EU AI Act classification](https://github.com/learnwithparam/enterprise-agentic-architecture/issues/17)
- [Every open learner issue](https://github.com/learnwithparam/enterprise-agentic-architecture/issues?q=is%3Aopen+label%3Aassignment)

### New words

- **sentinel**: A watcher that reads every channel for safety signals.
- **steward**: A watcher that keeps drafts in step with content changes.
- **idempotent**: Safe to repeat, so the same event gives one result.
- **dead letter queue**: A holding place for events that keep failing.

**Next:** [Delegate with a narrow brief](../delegate-with-a-narrow-brief/)

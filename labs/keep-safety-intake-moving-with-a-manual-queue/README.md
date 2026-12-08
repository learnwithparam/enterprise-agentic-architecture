# Keep safety intake moving with a manual queue

## 1. Hook & Goal

**The problem:** a rep's note says "patient developed a rash". At that moment the safety detector fails. A
failed detector must not turn an adverse event into a normal review item. No note may be dropped.

**Before:** a failing safety model threw away the rule hits. The case went to review, not to
pharmacovigilance. A detector that stopped quietly dropped notes.

**After:** the rule hits are saved before any model runs. A model failure keeps them, and the case still
goes to pharmacovigilance. If the detector fails, or is silent for two hours, a person screens each note
from a manual queue. Each safety intake has one business day to be acknowledged. A late one is flagged once.

**Your goal:** By the end of this lab you can do the following.

- Explain what happens to safety notes when the detector is down.
- Prove that no note is dropped.

## 2. Picture & Mental Model

```mermaid
flowchart LR
    N[New note] --> D{Detector healthy?}
    D -->|yes| S[Rule screen, then model]
    D -->|down or failing| M[(Manual screening queue)]
    S -->|hit| PV[Pharmacovigilance intake with ack due]
    S -->|model fails, hit kept| PV
    PV -->|no ack in a business day| F[Flagged overdue, once]
```

> **Shows:** the path one request takes in this lab, from the first check to the result.

| Check | What the test proves |
|---|---|
| 1 | A note read while the detector is down lands in the manual queue and is not dropped. |
| 2 | An acknowledgment is due one business day later, so a Friday signal is due on Monday. |
| 3 | An overdue intake is put on the ledger once and an acknowledged intake never is. |

## 3. Hands-On Steps

Before you start: [uv](https://docs.astral.sh/uv/). No Docker, no API key. The lab test fakes the store and the ledger in memory.

### Step 1: Run the lab

```bash
make lab N=keep-safety-intake-moving-with-a-manual-queue
```

Expect: `3 passed`

**Fix if stuck:** check what the lab needs. [uv](https://docs.astral.sh/uv/). No Docker, no API key. The lab test fakes the store and the ledger in memory.

### Step 2: Break it and watch the test fail

In `src/hcpagents/safety_clock.py`, change `OUTAGE_LIMIT = timedelta(hours=2)` to `timedelta(hours=200)`.
The first test fails: a detector silent for three hours is still treated as healthy. Put it back.

**Expect:** The first test fails: a detector silent for three hours is still treated as healthy.

**Fix if stuck:** put the code back as it was, then run `make lab N=keep-safety-intake-moving-with-a-manual-queue` again. It must pass.

## 4. Code Pointer

- `src/hcpagents/safety_clock.py`: the two clocks and the manual queue.
- `src/hcpagents/case_core.py`: `safety_screen` saves the rule hits first.
- `src/hcpagents/sentinel.py`: `_screen` sends a note to a person when the detector is down.

A real business calendar with public holidays for each country. A page for the person on call, and an alarm
on the age of the oldest item in the manual queue.

## 5. Self-Check

**Question:** The detector is down. Where does a new note go?

**Answer:** To the manual queue, where a person reads it.

**Question:** A signal arrives on Friday. When is the acknowledgment due?

**Answer:** On Monday, one business day later.

### Try next

Pick a learner issue. Write the test that fails first, then fix it.

- [#15 Test day zero and quotes on safety reports](https://github.com/learnwithparam/enterprise-agentic-architecture/issues/15)
- [Every open learner issue](https://github.com/learnwithparam/enterprise-agentic-architecture/issues?q=is%3Aopen+label%3Aassignment)

### New words

- **acknowledgment**: The safety team confirming it has the signal.
- **heartbeat**: A small record the detector writes after each healthy pass.
- **manual queue**: A list a person works through when the detector cannot.

**Next:** [Split data into zones](../split-data-into-zones/)

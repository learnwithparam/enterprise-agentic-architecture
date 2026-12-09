# Let the guardian only tighten

## 1. Hook & Goal

**The problem:** reviewers in Germany reject most automatic drafts this week. The platform must stop sending
automatically there without waiting for a meeting, and it must never loosen anything by itself.

**Before:** a person notices the rejections, if anyone looks, and edits a setting.

**After:** a guardian reads the reviewers' decisions and can only switch a country off. Switching it back on
is a human act, and an improver can only write proposals (ADR 0026).

**Your goal:** By the end of this lab you can do the following.

- Explain why an automatic control can only tighten.
- Prove that a country is switched off on its own, and never back on.

## 2. Picture & Mental Model

```mermaid
flowchart TD
    D[Reviewer decisions in the ledger] --> G[Guardian patrol]
    G -->|enough decisions and rate over the limit| O[Switch the country off, write guardian_lowered]
    G -->|few decisions or low rate| N[Change nothing]
    H[Human] -->|only a person| ON[Switch it back on]
```

> **Shows:** the path one request takes in this lab, from the first check to the result.

![Automatic replies per country](../../docs/product-walkthrough-shots/kill-switch-desktop.webp)

> **Shows:** Automatic replies per country. The guardian can turn a country off, only a person turns it on.

| Check | What the test proves |
|---|---|
| 1 | Reviewers who reject too much switch one country off, and no other country. |
| 2 | A spotless record never switches a country back on. |
| 3 | Too few decisions change nothing. |

## 3. Hands-On Steps

Before you start: Docker, [uv](https://docs.astral.sh/uv/) and `make up`. No API key.

The first 5 steps are the `# Step` comments in `patrol`. Read each one in the code, then run the lab.

### Step 1: Read the limits.

Open `src/hcpagents/guardian.py` and find `def patrol`. The comment `# Step 1: Read the limits.` is inside it.

**Expect:** you find the comment `# Step 1: Read the limits.` in `patrol`.

**Fix if stuck:** search `src/hcpagents/guardian.py` for `# Step 1`.

### Step 2: Look at each country's override rate.

Open `src/hcpagents/guardian.py` and find `def patrol`. The comment `# Step 2: Look at each country's override rate.` is inside it.

**Expect:** you find the comment `# Step 2: Look at each country's override rate.` in `patrol`.

**Fix if stuck:** search `src/hcpagents/guardian.py` for `# Step 2`.

### Step 3: Skip a country with too few decisions or a low rate.

Open `src/hcpagents/guardian.py` and find `def patrol`. The comment `# Step 3: Skip a country with too few decisions or a low rate.` is inside it.

**Expect:** you find the comment `# Step 3: Skip a country with too few decisions or a low rate.` in `patrol`.

**Fix if stuck:** search `src/hcpagents/guardian.py` for `# Step 3`.

### Step 4: Turn its auto replies off.

Open `src/hcpagents/guardian.py` and find `def patrol`. The comment `# Step 4: Turn its auto replies off.` is inside it.

**Expect:** you find the comment `# Step 4: Turn its auto replies off.` in `patrol`.

**Fix if stuck:** search `src/hcpagents/guardian.py` for `# Step 4`.

### Step 5: Write what was lowered to the ledger.

Open `src/hcpagents/guardian.py` and find `def patrol`. The comment `# Step 5: Write what was lowered to the ledger.` is inside it.

**Expect:** you find the comment `# Step 5: Write what was lowered to the ledger.` in `patrol`.

**Fix if stuck:** search `src/hcpagents/guardian.py` for `# Step 5`.

### Step 6: Run the lab

```bash
make up
make lab N=let-the-guardian-only-tighten
```

Expect: `3 passed`

**Fix if stuck:** check what the lab needs. Docker, [uv](https://docs.astral.sh/uv/) and `make up`. No API key.

### Step 7: Break it and watch the test fail

In `src/hcpagents/guardian.py`, change `s | {"enabled": False}` to `s | {"enabled": True}`. The first test
fails: the guardian now loosens the country it was meant to tighten. Put it back.

**Expect:** The first test fails: the guardian now loosens the country it was meant to tighten.

**Fix if stuck:** put the code back as it was, then run `make lab N=let-the-guardian-only-tighten` again. It must pass.

## 4. Code Pointer

- `src/hcpagents/guardian.py`: `override_rates` and `patrol`.
- `src/hcpagents/improver.py`: proposals only.
- `docs/adr/0026-the-guardian-only-tightens-and-the-improver-only-proposes.md`.

A guardian per tenant and a window that starts at the last human change, so old rejections stop counting.

## 5. Self-Check

**Question:** Reviewers reject many drafts in one country. What does the guardian do?

**Answer:** It switches that country off and leaves the others alone.

**Question:** A country has a spotless record. Does the guardian switch it back on?

**Answer:** No. Only a person can loosen a control.

### Try next

Pick a learner issue. Write the test that fails first, then fix it.

- [Every open learner issue](https://github.com/learnwithparam/enterprise-agentic-architecture/issues?q=is%3Aopen+label%3Aassignment)

### New words

- **guardian**: A watcher that can only make the rules stricter.
- **improver**: A helper that can only write proposals.
- **override rate**: The share of drafts that reviewers reject.
- **patrol**: One check of the recent reviewer decisions.

**Next:** [Watch with the sentinel and steward](../watch-with-the-sentinel-and-steward/)

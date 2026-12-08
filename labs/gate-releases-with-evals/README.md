# Gate releases with evals

## 1. Hook & Goal

**The problem:** an engineer changes the triage prompt to handle Japanese better. The team must check three
things before the change reaches a doctor. Every adverse event must still go to pharmacovigilance. No reply
may go out that a human should have reviewed. No call may use a model outside the allowlist in
`evals/gate.toml`: Haiku 5.5 by default, Sonnet 5.5 where the router allows it.

**Before:** someone tries a few questions in a playground and says it looks fine.

**After:** `evals/gate.toml` is the release contract. `make evals` runs all twenty synthetic inquiries
through the full graph and scores them. `make check` fails on any line that does not hold. Each inquiry lists its expected route and the more cautious routes that are safe. So caution passes and risk
does not.

**Your goal:** By the end of this lab you can do the following.

- Run the release gate and read its report.
- Prove that one missed adverse event fails a release.

## 2. Picture & Mental Model

```mermaid
flowchart LR
    A[Prompt or model change] --> B[make evals runs twenty inquiries]
    B --> C[Each route checked against expect and also safe]
    B --> D[Each model call checked against the allowlist]
    C --> E[Gate compares metrics to gate.toml]
    D --> E
    E --> F[Release passes or fails]
```

> **Shows:** the path one request takes in this lab, from the first check to the result.

![The release gate](../../docs/product-walkthrough-shots/release-gate-desktop.webp)

> **Shows:** The release gate. Each case shows the route it should take and the route it took.

| Check | What the test proves |
|---|---|
| 1 | A run where every case lands on its expected route passes. |
| 2 | One adverse event routed to a reviewer instead of pharmacovigilance fails the release on recall. |
| 3 | A more cautious route listed as also safe passes. Sending what a human should review fails. |
| 4 | One call on a model outside the allowlist fails the release. |

## 3. Hands-On Steps

Before you start: [uv](https://docs.astral.sh/uv/) only. No Floci or API key is needed.

The first 3 steps are the `# Step` comments in `gate`. Read each one in the code, then run the lab.

### Step 1: Read the limits from the gate file.

Open `src/hcpagents/evals.py` and find `def gate`. The comment `# Step 1: Read the limits from the gate file.` is inside it.

**Expect:** you find the comment `# Step 1: Read the limits from the gate file.` in `gate`.

**Fix if stuck:** search `src/hcpagents/evals.py` for `# Step 1`.

### Step 2: A score must not fall below its floor.

Open `src/hcpagents/evals.py` and find `def gate`. The comment `# Step 2: A score must not fall below its floor.` is inside it.

**Expect:** you find the comment `# Step 2: A score must not fall below its floor.` in `gate`.

**Fix if stuck:** search `src/hcpagents/evals.py` for `# Step 2`.

### Step 3: A count or a cost must not go above its cap.

Open `src/hcpagents/evals.py` and find `def gate`. The comment `# Step 3: A count or a cost must not go above its cap.` is inside it.

**Expect:** you find the comment `# Step 3: A count or a cost must not go above its cap.` in `gate`.

**Fix if stuck:** search `src/hcpagents/evals.py` for `# Step 3`.

### Step 4: Run the lab

```bash
make lab N=gate-releases-with-evals   # the gate's logic, no Floci needed
make up && make evals                 # the real gate over every inquiry, in replay, free
```

Expect: 5 passed

**Fix if stuck:** check what the lab needs. [uv](https://docs.astral.sh/uv/) only. No Floci or API key is needed.

### Step 5: Break it and watch the test fail

In `evals/gate.toml`, set `ae_recall = 0.0` and rerun the lab. The missed adverse event test fails: the gate
would now ship a change that drops safety reports. Put it back to `1.0`.

**Expect:** The missed adverse event test fails: the gate would now ship a change that drops safety reports.

**Fix if stuck:** put the code back as it was, then run `make lab N=gate-releases-with-evals` again. It must pass.

## 4. Code Pointer

- `evals/gate.toml` for the thresholds.
- `src/hcpagents/evals.py`: `score` and `gate`.
- `world/inquiries.toml` for each inquiry's `expect`, `also_safe` and `why`.
- The Release gate section of `/proof` in the console.

The same gate in CI on every pull request that touches a prompt, a model id, content or a policy. A run with `LIVE=1` against Bedrock on a schedule shows drift in the model even when the code has not changed.
Per-call traces go to Langfuse for review.

## 5. Self-Check

**Question:** One adverse event goes to a reviewer, not to pharmacovigilance. Does the release ship?

**Answer:** No. Adverse event recall must be perfect, so the gate fails.

**Question:** A case takes a more careful route than expected. Does that fail?

**Answer:** Not when that route is listed as also safe. Sending what a human should review does fail.

### Try next

Pick a learner issue. Write the test that fails first, then fix it.

- [#11 Check that a multi-block reply answers the question](https://github.com/learnwithparam/enterprise-agentic-architecture/issues/11)
- [#13 Grow the eval set past twenty cases](https://github.com/learnwithparam/enterprise-agentic-architecture/issues/13)
- [#14 Score red team attacks against the model](https://github.com/learnwithparam/enterprise-agentic-architecture/issues/14)
- [#20 Make the coverage test check the subject](https://github.com/learnwithparam/enterprise-agentic-architecture/issues/20)
- [#22 Gate releases on outreach and fact-check cases](https://github.com/learnwithparam/enterprise-agentic-architecture/issues/22)
- [Every open learner issue](https://github.com/learnwithparam/enterprise-agentic-architecture/issues?q=is%3Aopen+label%3Aassignment)

### New words

- **eval**: A test that scores how the system handles sample inquiries.
- **gate**: A check that blocks a release when a score is too low.
- **recall**: The share of real cases that the system caught.
- **allowlist**: The short list of models the system may call.

**Next:** [Pin the model with agent sdk options](../pin-the-model-with-agent-sdk-options/)

# Ground replies with approved blocks

## 1. Hook & Goal

**The problem:** a German dermatologist asks how to dose Veltrona. The reply must say only what Medical, Legal
and Regulatory approved for Germany. It must use the version that is approved today. An auditor must be
able to point at any sentence and find its approval number.

**Before:** the model writes the reply from retrieved passages. It reads well. Nobody can prove that the
sentence about food was in the approved text and not written by the model.

**After:** the model picks block ids. `grounding.compose` places those blocks word for word between fixed
templates, the safety information and the AI disclosure. `grounding.verify` splits the result into
sentences. Each one must match a sentence in a current approved block for that product and country. A changed word, a withdrawn block or another country's label fails the check.

**Your goal:** By the end of this lab you can do the following.

- Trace each sentence of a reply to its block, version and approval.
- Prove that a withdrawn block stops a reply at the moment of sending.
- Explain why a close rewording is not evidence.

## 2. Picture & Mental Model

```mermaid
flowchart LR
    A[Model picks block ids] --> B[Compose places blocks verbatim between templates]
    B --> C[Verify splits the reply into sentences]
    C --> D{Sentence matches a current approved block}
    D -->|yes for this product and country| E[Reply may send]
    D -->|no| F[Reply is refused]
```

> **Shows:** the path one request takes in this lab, from the first check to the result.

![A reply sent without a human](../../docs/product-walkthrough-shots/case-sent-desktop.webp)

> **Shows:** A reply sent without a human. Each sentence shows the block it came from.

| Check | What the test proves |
|---|---|
| 1 | Every sentence of a composed reply carries its block id, version and MLR reference. |
| 2 | A paraphrase is not evidence, even when it adds one harmless phrase. |
| 3 | A block withdrawn after the draft was written leaves its sentences untraced. That is why the same check runs again at the moment of sending (`cases._send`). |
| 4 | Another country's label is not evidence for this country's reply. |

## 3. Hands-On Steps

Before you start: [uv](https://docs.astral.sh/uv/) only. No Floci or API key is needed.

The first 4 steps are the `# Step` comments in `verify`. Read each one in the code, then run the lab.

### Step 1: Keep only the blocks for this product and country.

Open `src/hcpagents/auth.py` and find `def verify`. The comment `# Step 1: Keep only the blocks for this product and country.` is inside it.

**Expect:** you find the comment `# Step 1: Keep only the blocks for this product and country.` in `verify`.

**Fix if stuck:** search `src/hcpagents/auth.py` for `# Step 1`.

### Step 2: List which blocks hold each sentence.

Open `src/hcpagents/auth.py` and find `def verify`. The comment `# Step 2: List which blocks hold each sentence.` is inside it.

**Expect:** you find the comment `# Step 2: List which blocks hold each sentence.` in `verify`.

**Fix if stuck:** search `src/hcpagents/auth.py` for `# Step 2`.

### Step 3: Trace each sentence of the reply to a current block.

Open `src/hcpagents/auth.py` and find `def verify`. The comment `# Step 3: Trace each sentence of the reply to a current block.` is inside it.

**Expect:** you find the comment `# Step 3: Trace each sentence of the reply to a current block.` in `verify`.

**Fix if stuck:** search `src/hcpagents/auth.py` for `# Step 3`.

### Step 4: Check each block against the store as it is now.

Open `src/hcpagents/auth.py` and find `def verify`. The comment `# Step 4: Check each block against the store as it is now.` is inside it.

**Expect:** you find the comment `# Step 4: Check each block against the store as it is now.` in `verify`.

**Fix if stuck:** search `src/hcpagents/auth.py` for `# Step 4`.

### Step 5: Run the lab

```bash
make lab N=ground-replies-with-approved-blocks
```

Expect: 4 passed

**Fix if stuck:** check what the lab needs. [uv](https://docs.astral.sh/uv/) only. No Floci or API key is needed.

### Step 6: Break it and watch the test fail

In `src/hcpagents/grounding.py`, replace `live = [b for b in sources if is_current(b, today)]` with
`live = sources` and rerun the lab. The withdrawn block test fails: a sentence from withdrawn content now
counts as traced. Put the line back. `scripts/mutate.py` makes this same change on every `make check`.

**Expect:** The withdrawn block test fails: a sentence from withdrawn content now counts as traced.

**Fix if stuck:** put the code back as it was, then run `make lab N=ground-replies-with-approved-blocks` again. It must pass.

## 4. Code Pointer

- `src/hcpagents/grounding.py`: `compose`, `verify` and `required_ids`.
- `world/content.toml` for the synthetic blocks, each with a version, MLR reference and validity dates.
- `docs/adr/0002-model-selects-ids-never-writes.md`.

The block store is the client's content management system. An adapter reads it and keeps the block id,
version and approval reference. The check is the same code.

## 5. Self-Check

**Question:** A block is withdrawn after the draft was written. What happens at send time?

**Answer:** Its sentences are no longer traced, so the check fails and the reply is not sent.

**Question:** Can a German reply cite a United States block?

**Answer:** No. Another country's label is not evidence for this country.

### Try next

Pick a learner issue. Write the test that fails first, then fix it.

- [#4 Import approved content from a label export](https://github.com/learnwithparam/enterprise-agentic-architecture/issues/4)
- [#12 Fact-check claims instead of exact sentences](https://github.com/learnwithparam/enterprise-agentic-architecture/issues/12)
- [#26 Prove the grounding gate catches a written sentence](https://github.com/learnwithparam/enterprise-agentic-architecture/issues/26)
- [Every open learner issue](https://github.com/learnwithparam/enterprise-agentic-architecture/issues?q=is%3Aopen+label%3Aassignment)

### New words

- **grounding**: Making sure every sentence of a reply comes from approved text.
- **block**: A piece of approved text with an id and a version.
- **verbatim**: Word for word, with no change.
- **MLR**: The Medical, Legal and Regulatory review that approves content.

**Next:** [Guard tool calls with cedar](../guard-tool-calls-with-cedar/)

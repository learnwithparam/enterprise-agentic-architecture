# Prove the audit trail with a hash chain

## 1. Hook & Goal

**The problem:** an inspector asks how inquiry inq-105, a reported rash, was handled six months ago. Compliance
must show the route it took and who touched it. It must also show that nobody changed the record
afterwards, even someone with database access.

**Before:** an audit table. Anyone who can write to it can change a row. The changed row looks exactly like
the real one.

**After:** each ledger entry is hashed together with the hash before it (`ledger.digest`). So editing any
past entry breaks the chain at that entry. Every tenth hash is signed with a KMS key. Every entry is also
written to an S3 bucket under Object Lock in compliance mode for ten years. An insider may rewrite the
chain from the edit onwards, but still cannot forge the signatures or delete the archived copies.

**Your goal:** By the end of this lab you can do the following.

- Prove that an edit to any past entry is found.
- Explain why recomputing one hash only moves the break.

## 2. Picture & Mental Model

```mermaid
flowchart LR
    A[New ledger entry] --> B[Hash over previous hash and entry]
    B --> C[Row written to the chain]
    B --> D[Checkpoint hash signed with KMS]
    B --> E[Copy written to S3 under Object Lock]
    C --> F[Verify recomputes every hash]
    D --> F
    F --> G[An edit breaks the chain at that entry]
```

> **Shows:** the path one request takes in this lab, from the first check to the result.

![Tamper with the ledger](../../docs/product-walkthrough-shots/ledger-tamper-desktop.webp)

> **Shows:** Tamper with the ledger. The chain breaks at the edited entry.

| Check | What the test proves |
|---|---|
| 1 | An untouched chain verifies, and each hash depends on the one before it. |
| 2 | Changing a past route from `pv` to `send` breaks the chain at exactly that entry. |
| 3 | Recomputing that entry's hash only moves the break to the next entry. A forger has to rewrite every later entry, which the signed checkpoints and the locked archive catch. |
| 4 | On Floci, deleting an archived entry is refused by Object Lock. |

## 3. Hands-On Steps

Before you start: Docker, [uv](https://docs.astral.sh/uv/) and `make up` (Floci, for the Object Lock test).

The first 3 steps are the `# Step` comments in `verify`. Read each one in the code, then run the lab.

### Step 1: Read every row of this chain.

Open `src/hcpagents/auth.py` and find `def verify`. The comment `# Step 1: Read every row of this chain.` is inside it.

**Expect:** you find the comment `# Step 1: Read every row of this chain.` in `verify`.

**Fix if stuck:** search `src/hcpagents/auth.py` for `# Step 1`.

### Step 2: Redo each hash and name the first row that does not match.

Open `src/hcpagents/auth.py` and find `def verify`. The comment `# Step 2: Redo each hash and name the first row that does not match.` is inside it.

**Expect:** you find the comment `# Step 2: Redo each hash and name the first row that does not match.` in `verify`.

**Fix if stuck:** search `src/hcpagents/auth.py` for `# Step 2`.

### Step 3: Check the signature on each signed checkpoint.

Open `src/hcpagents/auth.py` and find `def verify`. The comment `# Step 3: Check the signature on each signed checkpoint.` is inside it.

**Expect:** you find the comment `# Step 3: Check the signature on each signed checkpoint.` in `verify`.

**Fix if stuck:** search `src/hcpagents/auth.py` for `# Step 3`.

### Step 4: Run the lab

```bash
make up
make lab N=prove-the-audit-trail-with-a-hash-chain
```

Expect: 5 passed

**Fix if stuck:** check what the lab needs. Docker, [uv](https://docs.astral.sh/uv/) and `make up` (Floci, for the Object Lock test).

### Step 5: Break it and watch the test fail

In `src/hcpagents/ledger.py`, change `digest` to hash only the entry: replace `(prev + json.dumps(` with
`(json.dumps(` and rerun the lab. "Each hash covers the one before it" fails: entries could now be removed
or reordered without changing any hash. Put it back.

**Expect:** "Each hash covers the one before it" fails: entries could now be removed or reordered without changing any hash.

**Fix if stuck:** put the code back as it was, then run `make lab N=prove-the-audit-trail-with-a-hash-chain` again. It must pass.

## 4. Code Pointer

- `src/hcpagents/ledger.py`: `digest`, `append`, `verify`, `tamper`, `restore`, `try_delete_archive`.
- `docs/adr/0005-hash-chain-ledger-and-object-lock.md`.
- In the console, `/proof` lets you change a past entry, see the break, restore it and try to delete the archive.

The same code runs against DynamoDB, KMS and S3 in the client's account. The archive bucket sits in a
separate account that the platform team cannot administer.

## 5. Self-Check

**Question:** Someone changes an old route from pv to send. What does the check show?

**Answer:** The chain breaks at exactly that entry.

**Question:** Why can nobody delete an archived entry?

**Answer:** The archive bucket uses Object Lock, which refuses the delete.

### Try next

Pick a learner issue. Write the test that fails first, then fix it.

- [#10 Export an audit pack for each case](https://github.com/learnwithparam/enterprise-agentic-architecture/issues/10)
- [Every open learner issue](https://github.com/learnwithparam/enterprise-agentic-architecture/issues?q=is%3Aopen+label%3Aassignment)

### New words

- **hash chain**: A list where each entry holds a fingerprint of the one before it.
- **ledger**: The saved record of what the system did.
- **KMS**: The AWS service that holds signing keys.
- **Object Lock**: An S3 setting that stops anyone from deleting a file for a set time.

**Next:** [Gate releases with evals](../gate-releases-with-evals/)

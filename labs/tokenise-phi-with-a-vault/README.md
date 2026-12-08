# Tokenise PHI with a vault

## 1. Hook & Goal

**The problem:** a doctor writes to Quillon's medical information service with a name, a registry id and a
phone number in the text. A model drafts the reply. The model must never see who the doctor is, and the
doctor must still get a reply that names them.

**Before:** the inquiry goes to the model as it is. The name and the phone number sit in the prompt, in the
provider's logs and in every trace.

**After:** before the model reads the text, each name, id, email and phone number becomes a token such as
`[NAME_1]`. The real values wait in a vault for that one case. When the reply comes back, the tokens are
swapped for the real values. The vault is sealed with a key of the tenant, so another tenant cannot open it.

**Your goal:** By the end of this lab you can do the following.

- Trace personal data out of a prompt and back into the reply.
- Prove that a vault knows only its own tokens.

## 2. Picture & Mental Model

```mermaid
flowchart LR
    A[Inquiry text] --> B[tokenise]
    B --> C[Model sees tokens]
    B --> V[(Vault of the case, sealed)]
    C --> D[Reply with tokens]
    D --> E[restore]
    V --> E
    E --> F[Reply the doctor reads]
```

> **Shows:** the path one request takes in this lab, from the first check to the result.

| Check | What the test proves |
|---|---|
| 1 | No name, registry id or phone number is left in the text the model reads. |
| 2 | The same value always gets the same token inside one case. |
| 3 | Swapping back gives the original text, character for character. |
| 4 | A vault knows only its own tokens. |
| 5 | A patient name, a birth date and a street address in free text are tokens too, and the medical words stay. |

## 3. Hands-On Steps

Before you start: [uv](https://docs.astral.sh/uv/) only. No Floci or API key is needed. The sealing and the tenant wall are
proved on Floci in `tests/test_live_i_phi_vault.py`.

The first 3 steps are the `# Step` comments in `tokenise`. Read each one in the code, then run the lab.

### Step 1: Open the vault of this case.

Open `src/hcpagents/phi_vault.py` and find `def tokenise`. The comment `# Step 1: Open the vault of this case.` is inside it.

**Expect:** you find the comment `# Step 1: Open the vault of this case.` in `tokenise`.

**Fix if stuck:** search `src/hcpagents/phi_vault.py` for `# Step 1`.

### Step 2: Swap each personal value for one token.

Open `src/hcpagents/phi_vault.py` and find `def tokenise`. The comment `# Step 2: Swap each personal value for one token.` is inside it.

**Expect:** you find the comment `# Step 2: Swap each personal value for one token.` in `tokenise`.

**Fix if stuck:** search `src/hcpagents/phi_vault.py` for `# Step 2`.

### Step 3: Seal the vault again if it grew.

Open `src/hcpagents/phi_vault.py` and find `def tokenise`. The comment `# Step 3: Seal the vault again if it grew.` is inside it.

**Expect:** you find the comment `# Step 3: Seal the vault again if it grew.` in `tokenise`.

**Fix if stuck:** search `src/hcpagents/phi_vault.py` for `# Step 3`.

### Step 4: Run the lab

```bash
make lab N=tokenise-phi-with-a-vault
```

Expect: 5 passed

**Fix if stuck:** check what the lab needs. [uv](https://docs.astral.sh/uv/) only. No Floci or API key is needed. The sealing and the tenant wall are
proved on Floci in `tests/test_live_i_phi_vault.py`.

### Step 5: Break it and watch the test fail

In `src/hcpagents/phi_vault.py`, in `swap_out`, change the line that swaps phone numbers to `text = text`.
Step 1 fails: a phone number would reach the model. Put it back.

**Expect:** Step 1 fails: a phone number would reach the model.

**Fix if stuck:** put the code back as it was, then run `make lab N=tokenise-phi-with-a-vault` again. It must pass.

## 4. Code Pointer

- `src/hcpagents/phi_vault.py`: `tokenise`, `restore`, `swap_out` and `swap_back`.
- `src/hcpagents/privacy.py`: the tenant key that seals the vault.

The vault is a row in the tenant's own table, sealed with AES-GCM under a key kept in SSM for that case.
Delete the key and the vault cannot be read. A second tenant with the same case id gets nothing back.

## 5. Self-Check

**Question:** Does the model ever read a patient's phone number?

**Answer:** No. It reads a token. The vault swaps the number back into the reply.

**Question:** The same name appears twice in one case. How many tokens does it get?

**Answer:** One. The same value always gets the same token inside one case.

### Try next

Pick a learner issue. Write the test that fails first, then fix it.

- [#7 Catch German patient names before the model sees them](https://github.com/learnwithparam/enterprise-agentic-architecture/issues/7)
- [#8 Redact personal data from model prompts](https://github.com/learnwithparam/enterprise-agentic-architecture/issues/8)
- [Every open learner issue](https://github.com/learnwithparam/enterprise-agentic-architecture/issues?q=is%3Aopen+label%3Aassignment)

### New words

- **PHI**: Private health data, such as a name or phone number.
- **tokenise**: Swap a private value for a placeholder like [NAME_1].
- **vault**: The sealed store that holds the real values for one case.
- **AES-GCM**: A way to lock data so nobody can read or change it without the key.

**Next:** [Pin mcp tools with description hashes](../pin-mcp-tools-with-description-hashes/)

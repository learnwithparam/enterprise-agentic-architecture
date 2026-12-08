# Isolate tenants with row level security

## 1. Hook & Goal

**The problem:** a second pharmaceutical company joins the platform. Its content, cases and ledger must be
invisible to the first, even if one query forgets a `WHERE tenant_id = ...`.

**Before:** isolation is a filter every query has to remember. One missing filter shows a client another
client's medical content.

**After:** Postgres enforces it. Every table forces row level security with a policy on `app.tenant_id`, and
the app role has no way around it (ADR 0009 and 0011).

**Your goal:** By the end of this lab you can do the following.

- Prove that the database, not the code, refuses another tenant's rows.
- Find the migration line that turns the rule on.

## 2. Picture & Mental Model

```mermaid
flowchart LR
    A[Request with a signed token] --> B[Server sets app.tenant_id]
    B --> C[(Postgres: forced row level security)]
    C -->|policy matches| D[Only this tenant's rows]
    C -->|no tenant set| E[Nothing]
    C -->|insert for another tenant| F[Refused]
```

> **Shows:** the path one request takes in this lab, from the first check to the result.

| Check | What the test proves |
|---|---|
| 1 | With no tenant set, the app role sees no rows. |
| 2 | The app role cannot write a row for another tenant. |
| 3 | A second tenant starts with an empty world while the first tenant's rows stay untouched. |
| 4 | The migration itself declares `FORCE` and a policy that checks the tenant on read and write. |

## 3. Hands-On Steps

Before you start: Docker, [uv](https://docs.astral.sh/uv/) and `make up`. No API key.

The first 3 steps are the `# Step` comments in `session`. Read each one in the code, then run the lab.

### Step 1: Open one transaction as the app user.

Open `src/hcpagents/api_cases.py` and find `def session`. The comment `# Step 1: Open one transaction as the app user.` is inside it.

**Expect:** you find the comment `# Step 1: Open one transaction as the app user.` in `session`.

**Fix if stuck:** search `src/hcpagents/api_cases.py` for `# Step 1`.

### Step 2: Tell the database which tenant this is, so its row rules apply.

Open `src/hcpagents/api_cases.py` and find `def session`. The comment `# Step 2: Tell the database which tenant this is, so its row rules apply.` is inside it.

**Expect:** you find the comment `# Step 2: Tell the database which tenant this is, so its row rules apply.` in `session`.

**Fix if stuck:** search `src/hcpagents/api_cases.py` for `# Step 2`.

### Step 3: Hand the connection to the caller.

Open `src/hcpagents/api_cases.py` and find `def session`. The comment `# Step 3: Hand the connection to the caller.` is inside it.

**Expect:** you find the comment `# Step 3: Hand the connection to the caller.` in `session`.

**Fix if stuck:** search `src/hcpagents/api_cases.py` for `# Step 3`.

### Step 4: Run the lab

```bash
make up
make lab N=isolate-tenants-with-row-level-security
```

Expect: `4 passed`

**Fix if stuck:** check what the lab needs. Docker, [uv](https://docs.astral.sh/uv/) and `make up`. No API key.

### Step 5: Break it and watch the test fail

In `migrations/001_documents.sql`, change the `docs` policy to `USING (true)` and rerun the lab. The
migration test fails: the policy no longer checks the tenant, and a fresh database would show every tenant to
every other. Put it back.

**Expect:** The migration test fails: the policy no longer checks the tenant, and a fresh database would show every tenant to every other.

**Fix if stuck:** put the code back as it was, then run `make lab N=isolate-tenants-with-row-level-security` again. It must pass.

## 4. Code Pointer

- `migrations/001_documents.sql`: `ENABLE`, `FORCE` and the `tenant_isolation` policy.
- `src/hcpagents/db.py`: `as_tenant` and `session`.
- `tests/test_tenancy.py`, which also walks every table in the schema.

One more policy per new table, checked by the schema walk in `tests/test_tenancy.py`, and a migration that
cannot land without it.

## 5. Self-Check

**Question:** The app connects with no tenant set. How many rows does it see?

**Answer:** None.

**Question:** Why use row level security when the code filters by tenant too?

**Answer:** A code bug could forget a filter. The database refuses the rows anyway.

### Try next

Pick a learner issue. Write the test that fails first, then fix it.

- [Every open learner issue](https://github.com/learnwithparam/enterprise-agentic-architecture/issues?q=is%3Aopen+label%3Aassignment)

### New words

- **row level security**: A database rule that shows each user only the rows they own.
- **RLS policy**: The rule that says which rows a role may read or write.
- **tenant**: One client company whose data is kept apart from the others.
- **migration**: A saved change to the database layout.

**Next:** [Retrieve behind a facet gate](../retrieve-behind-a-facet-gate/)

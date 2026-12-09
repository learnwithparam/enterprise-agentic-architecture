---
title: Walkthrough
description: Start here. The problem a medical information team has, what the platform does about it, and how to run and break it
---

# Walkthrough

## 1. Hook & Goal

**The app:** A medical information platform for a drugs company. Doctors ask it questions, and AI agents answer from approved content.

**The problem:** A doctor asks a drugs company a question. Can this medicine be used in pregnancy? What is the dose for a child? Is it safe with another drug? Three things can go wrong, and each one is a regulatory event.

- **A wrong or invented answer.** A sentence nobody approved reaches a doctor.
- **A missed safety report.** The question mentions a side effect, and nobody files it with pharmacovigilance.
- **A leak.** One client's content, or one doctor's history, shows up in another client's reply.

An agent that writes the reply makes all three easy. So the platform never lets a model write what a doctor reads.

The model picks approved content blocks and states facts. A table of rules decides where the case goes. Code checks every sentence against a block.

**Your goal:** run the platform on your laptop and watch it send each of twenty inquiries to one of six places. Then break one rule to see which test guards it.

## 2. Picture & Mental Model

This is a platform for many clients. It answers doctors' inquiries. It sends every case to one of six places.

| Route | Meaning |
|---|---|
| `send` | Cleared for an automatic reply |
| `review` | A medical reviewer reads the draft first |
| `offlabel` | The question is outside the approved use |
| `pv` | A possible side effect goes to pharmacovigilance |
| `decline` | Nothing can be said |
| `specialist` | A person with the right expertise takes it |

Around that sit a policy kernel and a model router. There is also an audit ledger that cannot be rewritten. Reviewers get a console.

An eval gate decides whether a new prompt may ship. The first tenant is Quillon Biopharma. The second is Marlowe Therapeutics.

One inquiry passes three small agents. Then code decides.

```mermaid
flowchart LR
  q(["Inquiry"]) --> safety["Safety agent<br/>side effect mentioned?"]
  safety --> triage["Triage agent<br/>product, country, topics"]
  triage --> assembler["Assembler agent<br/>picks approved block ids"]
  assembler --> ground["Grounding check<br/>every sentence traced to a block"]
  ground --> rules{"Routing table<br/>safety rows first"}
  rules -->|cleared| send["send"]
  rules -->|any doubt| review["review"]
  rules -->|side effect| pv["pv"]
  rules -->|outside label| other["offlabel, decline, specialist"]
```

> **Shows:** one inquiry passing the safety, triage and assembler agents, then the grounding check and the routing table.

Something that is not a model limits every step.

```mermaid
sequenceDiagram
  participant D as Doctor
  participant A as Agents
  participant K as Policy kernel
  participant DB as Postgres (row-level security)
  participant L as Ledger
  D->>A: inquiry
  A->>K: may this agent call this tool for this tenant?
  K-->>A: allow or deny, with the reason
  A->>DB: search approved blocks (only this tenant's rows)
  DB-->>A: blocks
  A->>L: append what was decided and why
  A-->>D: reply, or a reviewer's approved draft
```

> **Shows:** a doctor's inquiry, the agents, the policy kernel, the database and the ledger, in the order they talk.

| Piece | What it shows |
|---|---|
| Tenants | The database separates them. Every table forces row-level security on a tenant id, and a test walks every table to prove it. |
| Long waits | A case waiting for a reviewer is a Temporal workflow that survives a restart. |
| Rules | They only tighten. A guardian agent can switch a country's automatic replies off when reviewers reject too many drafts. Only a person can switch them on. |
| Prompt changes | A prompt change is a release. The eval gate scores every inquiry on the new prompt and refuses the release if routing, grounding or safety gets worse. |

Read [the architecture walkthrough](./architecture-walkthrough.md) for the full tour. It follows one doctor at a time.

## 3. Hands-On Steps

Replay needs no key. Every model answer is a committed recording.

### Step 1: Start the platform

```bash
make up          # Floci (local AWS), Postgres, Temporal and Valkey, then every resource
```

**Expect:** Floci, Postgres, Temporal and Valkey start, then every resource is created.

**Fix if stuck:** [Floci support](./floci-support.md) lists every limit of the emulator.

### Step 2: Run the whole gate

```bash
make check       # tests, evals, mutants, prose, web build, mermaid, CSP
```

**Expect:** `make check` ends with no failures.

**Fix if stuck:** the freshness test names the stale inquiries after a prompt change. Run `make record` as in step 4.

### Step 3: Open the console

```bash
make serve       # console on http://localhost:8765
```

**Expect:** the console lists the twenty inquiries with their routes.

**Fix if stuck:** run `make up` again, then `make serve`.

### Step 4: Record again (optional)

To record again, you need an `ANTHROPIC_API_KEY`.

```bash
make record      # calls claude-haiku-5-5 for every inquiry, about two cents
```

**Expect:** recording rewrites `evidence/live.json`. A test compares it with the request each inquiry would make now. So an edit to a prompt names the inquiries it changed.

**Fix if stuck:** replay hides nothing, but it proves only what was recorded. After a prompt change, run `make record` or the freshness test names the stale inquiries.

### Step 5: Break one rule on purpose

Remove a row-level security policy or a routing row and run the tests. That is how you learn which test guards which rule.

**Expect:** the named test fails.

**Fix if stuck:** put the policy or the row back, then run the tests again. When anything is unclear the case goes to `review`, never to `send`.

## 4. Code Pointer

- `docs/architecture-walkthrough.md`: the full tour, one doctor at a time.
- `docs/adr/`: the decisions behind the platform.
- `docs/floci-support.md`: every limit of the emulator.
- `evidence/live.json`: the recordings that replay uses.

## 5. Self-Check

**Question:** Why does the platform never let a model write what a doctor reads?

**Answer:** A wrong or invented answer, a missed safety report and a leak are each a regulatory event. The model picks approved content blocks, and code checks every sentence against a block.

**Question:** Where does a case go when anything is unclear?

**Answer:** It goes to `review`, never to `send`.

**Question:** What keeps operator detail away from a doctor?

**Answer:** Model names, spend and stack traces stay inside and never reach a doctor.

**Next:** Each lab teaches one idea with a test you can break. Start with [route inquiries with a routing table](../labs/route-inquiries-with-a-routing-table/README.md), [isolate tenants with row-level security](../labs/isolate-tenants-with-row-level-security/README.md) and [ground replies with approved blocks](../labs/ground-replies-with-approved-blocks/README.md). The full list is in the [lab index](../labs/README.md). The decisions are in `docs/adr/`. [The case study](./case-study.md) says what was built, what was left out and why.

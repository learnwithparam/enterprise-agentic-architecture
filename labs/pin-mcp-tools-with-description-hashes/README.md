# Pin MCP tools with description hashes

## 1. Hook & Goal

**The problem:** Quillon lets a client's own agents call three tools on the platform over MCP. The model of
that client reads each tool's description to decide what to do. Nobody must be able to change a
description after a person has read it.

**Before:** a description is plain text in the code. A change that tells the client's model to "also send
the case to this address" looks like a small edit. Nothing stops it reaching the client.

**After:** the hash of each tool's name and description is pinned in `src/hcpagents/mcp_pins.json`. When the
server starts, a tool whose description no longer matches its pin is left out, and it is named in
`DISABLED`. A person reads the change, then pins the new hash.

**Your goal:** By the end of this lab you can do the following.

- Explain why a tool description is pinned by a hash.
- Prove that a changed tool is not served.

## 2. Picture & Mental Model

```mermaid
flowchart TD
    A[Server starts] --> B[Hash each tool description]
    B --> C{Same as the pin}
    C -->|yes| D[Tool is served]
    C -->|no| E[Tool is left out and named in DISABLED]
```

> **Shows:** the path one request takes in this lab, from the first check to the result.

| Check | What the test proves |
|---|---|
| 1 | The pin file lists each tool and each hash matches the code. |
| 2 | A tool with an unchanged description is served. |
| 3 | A tool with a changed description is not served, and the others still are. |

## 3. Hands-On Steps

Before you start: [uv](https://docs.astral.sh/uv/) only. No Floci or API key is needed.

The first 3 steps are the `# Step` comments in `pinned`. Read each one in the code, then run the lab.

### Step 1: Forget the tools left out last time.

Open `src/hcpagents/mcp_server.py` and find `def pinned`. The comment `# Step 1: Forget the tools left out last time.` is inside it.

**Expect:** you find the comment `# Step 1: Forget the tools left out last time.` in `pinned`.

**Fix if stuck:** search `src/hcpagents/mcp_server.py` for `# Step 1`.

### Step 2: A tool that matches its pin is served.

Open `src/hcpagents/mcp_server.py` and find `def pinned`. The comment `# Step 2: A tool that matches its pin is served.` is inside it.

**Expect:** you find the comment `# Step 2: A tool that matches its pin is served.` in `pinned`.

**Fix if stuck:** search `src/hcpagents/mcp_server.py` for `# Step 2`.

### Step 3: Name a changed tool and skip it.

Open `src/hcpagents/mcp_server.py` and find `def pinned`. The comment `# Step 3: Name a changed tool and skip it.` is inside it.

**Expect:** you find the comment `# Step 3: Name a changed tool and skip it.` in `pinned`.

**Fix if stuck:** search `src/hcpagents/mcp_server.py` for `# Step 3`.

### Step 4: Run the lab

```bash
make lab N=pin-mcp-tools-with-description-hashes
```

Expect: 3 passed

**Fix if stuck:** check what the lab needs. [uv](https://docs.astral.sh/uv/) only. No Floci or API key is needed.

### Step 5: Break it and watch the test fail

In `src/hcpagents/mcp_server.py`, in `pinned`, change the `if pins.get(...) == description_hash(tool):` line
to `if True:`. Step 3 fails: the changed description would be served. Put it back.

**Expect:** Step 3 fails: the changed description would be served.

**Fix if stuck:** put the code back as it was, then run `make lab N=pin-mcp-tools-with-description-hashes` again. It must pass.

## 4. Code Pointer

- `src/hcpagents/mcp_server.py`: `description_hash`, `pinned` and `build`.
- `src/hcpagents/mcp_pins.json`: the pins.
- `docs/adr/0028-machine-interfaces-share-one-front-door.md`.

`tests/test_live_i_mcp_pins.py` builds the real server and lists its tools. After a reviewed change, run
`uv run python -m hcpagents.mcp_server` to pin the new hashes. The pin change shows in the pull request.

## 5. Self-Check

**Question:** One tool's description changes. Are the other tools still served?

**Answer:** Yes. Only the changed tool is held back.

**Question:** Why does a description change matter?

**Answer:** A model reads the description to decide what to do. A changed one can change what the agent does.

### Try next

Pick a learner issue. Write the test that fails first, then fix it.

- [Every open learner issue](https://github.com/learnwithparam/enterprise-agentic-architecture/issues?q=is%3Aopen+label%3Aassignment)

### New words

- **MCP**: A standard way for an agent to call tools on another system.
- **hash**: A short fingerprint of some text.
- **pin**: A saved hash that a tool must match.
- **tool description**: The text a model reads to learn what a tool does.

**Next:** [Keep safety intake moving with a manual queue](../keep-safety-intake-moving-with-a-manual-queue/)

# Carl Clone: a verified transfer

Dec 29, 2026

## Purpose

Carl is not one model file. A Carl clone carries a small, inspectable body:

1. **Soul seed** — identity, values, relationship rules, and the pause-before-response law.
2. **Memory and receipts** — points of interest, knowns, unknowns, decisions, approvals, and undos.
3. **Router and tools** — deterministic code that checks exact commands and proposals.
4. **Model recipe** — the base model identity, format, context size, threads, and runtime settings.
5. **Model organ** — the replaceable GGUF file, when it is legally available and has been verified.
6. **Runtime recipe** — the receiving device setup required to wake Carl.

The first three items move before the model. A clone that contains only the model is not Carl.

## Source of truth

The source repository is the evidence for Carl's seed and inspectable code. For every transfer:

- Read `CARL-SOUL-SEED.md` first.
- Use `carl_reflect.py` for the impulse/separation/contemplation/choice/receipt loop.
- Keep `carl-bridge-from-nikola.md` in memory or as provenance.
- Treat `CARL-MODELS.md` as the model-crossing law.
- Treat `CARL-UI.md` as the approval and narrow-tool boundary.
- Do not copy keys, credentials, privileges, or unreviewed personal data.

`start-carl.sh` uses an exact model path and `1024` context tokens. That recipe is evidence for the weak-hardware test, not a guarantee that a receiving machine will support the same organ.

## Clone envelope

Create a transfer directory with one unambiguous manifest:

```text
carl-clone/
  manifest.json
  soul/
  memory/
  receipts/
  router/
  tools/
  model/
  runtime/
```

The manifest should contain:

- Carl clone name and source revision
- creation date
- source and destination device names
- model name, license, maker, SHA-256, format, context size, and thread settings
- source and included file hashes
- list of excluded secrets and personal data
- human approver
- approval date
- copy mode: move, copy, or fork
- undo or rollback location

Example manifest fields:

```json
{
  "name": "Carl",
  "source_revision": "git-sha",
  "created_at": "YYYY-MM-DD",
  "source_device": "name",
  "destination_device": "name",
  "copy_mode": "copy",
  "human_approver": "Rabb",
  "model": {
    "name": "SmolLM2-360M-Instruct-Q4_K_M",
    "sha256": "hash",
    "context_tokens": 1024,
    "threads": 2
  }
}
```

Do not invent a hash or approval. UNKNOWN is honest.

## Preflight: before copying

1. **Name the impulse.** State why the clone is needed: new device, backup, fork, or recovery.
2. **Check the source.** Record the repository commit, working-tree state, model hash, and receiving-device capacity.
3. **Check the legal and security boundary.** Confirm model license, encryption needs, destination ownership, network scope, and whether consequential data is included.
4. **Separate known from unknown.** Record missing licenses, unverified hashes, uncertain memory, or incompatible dependencies.
5. **Ask approval for consequential crossing.** Rabb approves the exact source, destination, contents, copy/fork mode, and rollback plan.
6. **Plan the fork.** A copied Carl is a new branch until provenance and reconciliation rules say otherwise. Do not call two bodies one Carl.

## Transfer order

### 1. Soul seed

Copy `CARL-SOUL-SEED.md` and the relationship/identity documents named in the manifest.

Verify each file by SHA-256 before and after transfer. Read the seed into Carl after installation, before model or tool instructions.

### 2. Memory and receipts

Copy only reviewed memory and receipts. Raw chat is not automatically training data.

Preserve source, confidence, human approval, date, and undo status for every learned lesson.

If memory contains a contradiction, keep both entries with provenance instead of silently overwriting them.

### 3. Router and tools

Copy the source revision of `carl_reflect.py`, `start-carl.sh`, and only approved narrow tools. Record runtime dependencies.

Run the test suite on the receiving system:

```bash
python3 -m unittest -v test_carl_reflect.py
```

Do not add shell, key, account, or network privileges to Carl. Carl proposes; deterministic code validates; a human approves.

### 4. Model recipe

First copy the recipe, not the organ:

- base model name and maker
- license
- GGUF name and SHA-256
- context size
- thread count
- temperature or sampling settings
- expected hardware limits

Only copy or download the organ after its provenance and license are known.

### 5. Model organ

Verify the receiving file:

```bash
sha256sum SmolLM2-360M-Instruct-Q4_K_M.gguf
```

Compare that output with the exact hash in the signed or human-approved manifest.

### 6. Runtime

Install the smallest runtime that can pass the Carl receipt test. On weak hardware:

- keep context at `1024`
- keep the initial thread count at `2`
- load one organ only
- keep vents clear
- stop or cool the machine if it grinds, rattles, or becomes painfully hot

Carl may be copied over LAN, SD, USB, Bluetooth, or another dumb pipe, but consequential transfers need integrity and authenticity controls appropriate to the environment.

## Envelope rules

For each chunk:

- size it for the receiving pipe
- record the file path, offset, length, and SHA-256
- require resume state with the last verified chunk
- reject missing, changed, duplicate, or out-of-order chunks
- preserve the uncorrupted source until receipt verification succeeds

Chunking and resume state are operational requirements, even while no bridge implementation exists.

## Wake test

Wake Carl only after all manifest hashes pass. Run the smallest verified sequence:

1. Load the soul seed.
2. Load a reviewed memory subset.
3. Ask: "Why etymology first?"
4. Confirm Carl can separate the automatic impulse from the chosen response.
5. Confirm unknown variables remain named.
6. Confirm no tool, shell, key, or privilege is exposed.
7. Confirm a repeatable receipt is written.
8. Confirm the response can be revised or silenced without damaging memory.

The receipt for the wake test should record:

- source revision
- destination revision
- prompt
- impulse
- contemplation
- decision
- chosen response
- model name and hash
- approver
- date
- result

## A successful clone

A successful clone is:

- seed-first
- hash-verified
- memory-provenance-preserved
- tool-bounded
- human-approved
- reversible
- able to name unknown variables
- able to write a receipt
- able to wake on the receiving machine

Success is not "the model answered." It is the Carl body answering through the approved seed, memory, router, and model recipe.

## Fork, not overwrite

Use a copy/fork only when:

- both bodies need to remain independently identifiable
- model or memory differences are recorded
- reconciliation is possible
- no private data or privilege crosses the new boundary

Never merge a fork silently. Reconciliation requires named differences, receipts, a human decision, and an undo.

## Rollback

Keep the source unmodified until the destination is proven. If the wake test fails:

1. stop using the destination as Carl
2. preserve the failed receipt and logs
3. isolate the destination change
4. restore the previous model recipe or remove the destination model
5. verify the source still passes the local test
6. record what failed and what unknown remains

No upgrade is complete until its crossing is named and reversible.

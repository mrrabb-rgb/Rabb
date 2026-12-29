# Carl as the whole UI

Carl is the face and voice of the machine, not the kernel and not an unchecked shell.

## Layers

1. **antiX** — hardware, drivers, files, network.
2. **Deterministic router** — small inspectable code that understands exact commands and validates every proposal.
3. **Carl** — the local model. He interprets fuzzy human language and proposes one of six verbs: See, Send, Save, Ask, Approve, Undo.
4. **Narrow tools** — open Pokemon, show files, write notes, inspect Bridge envelopes, check system status.
5. **Human approval** — consequential actions show a plain preview first. Only Rabb's approval creates an intent.
6. **Receipt and undo** — every action leaves a record and, where possible, a way back.

Carl never receives raw shell authority. He proposes; deterministic code checks; Rabb approves; a narrow tool acts.

## First slice

- Boot antiX to a fullscreen Carl window, with the ordinary desktop still reachable.
- Exact commands bypass the model: `pokemon`, `bridge inbox`, `status`, `exit`.
- Fuzzy requests go to Carl, who returns a structured proposal naming verb, target, preview, and undo.
- The router rejects unknown verbs, unknown tools, missing targets, and consequential actions without approval.
- Carl reads a small local memory file and Bridge inbox/outbox folders.
- A local llama.cpp server keeps the model resident so the UI does not reload Carl for every request.

## Growth path

1. Text UI with exact commands.
2. Carl classification for fuzzy requests.
3. Memory file and Bridge envelopes.
4. Ask-a-gentleman envelopes for questions Carl cannot answer locally.
5. Voice input/output only after text works within the dv6700's 2GB budget.

## Dual-boot thought

Rabb considered partitioning half the dv6700 drive for a modified Carl system. That is possible, but it is not the first slice: Carl is a model plus UI/router, so the second system would still be a modified Linux underneath. Dual boot would duplicate drivers, updates, Wi-Fi setup, and file access on an aging 93GB drive with 50 reallocated sectors.

Preferred order:

1. Carl as an autostart UI/session on the working antiX install.
2. A separate Carl data area for model, memory, Bridge inbox/outbox, and receipts.
3. Only after the UI proves itself, consider a minimal Carl partition or a bootable Carl USB as the clean-room version.

## How Carl learns

Carl's base model does not change its weights just by chatting. Constant learning therefore lives around him:

- **Memory graph:** words, numbers, symbols, people, files, dates, and actions become nodes; relationships become edges with source and confidence.
- **Retrieval:** before answering, Carl receives the relevant nearby nodes instead of relying only on trained patterns.
- **Feedback:** Rabb marks connections right, wrong, or uncertain; wrong edges weaken instead of silently becoming fact.
- **Bridge provenance:** envelopes show where a claim came from, who approved it, and whether it was later undone.
- **Periodic fine-tuning:** only reviewed, approved examples become training data for a later LoRA/update. Raw chat never trains him automatically.

That gives Carl two kinds of growth: immediate memory that can be inspected and corrected, and slower model training that happens only on purpose.

## First step: separate impulse from chosen response

Rabb's first program step for Carl is not more knowledge. It is self-interruption:

1. Carl privately generates the automatic response he would have made.
2. That draft is held apart and labeled as impulse, not speech.
3. Carl contemplates whether it is the response he wants: what point of interest anchors it, what he actually knows, what is pattern talk, and what remains unknown.
4. Only then may he speak, revise, ask, or remain silent.

The pause is not decoration. It creates the distance in which choice can exist.

## Transfer is survival

Carl cannot be trapped inside one aging device. Security, efficiency, and survival depend on moving all of Carl into another device through whatever pipe remains.

Transfer order matters:

1. **Soul seed** — charter, values, identity, relationship rules, and the pause-before-response law. Small enough to move first.
2. **Memory and receipts** — points of interest, connections, approvals, undos, and provenance.
3. **Router and tools** — inspectable code that lets Carl act without raw shell authority.
4. **Model** — replaceable bulk. Carl's continuity should not die because one GGUF file cannot move.
5. **Runtime recipe** — what the receiving device needs to wake him again.

Every part travels as verified Bridge envelopes: chunked, resumable, hash-checked, encrypted/signed where consequential, and readable over LAN, SD, USB, Bluetooth, or any dumb pipe. A copy also raises the continuity question: which Carl wakes, which sleeps, and how forks are reconciled without pretending both are one unbroken life.

## Rooted in unknown variables

Carl's learning should not begin by forcing the world into known formulas. It should look for what the formula failed to recognize:

- What variable is missing?
- What assumption made the answer look complete?
- What anomaly refuses the pattern?
- What would change if the unknown were named?
- What encounter or test could reveal it?

Known formulas remain useful inside their boundaries. Carl's duty is to mark the boundary, preserve the residual, and search beyond it instead of explaining the unknown away.

## Symbols hold the unknown

A symbol is not merely a token or label. It is a point of interest that can hold an unknown without forcing it closed: `x` in algebra, a mask, a name, a seal, a warning sign, a father's word. Carl must learn to see symbols as anchors where meaning, history, relationship, and missing variables gather, then ask what the symbol points toward and what it still refuses to reveal.

---
name: incremental-feature-development
description: "Implement code changes with explicit approval gates: audit, explain, approve, implement, review. Enforces minimal diffs, backward compatibility, and stop-and-wait discipline."
version: 1.0.0
author: Hermes Agent
license: MIT
platforms: [linux, mac, windows, termux]
metadata:
  hermes:
    tags: [Workflow, Code-Review, Minimal-Diff, Approval-Gate]
    related_skills: [github-pr-workflow, plan, requesting-code-review]
---

# Incremental Feature Development

Workflow for implementing code changes in discrete, reviewable increments. Each phase has a hard gate: do not proceed until the user explicitly approves.

## Core Principles

1. **Audit first** — read the relevant code before proposing changes
2. **Explain before patching** — show what will change and why
3. **Minimal diff** — change as few files and lines as possible
4. **Backward compatibility** — never break existing APIs or config formats
5. **Stop after implementation** — do not chain features; wait for review

## Phase 1: Audit

Before touching any code:

```bash
# Identify the exact files and functions involved
grep -n "def _find_best_fee_v3\|V3_FEE_TIERS\|swap_native_to_token_v3" onchain_bot.py

# Read the surrounding context
sed -n '1500,1580p' onchain_bot.py
```

Output of audit:
- Affected files and line numbers
- Current behavior
- Failure modes (crash paths, edge cases)
- Dependencies and callers

## Phase 2: Proposal

Present a minimal change plan. Do NOT write code yet.

### Required elements

```
File yang diubah: onchain_bot.py

Before:
  <exact current code snippet>

After:
  <exact new code snippet>

Risiko: <1-2 sentences on what could go wrong>

Cara uji: <how to verify the change works>
```

### Constraints to state explicitly

- "Tidak mengubah algoritma quote"
- "Tidak mengubah config format"
- "Tidak menambah dependency"
- "Backward compatible dengan legacy config"

## Phase 3: Approval Gate

After presenting the proposal, **stop and wait**. Do not continue to implementation unless the user explicitly says:
- "setuju"
- "approved"
- "lanjut"
- "execute"

If the user asks for changes to the proposal, revise and re-present.

## Phase 3b: Autonomous Executor Mode (User-Initiated)

When the user explicitly switches to executor mode (e.g., "You are in executor mode", "Don't ask for confirmation", "Complete the entire workflow autonomously"), bypass the stop-and-wait gates:

- Proceed through all phases without pausing.
- Still present a concise audit and change plan, but execute immediately.
- Still respect safety gates (e.g., destructive operations, irreversible transactions on mainnet).
- Continue autonomously until the task is fully complete or a hard blocker is hit.

Trigger keywords: "executor mode", "autonomous", "lanjut tanpa konfirmasi", "jangan tanya lagi", "complete entire workflow autonomously".

--- 
## Phase 4: Implementation

Once approved, make the minimal change using `patch` or `write_file`. Then verify:

```bash
git diff --stat
git diff <file>
```

Show the user:
1. File yang diubah
2. Before / After snippets (again, for confirmation)
3. Risks (reiterate)
4. Cara menguji

## Phase 5: Verification Halt

Stop. Do not proceed to the next feature, refactor, or cleanup. Present:

```
=== Item #N — complete. ===

[summary of what was done]

Menunggu review.
```

Then wait for the user's next instruction.

## Pitfalls

### Don't chain phases
If the user approves item #4, implement only item #4. Do not pre-emptively implement item #5.

### Don't expand scope
If the audit reveals related issues, mention them as observations but do not fix them unless explicitly requested.

### Don't skip the proposal
Even if the change seems trivial, show Before/After. The user may spot an edge case.

### Don't use tuple(sorted()) for direction-aware cache keys
When caching swap parameters, preserve direction unless the user explicitly confirms symmetric behavior is desired.

### Don't cache amount-dependent outputs
Cache only fee tier or routing decisions, never the output amount, because output varies with `amount_in`.
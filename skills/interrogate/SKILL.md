---
name: interrogate
description: Use for "interrogate", "adversarial review", "multi-model review", "challenge this", "stress test this code", "find blind spots", or "tear this apart". Adversaries try to break a change or design, and only findings proven by a run survive.
---
# Interrogate

Adversaries try to break a change or a design. A finding survives only when a run proves it. Report the findings. Do not apply fixes.

## Frame

The scope is what the user names. Otherwise it is the branch diff from its merge base with the base branch, through the working tree. Restate the user's goal and intent in plain words from the user's message, the commits, and the PR description. Ask the user when the intent is unclear.

## Fan out

Spawn 2 to 3 independent adversaries in parallel so each challenges the change without seeing the others' work:

- In Antigravity, call `invoke_subagent` with `TypeName: "self"` and give each adversary its own isolated scratch copy, branch, or worktree so they cannot collide (copy uncommitted scope changes into each copy first).
- Note that `invoke_subagent` picks tiers (`inherit`, `pro`, `flash`) rather than distinct model vendor slugs. If true cross-vendor diversity is needed, run inside an explicit `/swarm` session with distinct models, and state honestly which models or tiers ran.
- Give each adversary the scope, the intent, and this brief verbatim:

> Break this change. Prove each finding with a run against the real code, such as a failing test, a repro script, or command output that shows the wrong behavior. For a design or plan, run a prototype or probe the current tree. Keep repros in your own worktree. Report each finding with a title, the exact command, the output it printed, and the output the intent requires. Leave out anything you did not run. That covers style, naming, structure, and risks that need a future change to matter. No findings is a valid result.

If an adversary produces no output, proceed with the remaining ones and note the dropout.

## Verify

Re-run each reported finding's command yourself against the real code. Keep a finding when the output reproduces the failure and the failure breaks the intent. Drop unproven, style-only, or speculative findings. Merge findings that share a root cause. Keep every verified finding across all adversaries.

## Output

- **Intent**: the restatement.
- **Models/tiers run**: what actually ran (note if same-vendor tiers ran instead of distinct vendors).
- **Findings**: for each verified finding, the command, its output, how it breaks the intent, and the adversaries that found it. Say "no verified findings" when none survive.
- **Dropped**: for each adversary, the count of dropped findings and why.
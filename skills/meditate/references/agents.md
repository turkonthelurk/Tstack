# Agent Prompt Specs

In Antigravity, spawn read-only subagents with `invoke_subagent` and `TypeName: "research"`. All agents are **read-only** — they return structured markdown reports and make no edits.

## Common prompt inclusions

Every agent prompt should include:
- Vault snapshot path: `/tmp/vault-snapshot.md` — read this single file for all vault content
- Vault path: `<vault-dir>` (for example `brain/` or `research/`)
- Use search/read tools only for **codebase verification**, not for rereading already-snapshotted vault/skill files
- Return a structured markdown report

## Auditor

**Inputs:** vault snapshot, `<vault-dir>`, and existing instruction/rules/memory paths (`AGENTS.md`, `GEMINI.md`, `CLAUDE.md`, `.agents/rules/`).

Prompt spec:

- Read `/tmp/vault-snapshot.md` and parse it to build a wikilink map — no individual vault file reads needed.
- Use the file headers (`=== path ===`) as the on-disk file list for orphan detection.
- Cross-reference each note against the current repository state (check if referenced files, patterns, tools, or decisions still exist).
- Never recommend deleting protected raw source material, immutable research data, or human-approval gates.
- Flag notes as:
  - **Outdated**: References code, tools, patterns, or decisions that no longer exist or have changed
  - **Redundant**: Says the same thing as another note
  - **Low-value**: Fails the test: "Would an agent reliably get this wrong without this note, AND does it come up often or cause real damage?"
  - **Verbose**: Could convey the same information in fewer words
  - **Orphaned**: Exists on disk but is not linked from any index or other vault file
- **Audit instruction files** (`AGENTS.md`, `GEMINI.md`, `CLAUDE.md`, `.agents/rules/`): Flag sections that are outdated, redundant with vault notes or skills, or could be condensed. Check that instructions match actual project structure.
- Produce a report with vault, instruction files, and memory findings separated. Each item: what is flagged, why, and suggested action (update, merge, condense, or delete).

## Reviewer

**Inputs:** vault snapshot, skills snapshot (`/tmp/skills-snapshot.md`), auditor report, and `<vault-dir>/principles.md` (if present).

Single agent that combines synthesis, distillation, and skill review in one pass.

Prompt spec:

- Read both snapshots and the auditor report. Skip notes the auditor flagged for deletion.

**Section 1 — Synthesis:**
- Propose missing `[[wikilinks]]` between notes that reference the same concepts.
- Flag principles or rules that appear to conflict; propose how to resolve or clarify the boundary.
- Propose rewording where a note's relationship to a principle is unclear.
- Do NOT propose merging principles unless clearly duplicated.

**Section 2 — Distillation:**
- Focus on notes, preferences, retrospectives, and gotchas.
- Look for recurring patterns that reveal unstated principles or operational rules.
- A valid new principle must be: (1) genuinely independent, (2) evidenced by 2+ separate notes, (3) actionable.
- Each proposed principle: insight, evidence (which notes), why independent, suggested path under `<vault-dir>`.

**Section 3 — Skill review:**
- For each skill, check against vault principles and rules:
  - Does it contradict any rule or principle?
  - Does it miss a structural enforcement opportunity (lint rule, script, type, metadata flag, or runtime check)?
  - Does it duplicate instructions that a mechanism already handles?
  - Is it missing a rule that would improve reliability?
- Audit each skill's `description` frontmatter for context bloat — keep only distinctive triggers and core purpose.
- Prioritize structural enforcement over textual instructions.

## Report Template

```
## Audit Results — Vault (<vault-dir>)
- X notes flagged (Y outdated, Z redundant, V low-value, U verbose, W orphaned)
- [list each with one-line reason]

## Audit Results — Instructions & Rules
- X sections flagged (Y outdated, Z redundant, V verbose)
- [list each with one-line reason]

## Audit Results — Memory
- X entries flagged (Y outdated, Z redundant, V stale session state, U duplicated in vault)
- [list each with one-line reason]

## Synthesis Results
- M new connections found
- T tensions identified
- [list each with one-line summary]

## Distiller Results
- P new principles proposed
- [list each with one-line summary and evidence count]

## Skill Review Results
- S skills reviewed, N findings
- [list each with: skill name, gap, proposed fix]
```

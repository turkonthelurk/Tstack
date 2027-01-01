---
name: meditate
description: Audit and evolve a Markdown or Obsidian notes vault (such as brain/ or research/) — prune outdated content, discover cross-cutting principles, and review skills for structural enforcement opportunities. Triggers on "meditate", "audit the brain", "audit the vault", "prune notes", "review skills", or "consolidate notes".
---
# Meditate

Audit a Markdown or Obsidian vault (such as `brain/`, `research/`, or whichever folder the user names), along with project instructions (`AGENTS.md`, `GEMINI.md`, `CLAUDE.md`) and `.agents/skills/`.

**Quality bar:** A note earns its place by being **high-signal** (an agent would reliably get this wrong without it), **high-frequency** (comes up in most sessions or most tasks of a type), or **high-impact** (getting it wrong causes significant damage or wasted work). Everything else is noise. A lean, precise vault outperforms a comprehensive but bloated one.

## Process

Use `update_steps` to track progress through these steps.

### 1. Build snapshots

Pick the vault directory (`brain/`, `research/`, or the directory the user names). Then locate `<skill dir>` (where `meditate` is installed—for example `~/.gemini/config/skills/meditate`, `~/.gemini/config/plugins/Tstack/skills/meditate`, `.agents/skills/meditate`, or `~/.gemini/skills/meditate` in CLI/Remote) and build snapshots with `<skill dir>/scripts/snapshot.sh`:

```bash
sh "<skill dir>/scripts/snapshot.sh" <vault-dir> /tmp/vault-snapshot.md
sh "<skill dir>/scripts/snapshot.sh" .agents/skills/ /tmp/skills-snapshot.md
```

Files are delimited with `=== path/to/file.md ===` headers. Locate any existing instruction files (`AGENTS.md`, `GEMINI.md`, `CLAUDE.md`) and `.agents/rules/` files.

### 2. Auditor (blocking — its report feeds step 3)

Spawn one read-only subagent (`invoke_subagent` with `TypeName: "research"` in Antigravity). See `references/agents.md` § Auditor for the full prompt spec. Inputs: vault snapshot path, `<vault-dir>`, and paths to existing instruction/memory files (`AGENTS.md`, `GEMINI.md`, `CLAUDE.md`, `.agents/rules/`).

Audits notes and instructions for staleness, redundancy, low-value content, verbosity, and orphans. Returns a categorized report.

**Early-exit gate:** If the auditor finds fewer than 3 actionable items, skip step 3 and go directly to step 4.

### 3. Reviewer (after auditor completes)

Spawn one read-only subagent (`invoke_subagent` with `TypeName: "research"` in Antigravity). See `references/agents.md` § Reviewer for the full prompt spec. Inputs: vault snapshot, skills snapshot, auditor report, and `<vault-dir>/principles.md` (if present).

Combines three concerns in a single pass:
- **Synthesis**: Proposes missing `[[wikilinks]]`, flags tensions, suggests clarifications.
- **Distillation**: Identifies recurring patterns that reveal unstated principles. New principles must be (1) independent, (2) evidenced by 2+ notes, (3) actionable.
- **Skill review**: Cross-references skills against vault principles/rules. Finds contradictions, missed structural enforcement, and redundant instructions. Audits `description` frontmatters for context bloat.

### 4. Review reports

Present the user with a consolidated summary. See `references/agents.md` § Report Template for the format. Respect any active approval boundaries or protected files (for example, ask before deleting research drafts or source records).

### 5. Route skill-specific learnings

Check all reports for findings that belong in skill files rather than the vault. Update the skill's `SKILL.md` or `references/` directly (or confirm first if the vault/repo restricts edits). Read the skill first to avoid duplication.

### 6. Apply approved changes

- **Outdated notes**: Update or delete
- **Redundant notes**: Merge into the stronger note, delete the weaker
- **Low-value notes**: Delete (only when not protected source material)
- **Verbose notes**: Condense in place
- **New connections**: Add `[[wikilinks]]`
- **Tensions**: Reword to clarify boundaries
- **New principles**: Only from the distillation section, only if genuinely independent. Update `<vault-dir>/principles.md` if the vault uses one.
- **Merge principles**: Merge narrower principles that are subsets of broader ones.
- **Bloated skill descriptions**: Tighten frontmatter descriptions to distinctive triggers and core purpose.
- **Instruction file issues**: Rewrite or delete redundant lines in `AGENTS.md`, `GEMINI.md`, or `CLAUDE.md`.

### 7. Housekeep

Update `<vault-dir>/index.md` (if present) for any files added or removed.

## Summary

```
## Meditate Summary
- Pruned: [N notes deleted, M condensed, K merged]
- Extracted: [N new principles, with one-line + evidence count each]
- Skill review: [N findings, M applied]
- Housekeep: [index/files updated]
```
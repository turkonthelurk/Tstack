---
name: ruminate
description: Mine past Antigravity, Claude Code, and Codex conversations for uncaptured patterns, corrections, and knowledge. Cross-references with an existing notes vault (such as brain/ or research/) or project instructions. Triggers on "ruminate", "mine my history", "what have I been working on", "review past sessions", or "extract learnings".
---
# Ruminate

Mine conversation history for durable knowledge that was never captured. Complements `reflect` (current session) and `meditate` (vault audit) by looking across past conversations.

## Process

Use `update_steps` to track progress through these steps.

### 1. Read the existing vault (if any)

Pick the notes folder (`brain/`, `research/`, or the folder the user names). If one exists, locate the installed `meditate` skill directory (for example `~/.gemini/config/skills/meditate`, `~/.gemini/config/plugins/Tstack/skills/meditate`, `.agents/skills/meditate`, or `~/.gemini/skills/meditate` in CLI/Remote) and build a snapshot with `<meditate skill dir>/scripts/snapshot.sh`:

```bash
sh "<meditate skill dir>/scripts/snapshot.sh" <vault-dir> /tmp/vault-snapshot-ruminate.md
```

Pass the snapshot path to each analysis subagent. If no notes vault exists, note existing `AGENTS.md` / `.agents/skills/` rules instead and route findings there.

### 2. Locate conversations

Check whichever conversation roots exist for the active project:

1. **Antigravity:** `~/.gemini/antigravity/brain`, `~/.gemini/antigravity-cli/brain`, or `~/.gemini/jetski/brain` (contains `<conversation-id>/.system_generated/logs/transcript.jsonl`).
2. **Claude Code:** `~/.claude/projects/-<cwd-with-dashes-replacing-slashes>/`.
3. **Codex:** `~/.codex/sessions/`.

### 3. Extract conversations

Locate `<skill dir>` (where `ruminate` is installed—for example `~/.gemini/config/skills/ruminate`, `~/.gemini/config/plugins/Tstack/skills/ruminate`, `.agents/skills/ruminate`, or `~/.gemini/skills/ruminate` in CLI/Remote) and run `<skill dir>/scripts/extract-conversations.py` to parse JSONL logs into readable text and split into batches:

```bash
python3 "<skill dir>/scripts/extract-conversations.py" "$OUT_DIR" \
  --antigravity-dir "$HOME/.gemini/antigravity/brain" \
  --batches N
```

You can also pass `--claude-dir`, `--codex-dir`, `--cwd`, `--from`, and `--to`. Choose `N` at roughly 1 batch per 20 conversations (minimum 2, maximum 10).

### 4. Spawn analysis subagents

Spawn `N` parallel subagents with `invoke_subagent` (`TypeName: "self"`, instructed not to edit repo files — only to write their findings file to `$OUT_DIR/findings_N.md`).

Give each subagent:
- The batch manifest path (`$OUT_DIR/batches/batch_N.txt`)
- Its output path (`$OUT_DIR/findings_N.md`)
- Topics **already captured** in the vault/rules (from step 1) so it skips known knowledge
- Instructions to extract:
  - **User corrections**: times the user corrected approach, code, or understanding
  - **Recurring preferences**: things repeatedly requested or pushed back on
  - **Technical learnings**: codebase-specific gotchas and patterns discovered
  - **Workflow patterns**: how the user prefers to work
  - **Frustrations**: friction points, wasted effort, things that went wrong
  - **Skills wished for**: capabilities the user asked for repeatedly

### 5. Synthesize

Read all findings files, cross-reference against the vault/rules, and deduplicate across batches.

Filter aggressively by:
- **Frequency**: Came up across multiple conversations (discard one-offs unless factually wrong).
- **Factual accuracy**: Fixes something currently wrong in the vault or rules.
- **Impact**: Prevents repeated wasted effort in future sessions.

### 6. Present and apply

Present findings in a table with columns: finding, frequency/evidence (quote the user's words and source file), and proposed action.

Route skill-specific learnings to the relevant `SKILL.md` (read the skill first). Apply only changes the user approves. When writing to a notes vault, prefer updating existing notes over creating new ones, link related notes with `[[wikilinks]]`, and update `<vault-dir>/index.md` if present.

### 7. Clean up

Remove the temporary extraction folder (`rm -rf "$OUT_DIR"`).

## Guidelines

- **Discard noise aggressively.** Three high-signal findings beat nine noisy ones.
- **Quote the user.** Direct corrections carry the strongest signal.
- **Stay scoped.** Never read unrelated projects' private transcripts without being asked.
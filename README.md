# Tstack

29 Antigravity-native engineering, verification, Obsidian vault, and writing skills adapted from Lauren Tan's (`@poteto`) `pstack`, `noodle`, and `brainmaxxing`.

Every skill in this repo works out of the box in Antigravity with no Cursor or Codex leftovers. See [CHEATSHEET.md](CHEATSHEET.md) for a plain-English quick reference with copy-paste prompts.

## What was adapted for Antigravity

- Stripped Cursor, Codex, and Noodle-only metadata (`disable-model-invocation`, `paths`, `schedule`, `agents/openai.yaml`, and `.noodle/` references).
- Updated tool, skill-path, and transcript instructions to Antigravity conventions (`invoke_subagent`, `update_steps`, `.agents/skills/`, `~/.gemini/config/skills/`, and `<appDataDir>/brain/<conversation-id>/.system_generated/logs/transcript.jsonl`).
- Removed broken cross-references to uninstalled skills:
  - Inlined core type-safety rules into `typescript-best-practices` and blinding/structure rules into `no-prose`.
  - Made `interrogate` self-contained while keeping its verbatim adversary brief and rerun-to-prove rule.
- Generalized `meditate` and `ruminate` to work on any Markdown or Obsidian vault (such as `brain/` or `research/`).
- Upgraded `ruminate/scripts/extract-conversations.py` with `--antigravity-dir` support and hidden-directory traversal via `os.walk` so `.system_generated/logs/transcript.jsonl` files are discovered reliably.
- Preserved executable helper scripts (`statechart`, `log.sh`, `snapshot.sh`, and `extract-conversations.py`) and dropped `statechart`'s test corpus and Python bytecode caches.

## Install

### Option 1: Antigravity plugin

```bash
agy plugin install https://github.com/turkonthelurk/Tstack
```

### Option 2: Agent Skills CLI

```bash
npx skills add turkonthelurk/Tstack
```

### Option 3: Manual copy

Copy any skill folder from `skills/<name>/` into:

- **Project-local:** `<your-repo>/.agents/skills/<name>/`
- **Global (Desktop App, CLI, and IDE):** `~/.gemini/config/skills/<name>/` (or cross-tool `~/.agents/skills/<name>/`). Note: `~/.gemini/skills/` is read only by the Antigravity CLI locally (and by Remote Agents VMs)—the Desktop App ignores it.
- **Global without copying (Desktop App & CLI):** point `~/.gemini/config/skills.json` at your local `Tstack/skills` directory.

> Remote personal skills uploaded via **Plugins > Skills** apply only to Remote Agents sessions and do not sync down to local desktop projects.

## All 29 skills

### Everyday communication and catch-ups

| Skill | What it does |
| --- | --- |
| [`bro`](skills/bro/SKILL.md) | Restates the last reply in plain human language, with no jargon. Runs only when explicitly invoked (`/bro` or `"bro"`). |
| [`ketchup`](skills/ketchup/SKILL.md) | Plain-English catch-up on what changed since your last message, small visuals when helpful, and every decision waiting on you. |
| [`recall`](skills/recall/SKILL.md) | Rebuilds where you left off from recent chats, live repo state, and shared records. |

### Proving things actually work

| Skill | What it does |
| --- | --- |
| [`create-verification-skill`](skills/create-verification-skill/SKILL.md) | Generates a repo-local `verify-<app>` skill and behavior-level feature map. |
| [`maintain-verification-skill`](skills/maintain-verification-skill/SKILL.md) | Keeps a project's verification skill and feature map honest as the app changes. |
| [`create-formal-verification-skill`](skills/create-formal-verification-skill/SKILL.md) | Generates a project-local skill that formally checks hard invariants (races, retries, state machines, leak boundaries). |
| [`maintain-formal-verification-skill`](skills/maintain-formal-verification-skill/SKILL.md) | Updates formal verification checks after code changes and flags drift vs real bugs. |
| [`statechart`](skills/statechart/SKILL.md) | Checks a TLA+ model with TLC or a Lean 4 proof and draws it as Mermaid with shortest bug paths. |
| [`show-me-your-work`](skills/show-me-your-work/SKILL.md) | Append-only TSV decision trail (`scripts/log.sh`) for long-running or unattended work. |

### Understanding and remembering

| Skill | What it does |
| --- | --- |
| [`how`](skills/how/SKILL.md) | Explains how a subsystem works, where things live, and what can trip you up. |
| [`why`](skills/why/SKILL.md) | Answers why code was built a certain way from commit history and PR discussions. |
| [`teach`](skills/teach/SKILL.md) | Combines `how` and `why` into one clear, plain-English walkthrough. |
| [`reflect`](skills/reflect/SKILL.md) | Mines the active chat for durable lessons and proposes targeted edits to existing skills. |
| [`ruminate`](skills/ruminate/SKILL.md) | Mines past Antigravity, Claude Code, and Codex chats (`--antigravity-dir`) for uncaptured patterns and corrections. |
| [`meditate`](skills/meditate/SKILL.md) | Audits any Markdown or Obsidian notes vault, instruction files, and skills for staleness, missing links, and structural checks. |

### Sharpening ideas before you start

| Skill | What it does |
| --- | --- |
| [`reframe`](skills/reframe/SKILL.md) | Teaches ranked expert words and cross-field analogies from your files, then rewrites your description. |
| [`sharpen`](skills/sharpen/SKILL.md) | Makes a prompt deeper (not bigger) with pro methods and external verification before you run it. |

### Preventing and fixing bugs

| Skill | What it does |
| --- | --- |
| [`blast-radius`](skills/blast-radius/SKILL.md) | Finds what a change could break outside the diff and proves safety by running real code. |
| [`interrogate`](skills/interrogate/SKILL.md) | Parallel adversarial review where only findings proven by actually running code survive. |
| [`tdd`](skills/tdd/SKILL.md) | Writes a focused failing regression test first when a cheap local test path exists, then fixes the bug. |
| [`correct`](skills/correct/SKILL.md) | Turns repeated agent mistakes into architecture, types, lints, or tests, with docs last. |
| [`typescript-best-practices`](skills/typescript-best-practices/SKILL.md) | Type-safety rules and examples for `.ts` and `.tsx` files (no `as` casts, discriminated unions, boundary parsing). |
| [`ast-grep`](skills/ast-grep/SKILL.md) | Structural code search across TypeScript, JavaScript, Python, and other languages by code shape instead of plain text. |

### Writing, polish, and speed

| Skill | What it does |
| --- | --- |
| [`unslop`](skills/unslop/SKILL.md) | Cuts AI writing tells while keeping meaning and tone. |
| [`technical-writing`](skills/technical-writing/SKILL.md) | Layered standard for tutorials, how-tos, references, explanations, readmes, and PR descriptions. |
| [`react-best-practices`](skills/react-best-practices/SKILL.md) | 47 React performance and `useEffect` rules across 8 categories (with full reference examples). |
| [`make-interfaces-feel-better`](skills/make-interfaces-feel-better/SKILL.md) | Practical visual polish rules for spacing, radii, shadows, typography, motion, and hit areas. |
| [`benchmark-checklist`](skills/benchmark-checklist/SKILL.md) | 7-point audit to verify speed, latency, memory, and eval numbers before trusting or reporting them. |
| [`no-prose`](skills/no-prose/SKILL.md) | Audits bloated agent-facing prose, moves enforceable rules into code or tests, and prunes dead text. |

## Good to know

- `statechart` runs with Node 22.18+, Node 23.6+, Bun 1.1.5+, or Deno 2.0+. Its first TLA+ run downloads TLC and Java via `mise` and needs network access.
- `interrogate` and `show-me-your-work` work inside standard Antigravity subagent tiers (`inherit`, `pro`, `flash`). For distinct cross-vendor model reviews, run them inside an explicit `/swarm` session.

## Credits and license

MIT licensed (see [LICENSE](LICENSE)).

- Adapted from [cursor/plugins/pstack](https://github.com/cursor/plugins/tree/main/pstack) and [poteto/noodle](https://github.com/poteto/noodle) by Lauren Tan (`@poteto`).
- Also informed by the Antigravity-adapted mirror [backnotprop/pstack](https://github.com/backnotprop/pstack), which credits [backnotprop/bro](https://github.com/backnotprop/bro) as the original author of `bro`.
- `react-best-practices` rules are adapted from Vercel Engineering's React guidelines as bundled in `poteto/noodle`.

---
trigger: model_decision
description: "Enforce Antigravity skill, plugin, and rule path invariants across Desktop App, CLI, IDE, and Remote Agents when authoring, updating, or documenting skills in Tstack."
---
# Antigravity Customization Path Invariants

- **Local global skills (Desktop App, CLI, and IDE):** `~/.gemini/config/skills/<name>/` (or cross-tool `~/.agents/skills/<name>/`). Never recommend `~/.gemini/skills/` as a global Desktop App path—the Antigravity Desktop App does not read `~/.gemini/skills/`.
- **Local global plugins (Desktop App, CLI, and IDE):** `~/.gemini/config/plugins/<plugin>/` (installed via `agy plugin install ...`).
- **Local global rules:** `~/.gemini/config/rules/*.md` and `~/.gemini/config/AGENTS.md` (or `~/.gemini/AGENTS.md`).
- **CLI-only / Remote VM skill path:** `~/.gemini/skills/` is read only by the Antigravity CLI (`agy`) locally and used as the synced personal-skills directory inside Remote Agents VMs.
- **Remote vs. local sync boundary:** Personal skills uploaded in `Plugins > Skills` or saved via `save_skill` apply only to Remote Agents sessions and do not sync to local desktop projects (`This Computer`).
- **Portable script paths inside `SKILL.md`:** Never hardcode `~/.gemini/skills/<skill>/scripts/...` in runnable shell snippets. Refer to `<skill dir>/scripts/...` and resolve `<skill dir>` from the active install location (`.agents/skills/<skill>`, `~/.gemini/config/skills/<skill>`, `~/.gemini/config/plugins/Tstack/skills/<skill>`, `~/.agents/skills/<skill>`, or `~/.gemini/skills/<skill>` in CLI/Remote).

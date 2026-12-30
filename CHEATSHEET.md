# Quick Reference: Tstack (29 Skills)

Plain English. No jargon. Pin this open while you work.

Every skill works in Antigravity by naming it in your message or typing a slash in front of the name.

---

## What am I trying to do right now?

| What is going on | Skill to use | What to type |
| --- | --- | --- |
| The reply was too long or confusing | `bro` | `/bro` |
| I stepped away and want a plain update plus what waits on me | `ketchup` | `/ketchup` |
| I am picking work back up and forgot where things stand | `recall` | `Use recall on my recent work in this repo.` |
| The writing sounds stiff or fake | `unslop` | `Use unslop on this draft.` |
| I am writing docs, guides, a readme, or a change summary | `technical-writing` | `Use technical-writing to tighten this guide.` |
| I want to know how part of the app works | `how` | `Use how to walk me through how the login flow works.` |
| I want to know why a choice was made | `why` | `Use why to check why this timeout is 10 seconds.` |
| I actually want to learn this piece well | `teach` | `Use teach to help me understand how crash recovery works.` |
| I have a rough idea and need sharper domain words | `reframe` | `Use reframe on this description.` |
| My prompt feels shallow and I want a deeper version first | `sharpen` | `Use sharpen on this prompt before we run it.` |
| I want a repeatable way to test the real app | `create-verification-skill` | `Use create-verification-skill for this repo.` |
| My saved app test guide is out of date | `maintain-verification-skill` | `Use maintain-verification-skill to update the test guide.` |
| A rare timing or leak bug would be awful to miss | `create-formal-verification-skill` | `Use create-formal-verification-skill on our retry rules.` |
| The code changed after we set up step checking | `maintain-formal-verification-skill` | `Use maintain-formal-verification-skill to check if our rules still match the code.` |
| I want a diagram of every step and bug path | `statechart` | `Use statechart on our retry rules and show the diagram.` |
| I am fixing a bug and there is an easy local test | `tdd` | `Use tdd to write a failing test first, then fix this bug.` |
| I made a small change and want to know what else it could break | `blast-radius` | `Use blast-radius on this change.` |
| I want reviewers to try hard to break a change before shipping | `interrogate` | `Use interrogate on this change before I ship it.` |
| The agent keeps making the same mistake | `correct` | `Use correct on this repo.` |
| We just finished a long task and learned lessons worth saving | `reflect` | `Use reflect to suggest updates to our skills.` |
| I want to scan past chats for repeat fixes we never saved | `ruminate` | `Use ruminate on my past sessions for this project.` |
| My notes folder or vault feels messy or stale | `meditate` | `Use meditate on my notes folder.` |
| My instruction files feel huge and bloated | `no-prose` | `Use no-prose on AGENTS.md and our skills folder.` |
| I want a clean log of decisions during a long or unattended run | `show-me-your-work` | `Use show-me-your-work and keep a decision log.` |
| I just got a speed or score number | `benchmark-checklist` | `Use benchmark-checklist on this startup time result.` |
| I am editing TypeScript code | `typescript-best-practices` | `Use typescript-best-practices while editing this file.` |
| I am building or speeding up a React screen or website | `react-best-practices` | `Use react-best-practices to check this component.` |
| A web page looks or feels slightly off | `make-interfaces-feel-better` | `Use make-interfaces-feel-better to polish this page.` |
| I need to find code by its shape, not exact words | `ast-grep` | `Use ast-grep to find async functions with no error handling.` |

---

## Common project bundles

### 1. TypeScript, server, and CLI apps

- **Prove it works:** `create-verification-skill`, `maintain-verification-skill`
- **Catch rare order or timing bugs:** `create-formal-verification-skill`, `maintain-formal-verification-skill`, `statechart`
- **Review safely before shipping:** `blast-radius`, `interrogate`, `tdd`
- **Keep code tight:** `typescript-best-practices`, `react-best-practices`, `ast-grep`
- **Keep docs and metrics honest:** `benchmark-checklist`, `correct`, `no-prose`, `technical-writing`
- **Run long sessions smoothly:** `ketchup`, `recall`, `show-me-your-work`

### 2. Python, media, and automation pipelines

- **Prove real outputs (not just exit code 0):** `create-verification-skill`, `maintain-verification-skill`
- **Learn from each finished run:** `reflect`, `show-me-your-work`
- **Write better prompts before spending compute:** `reframe`, `sharpen`
- **Compare models and speed fairly:** `benchmark-checklist`, `tdd`
- **Protect shared scripts and trim rules:** `blast-radius`, `ast-grep`, `correct`, `no-prose`, `ketchup`

### 3. Research vaults and web publications

- **Keep notes sharp and human:** `meditate`, `ruminate`, `unslop`, `technical-writing`
- **Move rules from long docs into checks:** `no-prose`, `correct`
- **Protect private drafts and release gates:** `typescript-best-practices`, `blast-radius`, `interrogate`, `create-formal-verification-skill`, `statechart`
- **Polish the web frontend:** `react-best-practices`, `make-interfaces-feel-better`, `create-verification-skill`
- **Track approvals and handoffs:** `ketchup`, `recall`, `show-me-your-work`

---

## All 29 skills

### Everyday communication and catch-ups

**`bro`**
- **What it does:** Rewrites the last reply in plain, short, everyday language.
- **When to use it:** Only when you type `/bro`, say `"bro"`, or ask for a simpler version of the last message.
- **Example:** `/bro`

**`ketchup`**
- **What it does:** Gives a short plain-English update on what changed since your last message, small visuals when helpful, and every decision waiting on you.
- **When to use it:** After a long run or when you step away and want to know what needs your call right now.
- **Example:** `/ketchup`

**`recall`**
- **What it does:** Rebuilds where you left off from recent chats, live repo state, and shared records, handed back as a short status brief.
- **When to use it:** When starting back up on a topic after a few days away.
- **Example:** `Use recall on my recent work in this repo.`

### Proving things actually work

**`create-verification-skill`**
- **What it does:** Builds a saved guide inside your repo that tells agents how to start the app, run real checks, save proof, and clean up.
- **When to use it:** When a project has no single repeatable way to prove the real app, site, or output works.
- **Example:** `Use create-verification-skill to build a real test guide for this repo.`

**`maintain-verification-skill`**
- **What it does:** Checks your saved app test guide against the latest code and updates anything that drifted.
- **When to use it:** After several changes or when test steps stop matching the project.
- **Example:** `Use maintain-verification-skill to refresh our saved test guide.`

**`create-formal-verification-skill`**
- **What it does:** Picks the riskiest part of your code (like retries, locks, or release rules), checks every possible order of events, and saves a repeatable check inside your repo.
- **When to use it:** When normal tests cannot easily catch rare timing, order, or privacy-leak bugs.
- **Example:** `Use create-formal-verification-skill on our task queue and retry logic.`

**`maintain-formal-verification-skill`**
- **What it does:** Updates your saved step-by-step checker after the code changes, reruns it, and tells you whether a failure is an outdated check or a real bug.
- **When to use it:** After merges or big edits touched code that has a formal check.
- **Example:** `Use maintain-formal-verification-skill. Does our check still match the latest code?`

**`statechart`**
- **What it does:** Runs a step-by-step model or proof check and draws the flow as a clear picture, highlighting the shortest path to any bug.
- **When to use it:** When you want to see how a system moves between steps instead of reading dense code or rules.
- **Example:** `Use statechart on this model file and show me the diagram plus any bug path.`
- **Good to know:** The first run for a state model installs helper tools and needs internet access.

**`show-me-your-work`**
- **What it does:** Keeps a clean, append-only spreadsheet-style log of every key decision, why you made it, what proved it, and what happened.
- **When to use it:** During long, multi-step, or unattended runs that you want to review later.
- **Example:** `Use show-me-your-work and log each key decision to decisions.tsv.`

### Understanding and remembering

**`how`**
- **What it does:** Reads the code and explains how a feature works, where each piece lives, and what can trip you up.
- **When to use it:** Before changing unfamiliar code, or when asking where new code belongs.
- **Example:** `Use how to explain how background jobs start and stop.`

**`why`**
- **What it does:** Checks commit history and past pull requests to explain why the code was built a certain way.
- **When to use it:** When something looks weird and you want proof before changing or deleting it.
- **Example:** `Use why to find out why we keep this retry limit.`

**`teach`**
- **What it does:** Runs `how` and `why` together and turns what they find into one clear lesson you can actually follow.
- **When to use it:** When you want to truly understand a part of the system, not just get a quick summary.
- **Example:** `Use teach to help me understand the permissions flow from start to finish.`

**`reflect`**
- **What it does:** Reads the current chat for lessons worth keeping and suggests exact edits to an existing skill.
- **When to use it:** At the end of a long or tricky task, or right after a mistake gets fixed.
- **Example:** `Use reflect to suggest what we should save from this session.`

**`ruminate`**
- **What it does:** Scans past Antigravity, Claude Code, and Codex chats for repeated corrections, habits, and fixes that never got written down.
- **When to use it:** Once in a while (weekly or monthly) to capture patterns you keep repeating.
- **Example:** `Use ruminate on my past chats for this project.`

**`meditate`**
- **What it does:** Audits a notes folder (like `brain/` or `research/`), your instruction files, and your skills to spot stale notes, missing links, and rules that should become checks.
- **When to use it:** When your Obsidian vault or notes folder starts feeling messy or out of date.
- **Example:** `Use meditate on my notes folder and show me what needs trimming or linking.`

### Sharpening ideas before you start

**`reframe`**
- **What it does:** Reads your notes or description and teaches you the sharper expert words and related ideas from other fields, then rewrites your description.
- **When to use it:** When you know what you want to build or make, but cannot name it cleanly yet.
- **Example:** `Use reframe on my idea for this new tool.`

**`sharpen`**
- **What it does:** Rewrites a prompt so it asks for deeper, more expert work with real outside checks instead of just more work.
- **When to use it:** Before sending a big or expensive prompt.
- **Example:** `Use sharpen on this prompt before we start.`

### Preventing and fixing bugs

**`blast-radius`**
- **What it does:** Looks beyond your diff to see what else a small change could break, and runs real code to prove it is safe.
- **When to use it:** When a change looks small, or when you do not fully trust a pull request yet.
- **Example:** `Use blast-radius on this pull request and run code to prove nothing else breaks.`

**`interrogate`**
- **What it does:** Sends separate reviewers to try hard to break your change or plan, and keeps only issues proven by actually running the code.
- **When to use it:** Before shipping security, publishing, signing, or server changes.
- **Example:** `Use interrogate on this branch before I merge it.`
- **Good to know:** Runs separate subagents inside Antigravity. If you want different model vendors fighting each other, run it inside a `/swarm` session.

**`tdd`**
- **What it does:** Writes a small failing test first to capture a bug, then fixes the bug and proves the test passes.
- **When to use it:** When fixing a bug that has an easy, fast local test. Skips slow or messy setups.
- **Example:** `Use tdd to write a failing test for this bug, then fix it.`

**`correct`**
- **What it does:** Looks for mistakes agents keep repeating in a repo and stops them for good using better code shape, checks, or tests, with written rules only as a last resort.
- **When to use it:** The second time you have to tell an agent not to make the same mistake.
- **Example:** `Use correct on this repo so agents stop repeating this mistake.`

**`typescript-best-practices`**
- **What it does:** Helps write safer TypeScript so bad values are caught before the app runs instead of crashing later.
- **When to use it:** When reading or editing `.ts` or `.tsx` files.
- **Example:** `Use typescript-best-practices to tighten the types in this message handler.`

**`ast-grep`**
- **What it does:** Searches and checks code by its structure instead of plain text matching. Works for TypeScript, JavaScript, Python, and more.
- **When to use it:** When normal text search misses nested code or gives too much noise.
- **Example:** `Use ast-grep to find every Python or TypeScript function that swallows errors.`

### Writing, polish, and speed

**`unslop`**
- **What it does:** Strips stiff, fake, or robotic writing patterns from text.
- **When to use it:** Before you publish a readme, doc, draft, note, or message.
- **Example:** `Use unslop on this doc without changing what it means.`

**`technical-writing`**
- **What it does:** Makes guides, readmes, runbooks, and change summaries clear on the first read by picking one clear purpose and short plain sentences.
- **When to use it:** When writing or editing docs, playbooks, or pull request notes.
- **Example:** `Use technical-writing to clean up this runbook.`

**`react-best-practices`**
- **What it does:** Catches slow data loading, oversized bundles, unnecessary redraws, and misused effects in React apps.
- **When to use it:** When building, reviewing, or speeding up a React page or screen.
- **Example:** `Use react-best-practices to review this React page for slowness.`

**`make-interfaces-feel-better`**
- **What it does:** Checks small visual details like nested rounded corners, icon alignment, shadows, number spacing, text wrapping, animations, and clickable button sizes.
- **When to use it:** When a web page works fine but still looks or feels slightly rough.
- **Example:** `Use make-interfaces-feel-better to polish the spacing and feel of this page.`

**`benchmark-checklist`**
- **What it does:** Walks through 7 sanity checks on any speed, memory, or score measurement so you do not act on a misleading number.
- **When to use it:** Right after running a speed test or before claiming something got faster.
- **Example:** `Use benchmark-checklist on these before and after numbers.`

**`no-prose`**
- **What it does:** Reviews instruction files and docs, moves rules that can be checked automatically into real code or tests, and cuts filler that does not help.
- **When to use it:** When `AGENTS.md`, notes, or skills feel bloated and agents still ignore parts of them.
- **Example:** `Use no-prose on AGENTS.md and .agents/skills/.`

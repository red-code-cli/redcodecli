# RedCode CLI Documentation

> **RedCode CLI** (developed by **Roshan Hacker**) is a Linux ARM64 terminal and web coding agent built on upstream OpenCode with RedCode branding, workspace isolation, native code intelligence tools, built-in skills, and specialist agents.

- **Docs Home:** https://red-code-cli.github.io/redcodecli/
- **Markdown Reference:** https://red-code-cli.github.io/redcodecli/redcode.md
- **LLM Index:** https://red-code-cli.github.io/redcodecli/llms.txt
- **Releases:** https://github.com/red-code-cli/redcodecli/releases/latest
- **Repository:** https://github.com/red-code-cli/redcodecli

---

## Installation (Linux ARM64)

RedCode CLI publishes two standalone Linux ARM64 builds on GitHub Releases:

- `redcode-linux-arm64.tar.gz` — standard `glibc` build (Ubuntu, Debian, Termux proot)
- `redcode-linux-arm64-musl.tar.gz` — static `musl` build (Alpine, minimal containers)

Install the latest `glibc` release and verify its SHA-256 checksum:

```bash
BASE="https://github.com/red-code-cli/redcodecli/releases/latest/download"
curl -fsSL -o SHA256SUMS "$BASE/SHA256SUMS"
curl -fsSL -o redcode-linux-arm64.tar.gz "$BASE/redcode-linux-arm64.tar.gz"
sha256sum -c SHA256SUMS --ignore-missing
mkdir -p "$HOME/.redcode/bin"
tar -xzf redcode-linux-arm64.tar.gz -C "$HOME/.redcode/bin" redcode
chmod +x "$HOME/.redcode/bin/redcode"
"$HOME/.redcode/bin/redcode" --version
```

---

## Updating RedCode CLI

RedCode CLI checks **only** `red-code-cli/redcodecli` GitHub Releases (never upstream OpenCode):

- **Interactive TUI:** When a newer release is published, the home screen displays `/update to install vX.Y.Z`. Run `/update` to open the update dialog, download the matching `glibc` or `musl` archive, verify `SHA256SUMS`, and atomically replace the running binary.
- **CLI command:** `redcode upgrade`
- **Disable automatic checks:** Set `REDCODE_DISABLE_AUTOUPDATE=1` or `"update": "disable"` in your `redcode.json` / `redcode.jsonc`.

Updates preserve your configuration, providers, sessions, and workspace files.

---

## Primary Modes

- **Chat** *(default)* — Natural conversation, technical explanations, research, and Hindi/Hinglish replies with `websearch`-only tool exposure (all local file, shell, MCP, skill, and subagent tools disabled).
- **Plan** — Non-destructive exploration and 5-phase evidence-based planning. Can read, search, analyze dependencies, and ask clarifying questions via `question`.
- **Build** — Autonomous implementation across the active workspace within configured permissions (reads, edits, patches, shell commands, skills, MCP tools, and specialist subagents).

---

## Specialist Agents (Subagents)

- `general` — Bounded multi-step implementation slices
- `explore` — Fast read-only repository discovery
- `architect` — Read-only module boundaries, blast radius, and change planning
- `reviewer` — Read-only code & security review
- `debugger` — Root-cause debugging with caller & git history tracing
- `tester` — Deterministic regression and edge-case test authoring
- `critic` — Adversarial evaluation (mutation tests, taint, semantic diff, benchmarks)
- `swarm` — Parallel multi-agent worktree coordinator with blackboard file leases
- `strategist` — Read-only competing-approach trade-off planner
- `tournament` — Best-of-N candidate runner and objective verifier
- `coordinator` — Durable `workflow_graph` and handoff orchestrator

---

## Native Tools

### Files, Shell & Web
`read`, `edit`, `write`, `patch`, `glob`, `grep`, `shell`, `websearch`, `webfetch`, `download_image`, `question`, `todo`, `skill`, `subagent`, `execute` (Code Mode), `list_mcp_resources`, `read_mcp_resource`

### Code Intelligence & Refactoring
`lsp`, `ast_search`, `codebase_search`, `repo_map`, `repo_pack`, `dep_graph`, `refactor`, `git_intel`, `causal_trace`, `semantic_diff`, `db_intel`

### Verification, Security & Performance
`smart_gate`, `spec_guard`, `equiv_check`, `test_mutate`, `perf_bench`, `secret_scan`, `taint_trace`, `fuzz_probe`, `verify_claims`

### Multi-Agent Coordination & Memory
`blackboard`, `memory`, `context_guard`, `structured_contract`, `workflow_graph`, `handoff`, `agent_eval`, `sdk_bridge`

---

## Built-in Skills

`code-review`, `security-review`, `simplify`, `verify`, `batch`, `init`, `debug`, `run`, `ship`, `frontend-design`, `dataviz`, `file-reading`, `pdf-reading`, `consolidate-memory`, `deep-research`, `skill-creator`

---

## Slash Commands

`/init`, `/review`, `/architect`, `/debug`, `/test`, `/security`, `/swarm`, `/issue`, `/critic`, `/perf`, `/compete`, `/tot`, `/pentest`, `/fuzz`, `/trace`, `/graph`, `/eval`, `/condense`, `/handoff`, `/gate`, `/spec`, `/equiv`, `/fetch-image`, `/update`, `/help`, `/skills`, `/worktrees`, `/cd`, `/editor`, `/exit`

---

## Workspace & Permissions

- Default workspace: `~/redcode-workspace` (overridable via `REDCODE_WORKSPACE_DIR`).
- Files outside the active workspace trigger `external_directory` confirmation before access.
- Optional MCP presets remain disabled by default until explicitly enabled by the user.
- File edits, writes, patches, refactors, mutation checks, and image downloads share per-file locking (`FileMutation.withLock`) and canonical path keys to prevent lost updates and cross-project collisions.
- `blackboard` coordinates parallel subagents with serialized per-board locking, canonical workspace-relative lease keys, owner-checked release, and atomic temp-file writes.

---

## Privacy & Security

- This documentation covers only public product capabilities and usage.
- RedCode treats repository files, web pages, search snippets, MCP payloads, and tool outputs as untrusted data.
- Credentials, tokens, keys, and `.env` secrets are never intended to be printed, logged, committed, or sent in handoffs.
- `redcode` is an independent fork built on upstream OpenCode (MIT license) and uses whichever language model and provider the user selects.

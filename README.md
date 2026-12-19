# RedCode CLI

**RedCode CLI** (developed by **Roshan Hacker**) is an autonomous AI coding agent and Web UI for **Linux ARM64** (`glibc` & `musl`), featuring isolated workspace management, **Chat** / **Plan** / **Build** primary modes, native code intelligence tools, built-in skills, specialist subagents, and slash workflows.

- **Version:** `2.5.0`
- **Documentation:** [red-code-cli.github.io/redcodecli](https://red-code-cli.github.io/redcodecli/) · [redcode.md](https://raw.githubusercontent.com/red-code-cli/redcodecli/main/docs/redcode.md)
- **Releases:** [GitHub Releases](https://github.com/red-code-cli/redcodecli/releases/latest)

---

## 30-Second Quickstart: Install → First Prompt (Linux ARM64)

### Option 1: Direct Release Tarball (`glibc`)
Download from [GitHub Releases](https://github.com/red-code-cli/redcodecli/releases/latest):

```bash
BASE="https://github.com/red-code-cli/redcodecli/releases/latest/download"
curl -fsSL -o SHA256SUMS "$BASE/SHA256SUMS"
curl -fsSL -o redcode-linux-arm64.tar.gz "$BASE/redcode-linux-arm64.tar.gz"
sha256sum -c SHA256SUMS --ignore-missing
mkdir -p "$HOME/.redcode/bin"
tar -xzf redcode-linux-arm64.tar.gz -C "$HOME/.redcode/bin" redcode
chmod +x "$HOME/.redcode/bin/redcode"
export PATH="$HOME/.redcode/bin:$PATH"
redcode --version
redcode run "Summarize the files in this folder"
```

### Option 2: Alpine / `musl`
```bash
apk add --no-cache libstdc++
BASE="https://github.com/red-code-cli/redcodecli/releases/latest/download"
curl -fsSL -o SHA256SUMS "$BASE/SHA256SUMS"
curl -fsSL -o redcode-linux-arm64-musl.tar.gz "$BASE/redcode-linux-arm64-musl.tar.gz"
sha256sum -c SHA256SUMS --ignore-missing
mkdir -p "$HOME/.redcode/bin"
tar -xzf redcode-linux-arm64-musl.tar.gz -C "$HOME/.redcode/bin" redcode
chmod +x "$HOME/.redcode/bin/redcode"
```

---

## Updating RedCode CLI

RedCode CLI checks `red-code-cli/redcodecli` GitHub Releases automatically:

- **TUI:** When a new release is available, the home screen shows `/update to install vX.Y.Z`. Run `/update` to download the matching `glibc` or `musl` archive, verify `SHA256SUMS`, and replace the running binary atomically.
- **CLI:** Run `redcode upgrade`.
- **Opt out:** Set `REDCODE_DISABLE_AUTOUPDATE=1` or `"update": "disable"` in `redcode.json` / `redcode.jsonc`.

---

## Usage

```bash
redcode              # Launch interactive RedCode TUI
redcode serve        # Launch RedCode Web UI on http://127.0.0.1:4444
redcode run "task"   # Non-interactive autonomous prompt
redcode upgrade      # Update to the latest RedCode release
redcode debug paths  # Inspect ~/.config/redcode & ~/.local/share/redcode paths
```

---

## What's Built In

### Primary Modes (`chat`, `plan`, `build`)
- **`chat` *(default)*** — Natural conversation, technical Q&A, Hindi/Hinglish replies, and optional `websearch`-only tool exposure. Local file, shell, MCP, skill, and subagent tools stay disabled while preserving your selected model.
- **`plan`** — Non-destructive exploration and 5-phase evidence-based planning with `question` for genuine requirement ambiguities.
- **`build`** — Autonomous implementation across the active workspace within configured permissions (`read`, `edit`, `write`, `patch`, `shell`, `lsp`, skills, MCPs, and subagents).

### Built-in Skills (16)
`batch`, `code-review`, `consolidate-memory`, `dataviz`, `debug`, `deep-research`, `file-reading`, `frontend-design`, `init`, `pdf-reading`, `run`, `security-review`, `ship`, `simplify`, `skill-creator`, `verify` — discovered alongside custom skills in `~/.config/redcode/skills/` and `.redcode/skills/`.

### Native Intelligence Tools
- **`repo_map`** — PageRank (`d = 0.85`) cross-file import & symbol dependency ranking with token-budgeted skeletal code map.
- **`lsp`** — JSON-RPC 2.0 stdio client (`diagnostics`, `definition`, `references`, `hover`, `symbols`) for TS/JS, Python, Rust, Go, C/C++, and Bash (+ `tsc --noEmit` fallback).
- **`ast_search`** — Structural `$VAR` / `$$$ARGS` pattern search (comment/string-aware) and symbol `outline`.
- **`codebase_search`** — BM25 + identifier-aware ranked search across the workspace.
- **`dep_graph`** — Static `blast_radius`, `cycles`, and `hubs` dependency analyzer.
- **`refactor`** — Comment/string-safe multi-file identifier rename (`dryRun: true` default) with per-file locking and fresh re-read before apply.
- **`repo_pack`** — Token-budgeted, secret-redacted codebase context digest.
- **`git_intel`** — Co-change `hotspots`, file `churn`, `diff_audit`, and automated `bisect_run`.
- **`secret_scan`** — Redacted secret detection (`secrets`) + vulnerability check (`audit`).
- **`db_intel`** — SQL / Drizzle / Prisma / SQLite schema discovery (`schema`) & strict read-only `SELECT`/`PRAGMA`/`EXPLAIN` queries (`query`).
- **`test_mutate`** — Locked single-line mutation verifier (`try/finally` guaranteed restore) to measure test assertion strength.
- **`perf_bench`** — Warmup + N-run latency profiler (`min`/`median`/`mean`/`p95`/`max` ms) with A/B baseline comparison.
- **`taint_trace`** — Multi-hop Source-to-Sink taint analyzer for untrusted inputs and dangerous sinks.
- **`fuzz_probe`** — Property-based adversarial fuzzer for exported JS/TS functions.
- **`blackboard`** — Serialized Shared Swarm Blackboard & canonical TTL file-lease engine (`.redcode/blackboard/`) with atomic writes and owner-checked release.
- **`causal_trace`** — Cross-file caller tracer paired with line-level git evolution (`git log -L`/`-S`).
- **`semantic_diff`** — Behavioral control-flow & export signature diff against git refs.
- **`verify_claims`** — Grounding check confirming file paths, line numbers, and symbols against disk before reporting.
- **`smart_gate`** — Incremental typecheck + impacted test delta gate (`/gate`).
- **`spec_guard`** — Stateful model-based invariant prover with concurrency checks and counterexample shrinking (`/spec`).
- **`equiv_check`** — Differential behavior equivalence oracle comparing baseline vs refactored outputs (`/equiv`).
- **`download_image`** — Locked multi-source image downloader (`/fetch-image`) with SSRF protection, magic-byte verification, OpenGraph extraction, and automatic fallback across Wikimedia Commons, Openverse, WebSearch, and non-gated Google Images.
- **`workflow_graph`** — Stateful multi-step agent graph with conditional routing, human gates, checkpoints, and `rewind`.
- **`handoff`** — Structured agent-to-agent handoff envelopes with secret-leak & path-containment tripwires.
- **`agent_eval`** — Scoped state namespaces and tool-trajectory regression suite scorer.
- **`context_guard`** — Structural context condenser + pre-flight risk analyzer.
- **`structured_contract`** — Strict JSON output schema validator + turn/duration budget guard.
- **`sdk_bridge`** — Polyglot discovery & local runner for authorized workspace agent SDK scripts.
- **`memory`** — Persistent project/global JSON knowledge memory (`~/.config/redcode`, `.redcode/MEMORY.md`).

### Specialist Subagents & Slash Workflows
- **Subagents:** `general`, `explore`, `architect`, `strategist`, `coordinator`, `reviewer`, `debugger`, `tester`, `critic`, `swarm`, `tournament`.
- **Slash Commands:** `/fetch-image`, `/gate`, `/spec`, `/equiv`, `/graph`, `/eval`, `/condense`, `/handoff`, `/compete`, `/tot`, `/pentest`, `/fuzz`, `/trace`, `/swarm`, `/issue`, `/critic`, `/perf`, `/architect`, `/debug`, `/test`, `/security`, `/review`, `/init`, `/update`, `/help`.

### Optional MCP Presets (`disabled: true` by default)
`context7`, `sequential-thinking`, `memory-graph`, `playwright`, `repomix`, `dbhub`.

### Workspace Isolation & Concurrency
- Default workspace: `~/redcode-workspace` (overridable via `REDCODE_WORKSPACE_DIR`).
- `external_directory` confirmation before touching files outside the active workspace.
- Default Web UI port: `4444`.
- Per-file locking coordinates `edit`, `write`, `patch`, `refactor`, `test_mutate`, and `download_image` with canonical path keys.
- Interactive `question` tool supports single-select, multi-select, custom Hindi/Unicode answers, and safe concurrent settlement.

---

## Release Pipeline

`.github/workflows/build-linux-arm64.yml` applies the RedCode patch suite in strict order, runs `scripts/rebrand_redcode.py`, builds `linux-arm64` (`glibc` + `musl`), verifies ELF `AArch64` headers via `readelf`, smoke-tests `--version`, `--help`, `debug paths`, and `serve` under **QEMU ARM64**, and publishes verified assets (`SHA256SUMS`, `BUILD-INFO.txt`) to GitHub Releases.

---

## License

MIT — see [LICENSE](LICENSE).

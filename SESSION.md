# RedCode Session State Ledger (`SESSION.md`)

> Read this file before modifying `red-code-cli/redcodecli` so existing work is never duplicated, overwritten, or broken.

## Current Release State
- **Upstream OpenCode Tag (`VERSION`)**: `2.4.3` (`anomalyco/opencode`)
- **Current RedCode Release Version (`REDCODE_VERSION`)**: `2.6.3`
- **Latest Patch**: `v2.6.3` (`patches/redcode-zai-webui-v263.patch`, 42 patches total — complete minimalist light/dark Web UI redesign matching user screenshots: pure white canvas, `#f7f7f7` sidebar, full-height left slide-over mobile drawer, `52px` collapsed desktop icon rail, clean mobile topbar, floating composer with stacked `Plugins` shelf, borderless inline model selector, monochrome circular send button, borderless `#f3f3f3` user bubbles, inline thinking row, and flat New Session hero; old crimson/pink UI tokens completely removed)
- **GitHub Repo**: `https://github.com/red-code-cli/redcodecli` (`main`)
- **npm Package**: `redcode-cli` (`2.4.19` wrapper prepared in `npm/redcode-cli/`, `2.4.11` live on registry until published with `NPM_TOKEN` — `npm i -g redcode-cli --foreground-scripts`)
- **Runner / Updater Script**: `/sdcard/redcode.sh` (tracks `releases/latest/download` into `/sdcard/Redcode/latest` and runs from `$HOME/.redcode-run/redcode`)
- **Latest Documentation Repo**: `red-code-cli/redcode-docs`

---

## Implemented Patches & Capabilities (Do Not Duplicate)

### 1. Rebrand, Port Isolation & Build Hardening
- `patches/redcode-prompt.patch`: Rebrands system prompts & `/init` prompt from OpenCode to Redcode.
- `patches/redcode-defaults.patch`: Sets default server port `4444` (local `4445`) and `service-redcode.json`.
- `patches/build-multi-target.patch` & `patches/build-retry-cache.patch`: Multi-target `linux-arm64` (glibc + musl) build + retries & compile cache.
- `scripts/rebrand_redcode.py`: Rebrands config dirs (`.redcode`, `redcode.json`, `REDCODE_PASSWORD`, `REDCODE_CONFIG_DIR`, `REDCODE_DB`), skills (`redcode.md`, `redcode-api.md`), OAuth page text (`Close this window and try again from Redcode.`), while protecting `@opencode/client`, `CLIENT_METADATA_URL`, console access, and `opencode` provider.

### 2. Web UI/UX (`patches/redcode-webui-chat-demo.patch`)
- `chat-demo` inspired neutral-bluish light & dark surface tokens (`packages/ui/src/styles/tokens/theme.css`).
- Vertical project-grouped sidebar by default (`tabLayout: "vertical"`, `sidebarOrganize: "customize"` in `packages/app/src/settings/model.tsx`), width `261`, floating `CollapsedSidebarToggle`, `RedCode` brand header, capsule `New session` pill, **Projects** (`vertical-tabs-projects`), **Search**, **Terminal** (`vertical-tabs-terminal`), **Automations**, bottom docked **Settings**, and mobile drawer buttons (`mobile-tabs-projects`, `mobile-tabs-terminal`).
- `rounded-[24px]` prompt composer, `15px` text/placeholder, pill model/attach buttons, circular `34px` crisp white-on-accent `composer-submit`, `RedCode` welcome hero animation (`redcode-welcome-hero`), `22px` user message bubbles, turn fade-in animations, and Terminal toggle in session header.

### 3. Agent Powerups — Batch 1 (`patches/redcode-agent-powerups.patch`)
- `lsp` (`packages/core/src/tool/plugin/lsp.ts`): Pure JSON-RPC 2.0 stdio LSP tool (`diagnostics`, `definition`, `references`, `hover`, `symbols`) auto-detecting `typescript-language-server`, `pyright-langserver`/`pylsp`, `rust-analyzer`, `gopls`, `clangd`, `bash-language-server` + `tsc --noEmit` fallback.
- `ast_search` (`packages/core/src/tool/plugin/ast-search.ts`): `outline` (exact symbol line spans) & structural `pattern` (`$VAR` / `$$$ARGS` skipping strings/comments, optional `ast-grep`/`sg`).
- `memory` (`packages/core/src/tool/plugin/memory.ts`): Cross-session project/global JSON knowledge memory (`save`, `recall`, `list`, `forget`) + auto-inject `<redcode-memory>` & `.redcode/MEMORY.md` on `context` & `compaction` hooks.
- `codebase_search` (`packages/core/src/tool/plugin/codebase-search.ts`): BM25 + camelCase/snake_case identifier-aware ranked repo search.
- Ready-to-connect disabled-by-default MCP presets (`packages/core/src/config/plugin/mcp.ts`): `context7`, `sequential-thinking`, `memory-graph`, `playwright`.
- Claude-Code execution discipline injected via `packages/core/src/session/system-prompt.ts` & `packages/core/src/session/runner/prompt/system.txt`.

### 4. Agent Pro Suite — Batch 2 (`patches/redcode-agent-pro-suite.patch`)
- `dep_graph` (`packages/core/src/tool/plugin/dep-graph.ts`): `blast_radius` (direct imports + transitive reverse dependents), `cycles`, `hubs`.
- `refactor` (`packages/core/src/tool/plugin/refactor.ts`): Comment/string-safe multi-file identifier rename (`dryRun: true` default, applies via `FileWrite.Service`).
- `repo_pack` (`packages/core/src/tool/plugin/repo-pack.ts`): Repomix-style compressed, secret-redacted context digest with token count.
- `git_intel` (`packages/core/src/tool/plugin/git-intel.ts`): Co-change `hotspots`, file `churn`, `diff_audit`, and automated `bisect_run` (with guaranteed `git bisect reset`).
- `secret_scan` (`packages/core/src/tool/plugin/secret-scan.ts`): Redacted credential scanner (`secrets`) + live OSV CVE dependency check (`audit`).
- Additional MCP preset in `mcp.ts`: `repomix` (`npx -y repomix --mcp`, `disabled: true`).
- Specialist subagents (`packages/core/src/plugin/agent.ts`): `architect`, `reviewer`, `debugger`, `tester` (+ `explore` upgraded with `lsp`, `ast_search`, `codebase_search`, `dep_graph`, `repo_pack`, `git_intel`).
- Built-in slash commands (`packages/core/src/plugin/command.ts`): `/architect`, `/debug`, `/test`, `/security` (preserving `/init` and `/review`).

### 5. Agent Frontier Suite — Batch 3 (`patches/redcode-agent-frontier-v245.patch`)
- `repo_map` (`packages/core/src/tool/plugin/repo-map.ts`): Algorithmic PageRank (`d = 0.85`, 20 iters, personalized query boost) + cross-file symbol signature map within configurable token budget.
- `db_intel` (`packages/core/src/tool/plugin/db-intel.ts`): SQL / Drizzle / Prisma / SQLite `.db` schema discovery (`schema`) & strict read-only SQL inspector (`query` via `sqlite3` CLI or `bun -e` fallback).
- `test_mutate` (`packages/core/src/tool/plugin/test-mutate.ts`): Temporary single-line mutant injector (`===`, `!==`, `&&`, `||`, `>=`, `<=`, `true`/`false`) with guaranteed `finally` restore to measure test assertion kill score.
- `perf_bench` (`packages/core/src/tool/plugin/perf-bench.ts`): High-resolution runtime latency profiler (`min`/`median`/`mean`/`p95`/`max` ms) + `baselineCommand` A/B `% speedup`.
- Additional MCP preset in `mcp.ts`: `dbhub` (`npx -y @bytebase/dbhub --demo`, `disabled: true`).
- Specialist subagents (`packages/core/src/plugin/agent.ts`): `critic` (adversarial Judge) and `swarm` (parallel worktree coordinator), plus `repo_map` & `db_intel` permissions on `explore`, `architect`, and `reviewer`.
- Built-in slash commands (`packages/core/src/plugin/command.ts`): `/swarm`, `/issue`, `/critic`, `/perf`.

### 6. Agent Hyper-Frontier Suite — Batch 4 (`patches/redcode-agent-hyper-v248.patch`)
- `taint_trace` (`packages/core/src/tool/plugin/taint-trace.ts`): Multi-hop Source-to-Sink taint dataflow analyzer across untrusted request/CLI inputs and exec/eval/SQL/XSS/FS/SSRF sinks with sanitizer checks.
- `fuzz_probe` (`packages/core/src/tool/plugin/fuzz-probe.ts`): Property-based adversarial fuzzer generating NaN/-0/`__proto__`/RTL Unicode/path-traversal edge inputs against exported JS/TS functions.
- `blackboard` (`packages/core/src/tool/plugin/blackboard.ts`): Shared Swarm Blackboard (`.redcode/blackboard/<topic>.json`) with typed facts, rejected hypotheses, interface contracts, and exclusive TTL file edit leases.
- `causal_trace` (`packages/core/src/tool/plugin/causal-trace.ts`): Causal Bug Time-Machine combining cross-file caller call-sites (`ripgrep.grep`) with line-level `git log -L`/`-S` symbol evolution.
- `semantic_diff` (`packages/core/src/tool/plugin/semantic-diff.ts`): Behavioral & control-flow diff comparing exported signatures, `if`/`switch`/`catch` branches, early returns, throws, and `await` counts against git refs.
- `verify_claims` (`packages/core/src/tool/plugin/verify-claims.ts`): Zero-Hallucination Grounding Gate checking referenced workspace paths, line numbers, and backticked symbols against real files.
- Specialist subagents (`packages/core/src/plugin/agent.ts`): `strategist` (Tree-of-Thought branch planner) and `tournament` (Best-of-N worktree solver coordinator + Judge).
- Built-in slash commands (`packages/core/src/plugin/command.ts`): `/compete`, `/tot`, `/pentest`, `/fuzz`, `/trace`.

### 7. Background Server Reliability Fix (`patches/redcode-background-server-fix.patch`)
- `packages/core/src/tool/plugin/shell.ts` (`normalizeBackgroundCommand`) + `packages/core/src/session/system-prompt.ts`: Strips trailing single unescaped `&` on supervised background commands (and auto-promotes trailing `&` calls in interactive sessions to `background: true`), preventing wrapper shell premature `exit 0` -> closed stdio pipes (`BrokenPipeError` / `EPIPE` -> empty localhost replies) and false completion notifications.

### 8. Duplicate Shell Notification Fix & Cross-Framework SDK Engine Suite (`patches/redcode-sdk-suite-v2410.patch`)
- **Duplicate Shell Notification & Error Handling Fix** (`packages/core/src/tool/plugin/shell.ts`, `packages/core/src/session/system-prompt.ts`):
  - Idempotent notification deduplication (`deliveredShellNotifications`), intentional-kill tracking (`recentKillCommands` 20s window + `SIGTERM`/`SIGKILL`/`SIGINT`/`143`/`137`/`130` & `cancelled` detection -> quiet `resume: false` record without waking a duplicate `+ 1 thought` reply), while preserving automatic wakeup (`resume: true`) for genuine completions (`npm run build`, unexpected crashes).
  - Hardened Effect error boundaries (`Effect.catchTag("Session.NotFoundError", ...)` + `Effect.catchCause(...)`) on `sessions.synthetic`, `jobs.completeBackground`, and `notifyWhenDone`.
- **6 New Self-Contained Agent SDK Engine Tools** (`packages/core/src/tool/plugin/` + `sdk-shared.ts`, zero new npm dependencies):
  - `workflow_graph` (`workflow-graph.ts`, LangGraph + MAF): Stateful directed graph with conditional routing, human approval gates, `maxSteps` loop guard, checkpoints, and time-travel `rewind`.
  - `handoff` (`handoff.ts`, OpenAI Agents SDK): Scoped agent-to-agent handoff envelopes (`.redcode/handoffs/`) with secret-leak & workspace path containment Tripwire guardrails.
  - `agent_eval` (`agent-eval.ts`, Google ADK): `app:`/`user:`/`session:` hierarchical scoped state + golden tool-trajectory regression suite scorer.
  - `context_guard` (`context-guard.ts`, OpenHands SDK): Structural context condenser (`condense`) preserving paths/errors/decisions + pre-flight command/diff risk scorer (`LOW`/`MEDIUM`/`HIGH`/`CRITICAL`).
  - `structured_contract` (`structured-contract.ts`, Claude Agent SDK): JSON schema validator with concrete auto-repair hints + turn/duration budget tracker.
  - `sdk_bridge` (`sdk-bridge.ts`): Cross-framework polyglot discovery & local runner for workspace LangGraph, Google ADK, Claude Agent SDK, OpenAI Agents SDK, OpenHands, and Microsoft Agent Framework scripts.
- **New Subagent & Slash Commands**: `coordinator` subagent (`agent.ts`) and `/graph`, `/eval`, `/condense`, `/handoff` commands (`command.ts`).

### 9. Shell Settle-Before-Reply & Mid-Turn Steer Suppression (`patches/redcode-shell-settle-fix-v2411.patch`)
- **Root Cause Fix (`packages/core/src/tool/plugin/shell.ts`)**: Admitting `sessions.synthetic({ resume: false })` still defaulted to `delivery: "steer"` in `SessionInbox`, which `runner/llm.ts` promoted immediately mid-run after Turn 1 streamed, causing `+ 1 thought` duplicate replies whenever a killed background server finished settling milliseconds after `kill` returned.
- **`settleKilledBackgroundJobs` & `suppressedSyntheticShells`**: Any `kill`/`pkill`/`killall`/`fuser -k`/`xargs kill` command now snapshots active background shells (`shell.list()`), waits up to 3.5s (`shell.wait` + `jobs.wait`) for matching killed shells to finish exiting BEFORE the `kill` tool call returns, appends `[Verified shell finished]` with actual exit/signal status, and skips `delivery: "steer"` synthetic admission on intentional kill/cancel stops while cleanly marking `jobs.completeBackground`.

### 10. Branding Cleanup, Hosted Docs & Focused `/` Slash Menu (`v2.4.12`–`v2.4.14`)
- `patches/redcode-branding-slash-v2412.patch` & `scripts/rebrand_redcode.py`: Pure Redcode branding (`Roshan hacker`), hosted docs links at `red-code-cli/redcode-docs`, filtered `/` composer slash menu hiding noisy settings rows, and on-demand orchestration skill context (`autoinvoke: false`).

### 11. Default Chat Agent & Built-in Prompt Protection (`patches/redcode-chat-and-prompt-lock-v2415.patch`)
- Adds primary `Chat` agent, protects `BUILTIN_PROTECTED_AGENTS`, and redacts built-in agent system prompts in HTTP API responses (`redactAgent`).

### 12. Claude Code System/Agent Prompts & 16 Built-in Skills (`patches/redcode-claude-prompts-skills-v2416.patch`)
- Adopts Claude Code-derived system/agent prompts (`system.txt`, `anthropic.txt`, `gpt*.txt`, `trinity.txt`) and adds 16 built-in skills under `packages/core/src/plugin/skill/builtins/` (`batch`, `code-review`, `consolidate-memory`, `dataviz`, `debug`, `deep-research`, `file-reading`, `frontend-design`, `init`, `pdf-reading`, `run`, `security-review`, `ship`, `simplify`, `skill-creator`, `verify`).

### 13. Chat Mode `websearch`-Only Restriction & Model Preservation (`patches/redcode-chat-fix-v2417.patch`)
- Restricts `Chat` primary agent strictly to `websearch` (zero workspace/shell/code tools) for tool-capable models while omitting `tools` cleanly when `capabilities.tools === false`.
- Fixes TUI/Web model selection so user-selected models are never overridden by Chat mode or stale fallbacks (`tool/model-policy.ts`, `session/model-request.ts`, `packages/tui/src/context/local.tsx`, `packages/app/src/providers/models/selection.tsx`).

### 14. Upgraded Prompt Suite (`patches/redcode-upgraded-prompts-v2418.patch`)
- Applies all 60 upgraded prompt-text-only files from `/sdcard/RedCode-ALL-upgraded/Redcode-upgraded_v2.4.17/` cleanly into `packages/core/src/` & `packages/app/src/voice/spec.ts` (core system prompts, 5-phase `plan.ts`, 14 agents, 36 tool descriptions, MCP boundary instructions, compaction, goals/judge, max-steps, commands, voice spec, Hindi/Hinglish instructions) with `scripts/rebrand_redcode.py` synced.

### 15. Security & Advanced System Prompt Hardening (`patches/redcode-security-advanced-v2419.patch`)
- 1-to-1 line-replacement upgrade (zero deletions, exact line counts preserved) across `system.txt`, `gpt.txt`, `gpt-6.2.txt`, `gpt-astra.txt`, `trinity.txt`, `anthropic.txt`, `meta.txt`, `claude-agent/language-model/system-prompt.ts`, and `session/system-prompt.ts`: strengthens anti-prompt-injection / tag-spoofing defenses, OWASP/AppSec defaults (IDOR/BOLA, cookies/JWT, argv safety, canonical path containment, SSRF guards), supply-chain safety, zero-exfiltration & secret hygiene, confidentiality/anti-extraction rules, and execution/verification rigor.

### 16. Human-Crafted Quality, Pre-Build Latest Research & Elite Coding Bar (`patches/redcode-human-craft-v2420.patch`)
- 1-to-1 line-replacement upgrade (zero deletions, exact line counts preserved) across all 9 core system prompt files: enforces live pre-build research (`websearch`/`webfetch`/docs MCPs + lockfiles/types against `Today's date`), anti-AI-slop rules across code, UI/UX, comments, and copy (zero generic templates/gradients/emojis/robotic comments/buzzwords), and staff-engineer execution perfection end-to-end.

### 17. Incremental Test & Typecheck Delta Runner (`patches/redcode-smart-gate-v2421.patch`)
- `smart_gate` (`packages/core/src/tool/plugin/smart-gate.ts`) + `/gate` command (`packages/core/src/plugin/command.ts`) + `SessionSystemPrompt` guidance: detects changed files via git/explicit paths, computes transitive import blast radius, maps impacted tests across JS/TS (`vitest`, `jest`, `bun test`, `node --test`), Python (`pytest`, `unittest`, `pyright`, `mypy`), Go (`go vet`/`go test`), and Rust (`cargo check`/`cargo test`), runs `plan` (read-only) or `run` (shell-permission gated, Plan-mode guarded), and returns compact failure/typecheck deltas separating impacted errors from pre-existing ones.

### 18. Stateful Model-Based Spec Prover & Counterexample Shrinker (`patches/redcode-spec-guard-v2422.patch`)
- `spec_guard` (`packages/core/src/tool/plugin/spec-guard.ts`) + `/spec` command (`packages/core/src/plugin/command.ts`) + `SessionSystemPrompt` guidance: executes deterministic seeded (`mulberry32`) multi-step state-machine transition sequences, concurrent `Promise.allSettled` race pairs, and idempotency checks against exported JS/TS services/classes while checking user/prototype-pollution invariants at every step, and automatically runs a delta-minimization counterexample shrinker to surface the smallest reproducible failing sequence.

### 19. Differential Behavior Equivalence Prover (`patches/redcode-equiv-check-v2423.patch`)
- `equiv_check` (`packages/core/src/tool/plugin/equiv-check.ts`) + `/equiv` command (`packages/core/src/plugin/command.ts`) + `SessionSystemPrompt` guidance: compares an exported JS/TS function against its `git show <baseRef>:<path>` baseline (or explicit `baselinePath`) across randomized, edge, and explicit inputs in an isolated subprocess, verifying return-value (`deepEqual` with `NaN`/`-0`/`Date`/`RegExp`/`Map`/`Set`), throw/error-type, and input-mutation equivalence plus baseline vs candidate median latency.

### 20. Autonomous Extensions, Multi-Fallback `download_image` & Default Workspace Boundary (`patches/redcode-autonomous-workspace-media-v2424.patch`)
- **`download_image` & `/fetch-image`** (`packages/core/src/tool/plugin/download-image.ts`, `plugin/internal.ts`, `plugin/command.ts`): Downloads verified images inside the active workspace (`assets/images/...`) with strict SSRF IP/DNS/redirect guards, magic-byte validation (`Mime.detectMedia` + ICO/safe SVG), cascading automatically across `url` -> `fallbackUrls` -> `htmlparser2` OpenGraph/meta extraction -> Wikimedia Commons -> Openverse -> `WebSearch.Service` -> non-gated Google Images (respecting CAPTCHA/anti-bot gates immediately).
- **Default Redcode Workspace & Containment** (`packages/util/src/global.ts`, `packages/cli/src/server-process.ts`, `default.ts`, `standalone.ts`, `packages/schema/src/agent.ts`, `packages/core/src/plugin/agent.ts`, `home-memory.ts`): Adds `Global.Path.workspace` (`~/redcode-workspace` / `REDCODE_WORKSPACE_DIR`), defaults service & home-dir launches to `global.workspace`, sets default `external_directory` permission to `"ask"`, removes unconditional `external_directory: allow` from `explore`/`architect`/`reviewer`/`strategist`, while allowing internal Redcode helper dirs (`data/shell`, `data/tool-output`, `config`, `tmp`, `workspace`).
- **Autonomous Skill/MCP/Plugin Calling & `redcode.md`** (`session/system-prompt.ts`, all 5 core prompt `.txt` files, `tool/plugin/skill.ts`, `scripts/rebrand_redcode.py`): Reinforces autonomous on-demand activation of matching skills, connected MCP servers/Code Mode `search(...)`/`list_mcp_resources`, and plugins; syncs `redcode.md` with all 40+ native tools, 14 agents, 16 skills, and 23 `/` commands.
- **CI Publish Fix** (`.github/workflows/build-linux-arm64.yml`): Adds `--draft=false --prerelease=false` and 3-attempt retry loop to `Publish release`.

### 21. Surgical Anti-AI-Telltales Human Craft Polish (`patches/redcode-human-craft-polish-v2425.patch`)
- Tightens human-craft rules across `system.txt`, `gpt.txt`, `gpt-6.2.txt`, `gpt-astra.txt`, `trinity.txt`, `anthropic.txt`, `claude-agent/language-model/system-prompt.ts`, and `session/system-prompt.ts` to eliminate remaining AI telltales (formulaic prose, excessive em-dashes, uniform 3-card grids, cliché placeholder names/metrics like "Acme Corp"/"John Doe"/"Sarah Chen"/"99.9%", and over-wrapped one-use abstractions).

---

## Explicitly Excluded (Do Not Implement Unless Requested)
- `#4` (`@anthropic-ai/sandbox-runtime` / `srt` & blocking Pre/Post/Stop hooks)
- `#7` (Web UI CodeMirror editor / Live Subagent Monitor / screenshot export)

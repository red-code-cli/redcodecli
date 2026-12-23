# RedCode CLI

Terminal and web coding agent for Linux ARM64 (`glibc` and `musl`). Developed by Roshan Hacker.

- **Version:** `2.6.0`
- **Documentation:** [redcode-docs.netlify.app](https://redcode-docs.netlify.app/)
- **Changelog:** [redcode-docs.netlify.app/changelog](https://redcode-docs.netlify.app/changelog/)
- **Releases:** [GitHub Releases](https://github.com/red-code-cli/redcodecli/releases/latest)
- **License:** Proprietary software. All rights reserved.

---

## Install

### npm (recommended)

```sh
npm install -g redcode-cli
```

The installer downloads only the compiled Linux ARM64 binary (no source code is installed on your machine), checks `SHA256SUMS`, detects `glibc` or `musl` automatically, and installs cleanly.

### Direct release tarball (`glibc`)

```sh
BASE="https://github.com/red-code-cli/redcodecli/releases/latest/download"
curl -fsSL -o SHA256SUMS "$BASE/SHA256SUMS"
curl -fsSL -o redcode-linux-arm64.tar.gz "$BASE/redcode-linux-arm64.tar.gz"
sha256sum -c SHA256SUMS --ignore-missing
mkdir -p "$HOME/.local/bin"
tar -xzf redcode-linux-arm64.tar.gz -C "$HOME/.local/bin" redcode
chmod +x "$HOME/.local/bin/redcode"
```

### Alpine / `musl`

```sh
apk add --no-cache libstdc++
BASE="https://github.com/red-code-cli/redcodecli/releases/latest/download"
curl -fsSL -o SHA256SUMS "$BASE/SHA256SUMS"
curl -fsSL -o redcode-linux-arm64-musl.tar.gz "$BASE/redcode-linux-arm64-musl.tar.gz"
sha256sum -c SHA256SUMS --ignore-missing
mkdir -p "$HOME/.local/bin"
tar -xzf redcode-linux-arm64-musl.tar.gz -C "$HOME/.local/bin" redcode
chmod +x "$HOME/.local/bin/redcode"
```

---

## Usage

```sh
redcode                # Launch Terminal UI (defaults to Chat mode)
redcode serve          # Start server and Web UI on http://127.0.0.1:4444
redcode run "task"     # Run a non-interactive prompt
redcode upgrade        # Update to the latest release
redcode service status # Check the background server
redcode debug paths    # Print active config, log, and data directories
```

To update from npm, run `npm install -g redcode-cli@latest`. To uninstall while keeping your workspace and config intact, run `npm uninstall -g redcode-cli`.

Inside the TUI, run `/update` when a new release is available, or `/persistent on` to keep RedCode working through verification until a goal is finished.

---

## Overview

### Modes

- **`chat`** (default): Conversation, technical Q&A, and optional `websearch` on tool-capable models. Files, shell, MCP, skills, and subagents stay disabled.
- **`plan`**: Read-only analysis and planning with `question` for ambiguities.
- **`build`**: Full workspace editing, shell commands, verification, MCP tools, and subagents within configured permissions.

### Highlights in `2.6.0`

- **Internal plugin registry** (`redcode-plugins.ts`) separating custom RedCode tools, hooks, commands, and provider plugins from core wiring.
- **Zero hardcoded engineering skills**: only the live `redcode` docs skill (`redcode.md`) loads by default, alongside your own `.redcode/skills/`, `~/.config/redcode/skills/`, plugins, and MCP skills.
- **Externalized system prompts**: loaded from `.txt` files synced from `v2.6.7`, with clean `chat` isolation.
- **Added tools & plugins**: `cancel`, `persistent` (`/persistent`), `classify`, `redcode.repl` (bounded per-session Code Mode store), `redcode.session.create` / `redcode.session.prompt`, `GatewayDiscoveryPlugin` (`discovery: true`), and default subagent nesting depth `2`.
- **UI/UX**: long agent outputs collapse until tapped, tapping anywhere in the input box focuses and opens the soft keyboard on touch devices, and `@`/`/` mention context rows stay hidden in user messages.

### Defaults

| Setting | Default |
| --- | --- |
| Workspace | `~/redcode-workspace` (`REDCODE_WORKSPACE_DIR`) |
| Server port | `4444` |
| Global config | `~/.config/redcode/redcode.json(c)` |
| Project config | `.redcode/redcode.json(c)` or `redcode.json(c)` |
| CLI/TUI config | `~/.config/redcode/cli.json` (`REDCODE_CLI_CONFIG_CONTENT`) |
| Logs | `~/.local/share/redcode/log/redcode.log` |
| External directory access | Prompt (`external_directory: "ask"`) |

See [redcode-docs.netlify.app](https://redcode-docs.netlify.app/) for full configuration, tool, server, plugin, and changelog documentation.

---

## License

Proprietary software. All rights reserved. Copyright (c) Roshan Hacker.

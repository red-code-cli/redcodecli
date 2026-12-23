# RedCode CLI

**A terminal and web coding agent for Linux ARM64.**

[![Version](https://img.shields.io/badge/version-2.6.0-blue)](https://github.com/red-code-cli/redcodecli/releases/latest)
[![Platform](https://img.shields.io/badge/platform-linux%20arm64-informational)](#requirements)
[![npm](https://img.shields.io/npm/v/redcode-cli?label=npm)](https://www.npmjs.com/package/redcode-cli)
[![License](https://img.shields.io/badge/license-proprietary-lightgrey)](#license)

RedCode CLI is a command-line coding agent for Linux ARM64. It ships three ways to work: an interactive terminal UI, a local web UI served on `127.0.0.1:4444`, and a non-interactive `run` mode you can wire into scripts or CI. It is built by Roshan Hacker and distributed as a compiled binary, so the npm package installs no source code on your machine.

- **Version:** `2.6.0`
- **Platforms:** Linux ARM64, `glibc` and `musl`
- **Documentation:** [redcode-docs.netlify.app](https://redcode-docs.netlify.app/)
- **Changelog:** [redcode-docs.netlify.app/changelog](https://redcode-docs.netlify.app/changelog/)
- **Releases:** [GitHub Releases](https://github.com/red-code-cli/redcodecli/releases/latest)
- **License:** Proprietary. All rights reserved.

---

## Contents

- [Requirements](#requirements)
- [Install](#install)
  - [npm (recommended)](#npm-recommended)
  - [Release tarball (glibc)](#release-tarball-glibc)
  - [Alpine and musl](#alpine-and-musl)
  - [Verify the install](#verify-the-install)
- [Usage](#usage)
  - [Command reference](#command-reference)
  - [Inside the TUI](#inside-the-tui)
- [Modes](#modes)
- [Configuration](#configuration)
  - [Defaults](#defaults)
  - [Environment variables](#environment-variables)
- [What changed in 2.6.0](#what-changed-in-260)
- [Updating and uninstalling](#updating-and-uninstalling)
- [FAQ](#faq)
- [Documentation](#documentation)
- [License](#license)

---

## Requirements

| Item | Requirement |
| --- | --- |
| OS | Linux |
| CPU | ARM64 (aarch64) |
| C library | `glibc` or `musl` (detected automatically by the npm installer) |
| Node.js | Required only for the npm install route |
| Extra package | `libstdc++` on Alpine and other `musl` systems |

x86_64, macOS and Windows builds are not published at this time.

---

## Install

### npm (recommended)

```sh
npm install -g redcode-cli
```

The installer downloads only the compiled Linux ARM64 binary, checks it against `SHA256SUMS`, detects `glibc` or `musl` on its own, and finishes cleanly. No source code is placed on your machine.

### Release tarball (glibc)

Use this when you prefer to skip npm, or want the checksum verified by hand:

```sh
BASE="https://github.com/red-code-cli/redcodecli/releases/latest/download"
curl -fsSL -o SHA256SUMS "$BASE/SHA256SUMS"
curl -fsSL -o redcode-linux-arm64.tar.gz "$BASE/redcode-linux-arm64.tar.gz"
sha256sum -c SHA256SUMS --ignore-missing
mkdir -p "$HOME/.local/bin"
tar -xzf redcode-linux-arm64.tar.gz -C "$HOME/.local/bin" redcode
chmod +x "$HOME/.local/bin/redcode"
```

Make sure `$HOME/.local/bin` is on your `PATH`.

### Alpine and musl

Alpine ships without `libstdc++`, so install it first, then pull the `musl` build:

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

### Verify the install

```sh
redcode --version
redcode debug paths
```

`debug paths` prints the config, log and data directories the binary is actually using, which is the quickest way to confirm you are running the build you think you are.

---

## Usage

```sh
redcode                  # Launch the terminal UI (starts in chat mode)
redcode serve            # Start the server and web UI on http://127.0.0.1:4444
redcode run "task"       # Run a single non-interactive prompt
redcode upgrade          # Update to the latest release
redcode service status   # Check the background server
redcode debug paths      # Print active config, log and data directories
```

### Command reference

| Command | What it does |
| --- | --- |
| `redcode` | Opens the terminal UI in `chat` mode. |
| `redcode serve` | Runs the local server and serves the web UI at `http://127.0.0.1:4444`. |
| `redcode run "<task>"` | Executes one prompt and exits, so it can be used from scripts and CI. |
| `redcode upgrade` | Pulls the latest release in place. |
| `redcode service status` | Reports whether the background server is running. |
| `redcode debug paths` | Prints the active configuration, log and data directories. |

### Inside the TUI

- `/update` — offered when a newer release is available.
- `/persistent on` — keeps RedCode working through verification steps until the goal is finished, instead of stopping at the first attempt.

---

## Modes

RedCode runs in one of three modes. The mode decides how much the agent is allowed to touch.

| Mode | What it allows |
| --- | --- |
| `chat` (default) | Conversation and technical Q&A, plus optional `websearch` on tool-capable models. Files, shell, MCP, skills and subagents stay disabled. |
| `plan` | Read-only analysis and planning. Uses `question` to resolve ambiguities before proposing a plan. |
| `build` | Full workspace editing, shell commands, verification, MCP tools and subagents, all bounded by the permissions you configure. |

`chat` is the safe default: it answers questions without reaching into your files or shell. Move to `plan` when you want analysis without edits, and to `build` when you want changes made.

---

## Configuration

### Defaults

| Setting | Default |
| --- | --- |
| Workspace | `~/redcode-workspace` |
| Server port | `4444` |
| Global config | `~/.config/redcode/redcode.json(c)` |
| Project config | `.redcode/redcode.json(c)` or `redcode.json(c)` |
| CLI / TUI config | `~/.config/redcode/cli.json` |
| Logs | `~/.local/share/redcode/log/redcode.log` |
| External directory access | Prompt (`external_directory: "ask"`) |

Project config takes the place of global config when present, so you can pin settings per repository. Both `.json` and `.jsonc` are accepted, and `.jsonc` lets you leave comments in the file.

### Environment variables

| Variable | Purpose |
| --- | --- |
| `REDCODE_WORKSPACE_DIR` | Overrides the workspace directory. |
| `REDCODE_CLI_CONFIG_CONTENT` | Supplies CLI/TUI config inline, useful in containers and CI. |

---

## What changed in 2.6.0

- **Plugin registry.** An internal `redcode-plugins.ts` registry separates custom RedCode tools, hooks, commands and provider plugins from the core wiring.
- **No hardcoded engineering skills.** Only the live `redcode` docs skill (`redcode.md`) loads by default, alongside your own `.redcode/skills/`, `~/.config/redcode/skills/`, plugins and MCP skills.
- **Externalized system prompts.** Prompts load from `.txt` files, with `chat` kept isolated.
- **New tools and plugins.** `cancel`, `persistent` (`/persistent`), `classify`, `redcode.repl` (a bounded per-session Code Mode store), `redcode.session.create` and `redcode.session.prompt`, plus `GatewayDiscoveryPlugin` (`discovery: true`). Default subagent nesting depth is now `2`.
- **UI and UX.** Long agent output collapses until tapped, tapping anywhere in the input box focuses it and opens the soft keyboard on touch devices, and `@` / `/` mention context rows stay hidden in user messages.

Full release history: [changelog](https://redcode-docs.netlify.app/changelog/).

---

## Updating and uninstalling

If you installed through npm:

```sh
npm install -g redcode-cli@latest   # update
npm uninstall -g redcode-cli        # remove the binary, keep your workspace and config
```

If you installed through a tarball, use `redcode upgrade`, or repeat the tarball steps with the new release.

Uninstalling leaves `~/redcode-workspace`, `~/.config/redcode` and your logs untouched, so a reinstall picks up where you left off.

---

## FAQ

**What is RedCode CLI?**
RedCode CLI is a command-line coding agent for Linux ARM64. It provides a terminal UI, a local web UI on port `4444`, and a non-interactive `run` mode for scripted use.

**Which platforms are supported?**
Linux on ARM64 (aarch64), for both `glibc` and `musl` systems. There are no x86_64, macOS or Windows builds at this time.

**Does the npm package contain the source code?**
No. The installer downloads only the compiled Linux ARM64 binary and verifies it against `SHA256SUMS`. No source code is installed on your machine.

**How do I know whether I need the glibc or musl build?**
You usually do not have to choose. The npm installer detects it. If you install from a tarball, use `redcode-linux-arm64.tar.gz` on standard distributions and `redcode-linux-arm64-musl.tar.gz` on Alpine and other `musl` systems, and install `libstdc++` there first.

**What is the difference between chat, plan and build?**
`chat` answers questions with files, shell, MCP, skills and subagents switched off. `plan` reads and analyses without editing. `build` edits the workspace, runs shell commands, verifies results and can call MCP tools and subagents within your configured permissions.

**Where does RedCode store its configuration and logs?**
Global config in `~/.config/redcode/redcode.json(c)`, project config in `.redcode/redcode.json(c)` or `redcode.json(c)`, CLI/TUI config in `~/.config/redcode/cli.json`, logs in `~/.local/share/redcode/log/redcode.log`, and workspaces in `~/redcode-workspace` unless overridden. Run `redcode debug paths` to see the resolved values.

**How do I update RedCode?**
Run `redcode upgrade`, or `npm install -g redcode-cli@latest` for an npm install. Inside the TUI, `/update` appears when a newer release exists.

**How do I uninstall without losing my work?**
Run `npm uninstall -g redcode-cli`. Your workspace, config and logs are kept.

**Can RedCode reach directories outside the workspace?**
Not silently. External directory access is set to `"ask"`, so it prompts before leaving the workspace.

**Is RedCode CLI open source?**
No. It is proprietary software, all rights reserved. Documentation is public at [redcode-docs.netlify.app](https://redcode-docs.netlify.app/).

---

## Documentation

| Topic | Link |
| --- | --- |
| Full documentation | [redcode-docs.netlify.app](https://redcode-docs.netlify.app/) |
| Configuration reference | [redcode-docs.netlify.app](https://redcode-docs.netlify.app/) |
| Server and tools | [redcode-docs.netlify.app](https://redcode-docs.netlify.app/) |
| Changelog | [redcode-docs.netlify.app/changelog](https://redcode-docs.netlify.app/changelog/) |
| Latest release | [GitHub Releases](https://github.com/red-code-cli/redcodecli/releases/latest) |

---

## License

Proprietary software. All rights reserved.

Copyright (c) Roshan Hacker.

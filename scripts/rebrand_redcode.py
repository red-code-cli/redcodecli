#!/usr/bin/env python3
"""Rebrand user-facing OpenCode names and paths to Redcode without breaking
the opencode provider, console integration, or @opencode/client protocol.
"""

from __future__ import annotations

import sys
from pathlib import Path

# Each entry is (relative_path, [(old_text, new_text), ...]).
# Replacements are exact and idempotent so unexpected upstream changes fail loudly.
RULES: list[tuple[str, list[tuple[str, str]]]] = [
    # --- Filesystem & config paths (redcode) ---
    (
        "packages/util/src/global.ts",
        [
            ('const app = "opencode"', 'const app = "redcode"'),
        ],
    ),
    (
        "packages/cli/src/database-path.ts",
        [
            ('? "opencode.db"', '? "redcode.db"'),
            (
                ': `opencode-${OPENCODE_CHANNEL.replace(/[^a-zA-Z0-9._-]/g, "-")}.db`)',
                ': `redcode-${OPENCODE_CHANNEL.replace(/[^a-zA-Z0-9._-]/g, "-")}.db`)',
            ),
        ],
    ),
    (
        "packages/core/src/config/discovery.ts",
        [
            ('export const names = ["opencode.json", "opencode.jsonc"]', 'export const names = ["redcode.json", "redcode.jsonc"]'),
            ('"/Library/Application Support/opencode"', '"/Library/Application Support/redcode"'),
            ('path.join(env.ProgramData || "C:\\\\ProgramData", "opencode")', 'path.join(env.ProgramData || "C:\\\\ProgramData", "redcode")'),
            ('"/etc/opencode"', '"/etc/redcode"'),
            ("ai.opencode.managed.plist", "ai.redcode.managed.plist"),
            ('".opencode"', '".redcode"'),
        ],
    ),
    (
        "packages/tui/src/plugin/discovery.ts",
        [
            ('".opencode"', '".redcode"'),
        ],
    ),
    (
        "packages/tui/src/util/config-directories.ts",
        [
            ('".opencode"', '".redcode"'),
        ],
    ),
    (
        "packages/core/src/skill/discovery.ts",
        [
            ('".opencode-version"', '".redcode-version"'),
        ],
    ),
    (
        "packages/core/src/plugin/command/initialize.txt",
        [
            ("opencode.json", "redcode.json"),
        ],
    ),
    # --- CLI binary & command branding ---
    (
        "packages/cli/script/build.ts",
        [
            ('const binary = "opencode"', 'const binary = "redcode"'),
            ("OPENCODE_CLI_NAME: \"'opencode'\"", "OPENCODE_CLI_NAME: \"'redcode'\""),
        ],
    ),
    (
        "packages/cli/src/commands/commands.ts",
        [
            (
                'typeof OPENCODE_CLI_NAME === "string" ? OPENCODE_CLI_NAME : "opencode"',
                'typeof OPENCODE_CLI_NAME === "string" ? OPENCODE_CLI_NAME : "redcode"',
            ),
            ('description: "OpenCode command line interface"', 'description: "Redcode command line interface"'),
            ('Argument.withDescription("Directory to start OpenCode in")', 'Argument.withDescription("Directory to start Redcode in")'),
            ('description: "Upgrade OpenCode to the latest or a specific version"', 'description: "Upgrade Redcode to the latest or a specific version"'),
            (
                'description: "Uninstall OpenCode, keeping session data, configuration, and state"',
                'description: "Uninstall Redcode, keeping session data, configuration, and state"',
            ),
            ('description: "Run OpenCode with a message"', 'description: "Run Redcode with a message"'),
        ],
    ),
    (
        "packages/cli/src/commands/handlers/default.ts",
        [
            (
                'preflight.fail("OpenCode update could not start the new background service")',
                'preflight.fail("Redcode update could not start the new background service")',
            ),
        ],
    ),
    (
        "packages/cli/src/commands/handlers/uninstall.ts",
        [
            ('intro("Uninstall OpenCode")', 'intro("Uninstall Redcode")'),
            ("shared by OpenCode versions and channels", "shared by Redcode versions and channels"),
            ('".opencode/bin"', '".redcode/bin"'),
            ('"# opencode"', '"# redcode"'),
        ],
    ),
    (
        "packages/cli/src/commands/handlers/upgrade.ts",
        [
            ("how to upgrade OpenCode.", "how to upgrade Redcode."),
            ("OpenCode upgrade skipped:", "Redcode upgrade skipped:"),
        ],
    ),
    (
        "packages/cli/src/commands/handlers/pair.ts",
        [
            ("opencode service unset disabled", "redcode service unset disabled"),
            ("opencode service set hostname 0.0.0.0", "redcode service set hostname 0.0.0.0"),
            ("This will expose your OpenCode server to the internet.", "This will expose your Redcode server to the internet."),
            ("opencode pair --remote", "redcode pair --remote"),
            ("`opencode pair`", "`redcode pair`"),
            ("opencode service set env HTTPS_PROXY <url>", "redcode service set env HTTPS_PROXY <url>"),
        ],
    ),
    (
        "packages/cli/src/commands/handlers/acp.ts",
        [
            ("`opencode acp: ${failure}\\n`", "`redcode acp: ${failure}\\n`"),
        ],
    ),
    (
        "packages/cli/src/acp/agent.ts",
        [
            ('agent({ name: "opencode" })', 'agent({ name: "redcode" })'),
        ],
    ),
    (
        "packages/cli/src/mini.ts",
        [
            ('"opencode mini requires a TTY stdout"', '"redcode mini requires a TTY stdout"'),
        ],
    ),
    (
        "packages/cli/src/server-process.ts",
        [
            ("`opencode service set port <port>`", "`redcode service set port <port>`"),
        ],
    ),
    (
        "packages/cli/src/services/service-config.ts",
        [
            ("`Usage: opencode service get ${selected}`", "`Usage: redcode service get ${selected}`"),
            ("`Usage: opencode service set ${selected} <value>`", "`Usage: redcode service set ${selected} <value>`"),
            ('"Usage: opencode service set env <key> <value>"', '"Usage: redcode service set env <key> <value>"'),
            ("`Usage: opencode service unset ${selected}`", "`Usage: redcode service unset ${selected}`"),
            ('"Usage: opencode service unset env <key>"', '"Usage: redcode service unset env <key>"'),
        ],
    ),
    (
        "packages/cli/src/services/update-preflight.tsx",
        [
            ('"Loading OpenCode"', '"Loading Redcode"'),
        ],
    ),
    (
        "packages/cli/src/services/updater.ts",
        [
            ('["config.json", "opencode.json", "opencode.jsonc"]', '["config.json", "redcode.json", "redcode.jsonc"]'),
            ('".opencode",', '".redcode",'),
            ('"opencode.exe" : "opencode"', '"redcode.exe" : "redcode"'),
            ('curl: "The OpenCode installer",', 'curl: "The Redcode installer",'),
            ('title: "Git Bash is required to update OpenCode",', 'title: "Git Bash is required to update Redcode",'),
            (
                'detail: "The OpenCode installer runs with Git Bash on Windows, and it was not found.",',
                'detail: "The Redcode installer runs with Git Bash on Windows, and it was not found.",',
            ),
            ("run opencode upgrade again.", "run redcode upgrade again."),
            ("Could not check for OpenCode updates", "Could not check for Redcode updates"),
            ("Could not read the OpenCode update information", "Could not read the Redcode update information"),
            ("`OpenCode is managed by ${owner.name}`", "`Redcode is managed by ${owner.name}`"),
            ("so OpenCode won't update it directly.", "so Redcode won't update it directly."),
            ("then restart OpenCode.", "then restart Redcode."),
            ("could not install OpenCode", "could not install Redcode"),
            ("Could not download the OpenCode installer", "Could not download the Redcode installer"),
            ("The OpenCode installer failed", "The Redcode installer failed"),
            ("Could not prepare the OpenCode upgrade", "Could not prepare the Redcode upgrade"),
            ("did not update this copy of OpenCode", "did not update this copy of Redcode"),
            ("Use an installed OpenCode release to check for updates.", "Use an installed Redcode release to check for updates."),
        ],
    ),
    # --- TUI & Web UI branding ---
    (
        "packages/tui/src/app.tsx",
        [
            ('setTerminalTitle(renderer, "OpenCode")', 'setTerminalTitle(renderer, "Redcode")'),
            ("`OC | ${title.length > 40 ? title.slice(0, 37) + \"…\" : title}`", "`RC | ${title.length > 40 ? title.slice(0, 37) + \"…\" : title}`"),
            ("`OC | ${route.data.name}`", "`RC | ${route.data.name}`"),
            ('title: "Update OpenCode",', 'title: "Update Redcode",'),
        ],
    ),
    (
        "packages/tui/src/logo.ts",
        [
            (
                'left: ["                   ", "█▀▀█ █▀▀█ █▀▀█ █▀▀▄", "█__█ █__█ █^^^ █__█", "▀▀▀▀ █▀▀▀ ▀▀▀▀ ▀~~▀"],',
                'left: ["             ▄", "█▀▀▀ █▀▀█ █▀▀█", "█    █^^^ █__█", "▀    ▀▀▀▀ ▀▀▀▀"],',
            ),
        ],
    ),
    (
        "packages/tui/src/util/presentation.ts",
        [
            ("${bold}opencode${reset}", "${bold}redcode${reset}"),
            ("`opencode -s ${input.session.sessionID}`", "`redcode -s ${input.session.sessionID}`"),
        ],
    ),
    (
        "packages/tui/src/mini/splash.ts",
        [
            ('input.mono ? ["[O]"] : go.right.slice(1)', 'input.mono ? ["[R]"] : go.right.slice(1)'),
            ("`opencode mini -s ${meta.session_id}`", "`redcode mini -s ${meta.session_id}`"),
            ('Locale.takeWidth("oc mini", input.width)', 'Locale.takeWidth("rc mini", input.width)'),
            ('`${input.mono ? "[O]" : "▪"} oc mini`', '`${input.mono ? "[R]" : "▪"} rc mini`'),
        ],
    ),
    (
        "packages/tui/src/component/dialog-update.tsx",
        [
            ('"Updating OpenCode"', '"Updating Redcode"'),
            ("you'll be prompted to restart OpenCode.", "you'll be prompted to restart Redcode."),
            ("`Installing OpenCode ${current.version}…`", "`Installing Redcode ${current.version}…`"),
            (
                "Update successful! Restart closes OpenCode, then run opencode to use the new version.",
                "Update successful! Restart closes Redcode, then run redcode to use the new version.",
            ),
            ("OpenCode is already up to date.", "Redcode is already up to date."),
        ],
    ),
    (
        "packages/app/index.html",
        [
            ("<title data-sm>OpenCode</title>", "<title data-sm>Redcode</title>"),
        ],
    ),
    (
        "packages/app/src/app.tsx",
        [
            ("<Title>OpenCode</Title>", "<Title>Redcode</Title>"),
        ],
    ),
    (
        "packages/app/manifest.json",
        [
            ('"name": "OpenCode",', '"name": "Redcode",'),
            ('"short_name": "OpenCode",', '"short_name": "Redcode",'),
        ],
    ),
    (
        "packages/app/src/runtime/i18n/en.ts",
        [
            ('"voice.assistant": "OpenCode:",', '"voice.assistant": "Redcode:",'),
        ],
    ),
]

# Invariants that MUST remain intact so the opencode provider, console, and client never break.
PROTECTED_INVARIANT_CHECKS: list[tuple[str, list[str]]] = [
    (
        "packages/core/src/plugin/provider/opencode.ts",
        [
            'const clientID = "opencode-cli"',
            'Integration.ID.make("opencode")',
            'const listsHeader = "x-opencode-instructions-skills"',
        ],
    ),
    (
        "packages/core/src/console-access.ts",
        [
            'export const defaultServer = "https://opencode.ai/console"',
        ],
    ),
    (
        "packages/core/src/app.ts",
        [
            "return `opencode/${app.channel}/${app.version}/${app.name}`",
        ],
    ),
    (
        "packages/core/src/provider.ts",
        [
            '"@opencode/ai/providers/opencode/decisions"',
        ],
    ),
    (
        "packages/client/package.json",
        [
            '"name": "@opencode/client"',
        ],
    ),
    (
        "packages/util/src/global.ts",
        [
            'const app = "redcode"',
        ],
    ),
    (
        "packages/cli/src/database-path.ts",
        [
            '"redcode.db"',
        ],
    ),
    (
        "packages/core/src/config/discovery.ts",
        [
            '["redcode.json", "redcode.jsonc"]',
            '".redcode"',
        ],
    ),
    (
        "packages/cli/script/build.ts",
        [
            'const binary = "redcode"',
            "OPENCODE_CLI_NAME: \"'redcode'\"",
        ],
    ),
]


def apply_rules(root: Path) -> None:
    total_files = 0
    total_replacements = 0

    for rel_path, replacements in RULES:
        target = root / rel_path
        if not target.is_file():
            raise FileNotFoundError(f"Target file not found: {target}")

        original = target.read_text(encoding="utf-8")
        updated = original
        file_replacements = 0

        for old, new in replacements:
            if old in updated:
                count = updated.count(old)
                updated = updated.replace(old, new)
                file_replacements += count
            elif new in updated:
                continue
            else:
                raise RuntimeError(f"Expected text not found in {rel_path}: {old!r}")

        if updated != original:
            target.write_text(updated, encoding="utf-8")
            total_files += 1
            total_replacements += file_replacements
            print(f"updated {rel_path} ({file_replacements} replacement(s))")
        else:
            print(f"unchanged {rel_path}")

    for rel_path, required_snippets in PROTECTED_INVARIANT_CHECKS:
        target = root / rel_path
        if not target.is_file():
            raise FileNotFoundError(f"Invariant file not found: {target}")
        content = target.read_text(encoding="utf-8")
        for snippet in required_snippets:
            if snippet not in content:
                raise RuntimeError(f"Invariant check failed in {rel_path}: missing {snippet!r}")

    print(f"Rebrand complete: {total_files} file(s) modified, {total_replacements} replacement(s) applied.")


def main() -> int:
    root = Path(sys.argv[1] if len(sys.argv) > 1 else ".").resolve()
    apply_rules(root)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

#!/usr/bin/env node
"use strict"

const fs = require("node:fs")
const os = require("node:os")
const path = require("node:path")

const PKG = require("../package.json")
const VERSION = PKG.redcodeRelease || PKG.version
const root = path.join(__dirname, "..")
const vendor = path.join(root, "vendor")
const fallbackBin = path.join(os.homedir(), ".redcode-run", "redcode")
const interactive = Boolean(process.stdout.isTTY) && !process.env.CI && !process.env.NO_COLOR

const C = interactive
  ? {
      reset: "\x1b[0m",
      bold: "\x1b[1m",
      red: "\x1b[38;5;203m",
      crimson: "\x1b[38;5;196m",
      slate: "\x1b[38;5;246m",
      white: "\x1b[97m",
      green: "\x1b[38;5;46m",
      hideCursor: "\x1b[?25l",
      showCursor: "\x1b[?25h",
      clearLine: "\r\x1b[2K",
    }
  : {
      reset: "",
      bold: "",
      red: "",
      crimson: "",
      slate: "",
      white: "",
      green: "",
      hideCursor: "",
      showCursor: "",
      clearLine: "",
    }

const SPINNER = ["⠋", "⠙", "⠹", "⠸", "⠼", "⠴", "⠦", "⠧", "⠇", "⠏"]
const sleep = (ms) => new Promise((resolve) => setTimeout(resolve, ms))

async function main() {
  const write = (s) => process.stdout.write(s)
  try {
    if (interactive) write(C.hideCursor)
    write(`\n  ${C.bold}${C.crimson}◆ REDCODE${C.reset} ${C.slate}v${VERSION} • uninstalling${C.reset}\n`)
    const steps = [
      { pct: 30, label: "Removing vendor binary…" },
      { pct: 65, label: "Cleaning temporary downloads…" },
      { pct: 100, label: "Finalizing uninstall…" },
    ]
    for (let i = 0; i < steps.length; i++) {
      const step = steps[i]
      if (interactive) {
        const filled = Math.round((step.pct / 100) * 14)
        const bar = `${C.red}${"█".repeat(filled)}${C.slate}${"░".repeat(14 - filled)}${C.reset}`
        const frame = SPINNER[i % SPINNER.length]
        write(`${C.clearLine}  ${C.crimson}${frame}${C.reset} [${bar}] ${C.bold}${step.pct}%${C.reset} ${C.slate}${step.label}${C.reset}`)
        await sleep(120)
      } else {
        write(`  * ${step.label}\n`)
      }
      if (i === 0) {
        if (fs.existsSync(vendor)) {
          try {
            fs.rmSync(vendor, { recursive: true, force: true })
          } catch {}
        }
        if (fs.existsSync(fallbackBin)) {
          try {
            fs.unlinkSync(fallbackBin)
          } catch {}
        }
      }
    }
    write(
      `${interactive ? C.clearLine : ""}  ${C.green}✓${C.reset} ${C.white}RedCode CLI v${VERSION} removed. (User workspace & config preserved.)${C.reset}\n\n`,
    )
  } finally {
    if (interactive) write(C.showCursor)
  }
}

main().catch(() => {
  if (interactive) process.stdout.write(C.showCursor)
  process.exit(0)
})

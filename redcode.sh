#!/usr/bin/env bash
# Redcode runner — binary lives on the SD card, runs from a cached copy (SD card is noexec).
#   bash redcode.sh            -> TUI
#   bash redcode.sh serve      -> web UI at http://127.0.0.1:4097 (4096 is the system service)
#   bash redcode.sh run "hi"   -> one-shot prompt
#   bash redcode.sh install    -> fetch/verify only, no launch
set -euo pipefail

TAG="v2.4.3"
REPO="red-code-cli/redcodecli"
SD="${REDCODE_SD:-/sdcard/Redcode/v2.4.3}"
SRC="$SD/redcode"
RUN="${REDCODE_RUN_DIR:-$HOME/.redcode-run}"
BIN="$RUN/redcode"
BASE="https://github.com/$REPO/releases/download/$TAG"

[ "$(uname -m)" = "aarch64" ] || echo "warning: linux-arm64 build only, host is $(uname -m)" >&2

if [ ! -s "$SRC" ]; then
  echo "==> $SRC missing, downloading"
  mkdir -p "$SD" && cd "$SD"
  curl -fsSL --retry 10 --retry-delay 2 -o SHA256SUMS "$BASE/SHA256SUMS"
  curl -fL --retry 30 --retry-all-errors --retry-delay 2 --speed-limit 1000 --speed-time 60 \
       -C - -o opencode-linux-arm64.tar.gz "$BASE/opencode-linux-arm64.tar.gz"
  sha256sum -c SHA256SUMS --ignore-missing
  tar -xzf opencode-linux-arm64.tar.gz
  mv -f opencode redcode
  chmod +x redcode
  rm -f opencode-linux-arm64.tar.gz
fi

# SD card is mounted noexec, so exec from an internal copy.
if [ ! -x "$BIN" ] || [ "$(stat -c %s "$BIN" 2>/dev/null || echo 0)" != "$(stat -c %s "$SRC")" ]; then
  echo "==> syncing binary to $BIN"
  mkdir -p "$RUN"
  cp -f "$SRC" "$BIN"
  chmod +x "$BIN"
fi

case "${1:-tui}" in
  install) echo "==> $("$BIN" --version)  ($BIN)"; exit 0 ;;
  serve)   shift || true; exec "$BIN" --standalone serve --port "${PORT:-4097}" --hostname 127.0.0.1 "$@" ;;
  run)     shift || true; exec "$BIN" --standalone run "$@" ;;
  tui|"")  exec "$BIN" --standalone ;;
  *)       exec "$BIN" "$@" ;;
esac

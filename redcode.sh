#!/usr/bin/env bash
# Redcode runner — binary is stored on the SD card, executed from a cached copy (SD is noexec).
# Redcode uses port 4444 by default and its own service file, so official opencode can run alongside.
#   bash redcode.sh            -> TUI
#   bash redcode.sh serve      -> web UI at http://127.0.0.1:4444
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

fetch() {
  echo "==> fetching $TAG into $SD"
  mkdir -p "$SD" && cd "$SD"
  curl -fsSL --retry 10 --retry-delay 2 -o SHA256SUMS.new "$BASE/SHA256SUMS" && mv SHA256SUMS.new SHA256SUMS
  curl -fL --retry 30 --retry-all-errors --retry-delay 2 --speed-limit 1000 --speed-time 60 \
       -C - -o opencode-linux-arm64.tar.gz "$BASE/opencode-linux-arm64.tar.gz"
  sha256sum -c SHA256SUMS --ignore-missing
  tar -xzf opencode-linux-arm64.tar.gz
  mv -f opencode redcode
  chmod +x redcode
  rm -f opencode-linux-arm64.tar.gz
  curl -fsSL --retry 5 -o BUILD-INFO.txt "$BASE/BUILD-INFO.txt" || true
}

# Refresh when the release was rebuilt (same tag, new build timestamp).
LATEST="$(curl -fsSL --retry 5 --max-time 20 "$BASE/BUILD-INFO.txt" 2>/dev/null | grep -m1 '^built-at:' || true)"
LOCAL="$(grep -m1 '^built-at:' "$SD/BUILD-INFO.txt" 2>/dev/null || true)"
if [ ! -s "$SRC" ] || { [ -n "$LATEST" ] && [ "$LATEST" != "$LOCAL" ]; }; then
  fetch
fi

# SD card is noexec, so run from an internal copy; refresh it when the SD binary changed.
if [ ! -x "$BIN" ] || [ "$(stat -c %s "$BIN" 2>/dev/null || echo 0)" != "$(stat -c %s "$SRC")" ]; then
  echo "==> syncing binary to $BIN"
  mkdir -p "$RUN"
  cp -f "$SRC" "$BIN"
  chmod +x "$BIN"
fi

case "${1:-tui}" in
  install) echo "==> $("$BIN" --version)  ($BIN)"; exit 0 ;;
  serve)   shift || true; exec "$BIN" --standalone serve ${PORT:+--port "$PORT"} --hostname 127.0.0.1 "$@" ;;
  run)     shift || true; exec "$BIN" --standalone run "$@" ;;
  tui|"")  exec "$BIN" --standalone ;;
  *)       exec "$BIN" "$@" ;;
esac

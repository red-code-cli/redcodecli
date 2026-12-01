#!/usr/bin/env bash
# Redcode one-click launcher (linux-arm64).
#   bash run.sh            -> install if needed, then TUI
#   bash run.sh install    -> install/verify only
#   bash run.sh serve      -> web UI at http://127.0.0.1:4096
#   bash run.sh run "hi"   -> one-shot prompt (no TUI)
set -euo pipefail

TAG="v2.4.3"
REPO="red-code-cli/redcodecli"
DIR="${REDCODE_DIR:-$HOME/.redcode}"
BASE="https://github.com/$REPO/releases/download/$TAG"
BIN="$DIR/opencode"

[ "$(uname -m)" = "aarch64" ] || echo "warning: release is linux-arm64 only, host is $(uname -m)" >&2

if [ ! -x "$BIN" ] || [ "$("$BIN" --version 2>/dev/null || true)" != "opencode $TAG" ]; then
  echo "==> fetching $TAG"
  mkdir -p "$DIR" && cd "$DIR"
  curl -fL --retry 6 --retry-all-errors --retry-delay 3 -o opencode.tar.gz "$BASE/opencode-linux-arm64.tar.gz"
  curl -fL --retry 6 --retry-all-errors --retry-delay 3 -o SHA256SUMS "$BASE/SHA256SUMS"
  echo "==> verifying sha256"
  sha256sum -c SHA256SUMS --ignore-missing
  tar -xzf opencode.tar.gz
  chmod +x opencode
  rm -f opencode.tar.gz
fi
echo "==> $("$BIN" --version)  ($BIN)"

case "${1:-tui}" in
  install) exit 0 ;;
  serve)   shift || true; exec "$BIN" serve --port "${PORT:-4096}" --hostname 127.0.0.1 "$@" ;;
  run)     shift || true; exec "$BIN" --standalone run "$@" ;;
  tui|"")  exec "$BIN" --standalone ;;
  *)       exec "$BIN" "$@" ;;
esac

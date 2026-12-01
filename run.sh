#!/usr/bin/env bash
# Redcode one-click launcher (linux-arm64).
#   bash run.sh              -> install if needed, then TUI
#   bash run.sh install      -> install/verify only
#   bash run.sh serve        -> web UI at http://127.0.0.1:4096
#   bash run.sh run "hi"     -> one-shot prompt (no TUI)
# Env: REDCODE_DIR (default ~/.redcode), REDCODE_TARBALL=/path/to/opencode-linux-arm64.tar.gz (offline)
set -euo pipefail

TAG="v2.4.3"
REPO="red-code-cli/redcodecli"
DIR="${REDCODE_DIR:-$HOME/.redcode}"
BASE="https://github.com/$REPO/releases/download/$TAG"
BIN="$DIR/opencode"

[ "$(uname -m)" = "aarch64" ] || echo "warning: release is linux-arm64 only, host is $(uname -m)" >&2

if [ ! -x "$BIN" ] || [ "$("$BIN" --version 2>/dev/null || true)" != "opencode $TAG" ]; then
  mkdir -p "$DIR" && cd "$DIR"
  if [ -n "${REDCODE_TARBALL:-}" ]; then
    echo "==> using local tarball $REDCODE_TARBALL"
    cp -f "$REDCODE_TARBALL" opencode.tar.gz
  elif [ ! -s opencode.tar.gz ] || [ "$(stat -c %s opencode.tar.gz)" -lt 120000000 ]; then
    echo "==> downloading $TAG (resumable)"
    curl -fsSL --retry 10 --retry-delay 2 -o SHA256SUMS "$BASE/SHA256SUMS?ts=$(date +%s)"
    # -C - resumes a partial file; --speed-limit aborts stalled connections so --retry can restart.
    curl -fL --retry 30 --retry-all-errors --retry-delay 2 \
         --speed-limit 1000 --speed-time 60 -C - \
         -o opencode.tar.gz "$BASE/opencode-linux-arm64.tar.gz"
  fi
  echo "==> verifying sha256"
  sha256sum -c SHA256SUMS --ignore-missing || { rm -f opencode.tar.gz; echo "checksum mismatch - deleted partial file, rerun" >&2; exit 1; }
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

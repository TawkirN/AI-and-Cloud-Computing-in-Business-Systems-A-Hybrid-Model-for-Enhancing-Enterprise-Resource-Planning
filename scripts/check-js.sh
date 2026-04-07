#!/usr/bin/env bash
set -euo pipefail

NODE_BIN="${NODE_BIN:-node}"

if ! command -v "$NODE_BIN" >/dev/null 2>&1; then
  echo "JavaScript check skipped: node not found" >&2
  exit 1
fi

"$NODE_BIN" --check docs/script.js

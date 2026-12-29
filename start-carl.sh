#!/usr/bin/env bash
set -euo pipefail

DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
CLI="$DIR/build/bin/llama-cli"
MODEL="$DIR/SmolLM2-360M-Instruct-Q4_K_M.gguf"

[[ -x "$CLI" ]] || { echo "Can't find executable: $CLI" >&2; exit 1; }
[[ -f "$MODEL" ]] || { echo "Can't find model: $MODEL" >&2; exit 1; }

exec "$CLI" -m "$MODEL" -c 1024 -t 2 "$@"

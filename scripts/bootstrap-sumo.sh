#!/usr/bin/env bash
set -euo pipefail
project_root="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
export RIKISHI_ROOT="$project_root"
source "$project_root/scripts/env.sh"
cd "$project_root"
exec uv run --locked --no-sync python scripts/runtime-bootstrap.py "$@"

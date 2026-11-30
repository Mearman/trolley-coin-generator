#!/usr/bin/env bash
# Copy the working tree to a build host and run a command there. Usage: spike/on-host.sh HOST COMMAND...
set -euo pipefail
host=$1
shift
root=$(git rev-parse --show-toplevel)
remote="Developer/Mearman/trolley-coin-generator-runs/$(basename "$root")"
ssh "$host" "mkdir -p '${remote:?}'"
rsync -a --delete --exclude .venv --exclude .git --exclude '*_cache' --exclude build "${root:?}/" "$host:${remote:?}/"
ssh "$host" "cd '${remote:?}' && PATH=\$HOME/.local/share/mise/shims:\$HOME/.local/bin:\$PATH $*"

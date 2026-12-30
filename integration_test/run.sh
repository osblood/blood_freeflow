#!/usr/bin/env bash
# The service that runs here, through hero_router, with components of hero_proc and blood_planner. First: make run.
# What it makes begins with test_ and is taken away again, also when something is wrong.
set -euo pipefail
cd "$(dirname "$0")/.."
PATH="$HOME/.local/blood:$PATH"
BIN="${BIN:-$HOME/hero/bin}"
blood build freeflow_integration.main -o target/freeflow_integration >/dev/null
trap 'target/freeflow_integration clean || true' EXIT
echo "a session"
target/freeflow_integration begin
echo "the service begins again"
"$BIN/hfreeflow" --restart >/dev/null
for _ in $(seq 100); do "$BIN/hfreeflow" --health >/dev/null 2>&1 && break; sleep 0.1; done
target/freeflow_integration go_on
echo "all is well"

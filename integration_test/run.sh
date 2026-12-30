#!/usr/bin/env bash
# The service that runs here, through hero_router, with components of hero_proc and blood_planner. First: make run.
# What it makes begins with test_ and is taken away again, also when something is wrong.
set -euo pipefail
cd "$(dirname "$0")/.."
PATH="$HOME/.local/blood:$PATH"
BIN="${BIN:-$HOME/hero/bin}"
blood build freeflow_integration.main -o target/freeflow_integration >/dev/null
trap 'target/freeflow_integration clean || true' EXIT
answers() { for _ in $(seq 100); do "$BIN/hfreeflow" --health >/dev/null 2>&1 && return; sleep 0.1; done; echo "it does not answer in 10 s"; return 1; }

echo "strangers"
target/freeflow_integration stranger
echo "a session"
target/freeflow_integration begin
echo "a session in which the program fails, twice"
BIN="$BIN" python3 integration_test/guard.py
echo "the first session goes on after that"
target/freeflow_integration typed
echo "the service begins again"
"$BIN/hfreeflow" --restart >/dev/null
answers
target/freeflow_integration go_on
echo "all is well"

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
pid_of() { "$BIN/hero_proc" service ps hfreeflow --format json | python3 -c 'import json,sys; print(next((x["job"]["pid"] for x in json.load(sys.stdin) if x["job"]["status"] == "running"), ""))'; }

echo "strangers"
target/freeflow_integration stranger
echo "a session"
target/freeflow_integration begin
echo "the program is killed, as when it fails in the middle of something"
old=$(pid_of)
[ -n "$old" ] || { echo "hero_proc does not run hfreeflow: no process to kill"; exit 1; }
kill -ABRT "$old"
for _ in $(seq 100); do new=$(pid_of); [ -n "$new" ] && [ "$new" != "$old" ] && break; sleep 0.1; done
[ -n "$new" ] && [ "$new" != "$old" ] || { echo "hero_proc did not start it again in 10 s"; exit 1; }
answers
echo "  hero_proc started it again: process $old is $new now"
target/freeflow_integration typed
echo "the service begins again"
"$BIN/hfreeflow" --restart >/dev/null
answers
target/freeflow_integration go_on
echo "all is well"

#!/usr/bin/env bash
# The window on the service that runs here, about a minute: make app-test PICTURES=<folder>
set -e
cd "$(dirname "$0")/.."
ui/test/window_test.py target/hfreeflow_ui ${PICTURES:-}

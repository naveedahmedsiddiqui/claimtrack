#!/bin/sh
set -eu
# Post-run deterministic checks. This script does not invoke an AI agent.
cd "$(dirname "$0")/.."
python3 scripts/test.py
python3 scripts/check.py
printf '%s\n' 'Deterministic checks passed. Independent rubric review is still required.'

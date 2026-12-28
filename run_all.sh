#!/bin/sh
# Runs all checks (about two minutes). Needs Python 3 only; PYTHON=... chooses the interpreter.
cd "$(dirname "$0")" || exit 1
PY="${PYTHON:-python3}"
mkdir -p logs
if ! "$PY" -I code/criterion.py > logs/run.log 2>&1; then
  cat logs/run.log; echo "FAILED"; exit 1
fi
cat logs/run.log
echo "ALL OK"

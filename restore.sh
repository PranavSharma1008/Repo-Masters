#!/usr/bin/env bash
set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PYTHON_CMD="python3"

if ! command -v "$PYTHON_CMD" &>/dev/null; then
    PYTHON_CMD="python"
fi

if ! command -v "$PYTHON_CMD" &>/dev/null; then
    echo "Error: Python 3 is required to run restore.py"
    exit 1
fi

"$PYTHON_CMD" "$SCRIPT_DIR/restore.py" "$@"

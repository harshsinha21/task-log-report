#!/bin/bash
set -euo pipefail

# Run the reference solution next to this script (solve.py reads /app/access.log
# and writes /app/report.json using absolute paths).
DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
python3 "$DIR/solve.py"

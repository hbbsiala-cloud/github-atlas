#!/bin/sh
# Build and verify. Safe to run any time. No network, no AI. Each step stops the run if it fails.
set -e
cd "$(dirname "$0")"
python3 pipeline/contrast.py > /dev/null
python3 tests/test_update.py > /dev/null
python3 pipeline/build.py
python3 pipeline/verify.py
echo "Open site/dist/index.html in a browser to see the site."

#!/bin/sh
# Build and verify. Safe to run any time. No network, no AI.
set -e
cd "$(dirname "$0")"
python3 pipeline/build.py
python3 pipeline/verify.py
echo "Open site/dist/index.html in a browser to see the site."

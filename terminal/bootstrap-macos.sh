#!/usr/bin/env bash
set -euo pipefail
[[ "$(uname -s)" == Darwin ]] || { echo "macOS only; use terminal/run.sh on Linux"; exit 1; }
command -v brew >/dev/null || { echo "Install Homebrew from https://brew.sh/ first."; exit 1; }
# Install only missing terminal dependencies. Do not replace existing desktop apps.
command -v node >/dev/null || brew install node@22
if ! command -v node >/dev/null; then export PATH="$(brew --prefix node@22)/bin:$PATH"; fi
command -v Rscript >/dev/null || brew install r
command -v python3 >/dev/null || brew install python
command -v docker >/dev/null || { echo "Install and start Docker Desktop (or a compatible Docker engine), then rerun."; exit 1; }
docker info >/dev/null || { echo "Start your Docker engine and rerun."; exit 1; }
cd "$(dirname "$0")/.."
bash terminal/run.sh

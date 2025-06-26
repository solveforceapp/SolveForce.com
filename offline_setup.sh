#!/bin/bash

# Setup environment in offline mode

set -e

info() {
  echo "[setup] $1"
}

info "Checking system packages (no installation due to offline environment)"
command -v python3 >/dev/null && python3 --version
command -v pip >/dev/null && pip --version
command -v git >/dev/null && git --version
command -v node >/dev/null && node --version
command -v npm >/dev/null && npm --version
command -v yarn >/dev/null && yarn --version

info "Installing Python packages from local wheelhouse if available"
if [ -d local_wheels ]; then
  pip install --no-index --find-links=local_wheels -r requirements.txt
else
  info "Skipping Python package installation: local_wheels directory not found"
fi

info "Installing Node.js packages from local cache if available"
if [ -d node_modules ]; then
  npm ci --offline || true
else
  info "Skipping npm install: node_modules directory not found"
fi

info "Running test suite"
pytest -q

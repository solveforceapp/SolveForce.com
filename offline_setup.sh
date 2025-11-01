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

# Check for Rust toolchain
if command -v rustc >/dev/null 2>&1; then
  info "Rust toolchain detected"
  rustc --version
  cargo --version
  if command -v wasm-pack >/dev/null 2>&1; then
    info "wasm-pack detected"
    wasm-pack --version
  else
    info "Warning: wasm-pack not found. WASM builds may fail."
    info "To install offline, ensure wasm-pack binary is in PATH or use cargo with cached dependencies."
  fi
  if command -v mdbook >/dev/null 2>&1; then
    info "mdbook detected"
    mdbook --version
  else
    info "Warning: mdbook not found. Documentation builds may fail."
  fi
else
  info "Warning: Rust toolchain not found. WASM and mdBook features will be unavailable."
  info "For offline installation, pre-install Rust toolchain before running this script."
fi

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

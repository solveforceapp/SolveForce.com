# Rust and WebAssembly Setup Guide

This document describes how to set up the Rust toolchain, wasm-pack, and mdBook for this project.

## Online Installation

For environments with internet access, use the `setup.sh` script:

```bash
./setup.sh
```

This will automatically:
- Install the Rust toolchain via rustup
- Install wasm-pack via cargo
- Install mdBook via cargo
- Verify all installations

## Offline Installation

For offline or limited-internet environments, use the `offline_setup.sh` script:

```bash
./offline_setup.sh
```

### Prerequisites for Offline Mode

Before running the offline setup, ensure these tools are pre-installed:

1. **Rust Toolchain**: Install rustup and cargo before entering offline mode
2. **wasm-pack**: Install via `cargo install wasm-pack` while online
3. **mdBook**: Install via `cargo install mdbook` while online

The offline setup script will detect and verify these installations.

## CI/CD Workflows

### mdBook Workflow

The `.github/workflows/mdbook.yml` workflow automatically installs:
- Rust toolchain via rustup
- mdBook via cargo

This workflow requires internet access to download and install components.

## Troubleshooting

### "Error: The operation was canceled"

This error typically occurs when:
- Internet access is blocked or limited
- Network timeouts during Rust component downloads
- Cargo registry access is restricted

**Solution**: Use the offline setup approach or ensure proper network access for the workflow.

### Missing wasm-pack in Offline Mode

If you see "wasm-pack not found" warnings in offline mode:
1. Install wasm-pack while connected to the internet: `cargo install wasm-pack`
2. Ensure the `~/.cargo/bin` directory is in your PATH
3. Re-run the offline setup script to verify

## Version Information

- mdBook: 0.4.36 (as specified in mdbook.yml)
- wasm-pack: Latest version from cargo
- Rust: Latest stable via rustup

## Related Files

- `setup.sh`: Full online installation script
- `offline_setup.sh`: Offline verification and setup script
- `.github/workflows/mdbook.yml`: CI workflow for mdBook documentation builds

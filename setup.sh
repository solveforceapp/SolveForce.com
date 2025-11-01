#!/bin/bash

# Initialize and update the system
echo "Updating and upgrading system packages..."
sudo apt update && sudo apt upgrade -y

# Install Python and pip
echo "Installing Python 3 and pip..."
sudo apt install python3 python3-pip -y

# Install Git for version control
echo "Installing Git..."
sudo apt install git -y

# Install Node.js and npm
echo "Installing Node.js and npm..."
sudo apt install nodejs npm -y

# Install Yarn for JS dependency management
echo "Installing Yarn..."
npm install -g yarn

# Install Python dependencies
echo "Installing Python dependencies..."
pip install --upgrade pip
pip install -r requirements.txt

# Install Node.js dependencies
echo "Installing Node.js dependencies..."
yarn install

# Install Tailwind CSS and related tools
echo "Installing Tailwind CSS..."
npm install -D tailwindcss postcss autoprefixer

# Initialize Tailwind if needed
echo "Initializing Tailwind CSS..."
npx tailwindcss init

# Install Font Awesome
echo "Installing Font Awesome..."
npm install --save @fortawesome/fontawesome-free

# Additional Python tools
echo "Installing additional dependencies..."
pip install pytest requests

# Linting and formatting tools
echo "Installing flake8..."
pip install flake8

echo "Installing Prettier..."
npm install --save-dev prettier

# Install Rust toolchain for WASM and mdBook support
echo "Installing Rust toolchain..."
if ! command -v rustup &> /dev/null; then
    curl --proto '=https' --tlsv1.2 https://sh.rustup.rs -sSf | sh -s -- -y
    if [ -f "$HOME/.cargo/env" ]; then
        source "$HOME/.cargo/env"
    else
        export PATH="$HOME/.cargo/bin:$PATH"
    fi
else
    echo "Rust toolchain already installed"
fi

# Ensure cargo is available
if ! command -v cargo &> /dev/null; then
    echo "Error: cargo not found in PATH after Rust installation"
    exit 1
fi

# Install wasm-pack via cargo
echo "Installing wasm-pack..."
cargo install wasm-pack

# Install mdBook
echo "Installing mdBook..."
cargo install mdbook

# Clean up
echo "Cleaning up unnecessary packages..."
sudo apt autoremove -y

# Verification steps
echo "Running a quick test to verify setup..."
python3 -c "import sys; print(sys.version)"
node -v
npm -v
yarn -v
pytest --version
python3 -c "import requests; print(requests.__version__)"

# Verify Rust toolchain installation
if command -v rustc &> /dev/null; then
    rustc --version
    cargo --version
    if command -v wasm-pack &> /dev/null; then
        wasm-pack --version
    fi
    if command -v mdbook &> /dev/null; then
        mdbook --version
    fi
fi

echo "Core system foundation is ready."

# Temporary script to search for AI convention files and understand structure
Get-ChildItem -Path "c:\Users\solve\Documents\GitHub\SOLVEFORCE.COM" -Recurse -File -Include "copilot-instructions.md","AGENT.md","AGENTS.md","CLAUDE.md",".cursorrules",".windsurfrules",".clinerules","README.md" -ErrorAction SilentlyContinue | Select-Object -First 50 FullName

# Get general structure
Get-ChildItem -Path "c:\Users\solve\Documents\GitHub\SOLVEFORCE.COM" -Directory -Depth 2 | Select-Object -First 100 FullName

# Find key config files
Get-ChildItem -Path "c:\Users\solve\Documents\GitHub\SOLVEFORCE.COM" -Recurse -File -Include "package.json","*.config.js","tsconfig.json","*.toml","*.yaml","*.yml","Makefile","Dockerfile" -Depth 3 -ErrorAction SilentlyContinue | Select-Object -First 50 FullName

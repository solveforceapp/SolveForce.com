# Manual Deployment Guide - SOLVEFORCE.COM mdbook

## Current Situation
The SOLVEFORCE.COM repository is not cloned locally. You have two options:

---

## Option 1: Deploy via GitHub Web Interface (Easiest)

### Step 1: Create/Edit Files on GitHub
1. Go to https://github.com/solveforceapp/SOLVEFORCE.COM
2. Create new files by clicking **Add file** > **Create new file**

### Step 2: Create Critical Files First

#### Create `book.toml` (root directory)
Path: `book.toml`
```toml
[book]
title = "SolveForce Documentation"
authors = ["SolveForce Team"]
language = "en"
description = "Comprehensive documentation for SolveForce telecommunications services"

[build]
build-dir = "book"

[output.html]
git-repository-url = "https://github.com/solveforceapp/SOLVEFORCE.COM"
```

#### Create `src/SUMMARY.md` (CRITICAL - Fixes Build)
Path: `src/SUMMARY.md`

Copy entire contents from: `C:\Users\solve\AppData\Local\Temp\SOLVEFORCE-mdbook\src\SUMMARY.md`

Or manually create:
```markdown
# Summary

[Introduction](introduction.md)

# Getting Started
- [Installation](getting-started/installation.md)
- [Configuration](getting-started/configuration.md)
- [Quick Start](getting-started/quick-start.md)

# Services
- [Telecommunications](services/telecommunications.md)
- [Voice Services](services/voice-services.md)
- [Cloud Services](services/cloud-services.md)
- [Data Services](services/data-services.md)
- [Network Infrastructure](services/network-infrastructure.md)
- [Cybersecurity](services/cybersecurity.md)
- [Managed Services](services/managed-services.md)
- [IT Solutions](services/it-solutions.md)
- [UCaaS](services/ucaas.md)
- [Contact Center](services/contact-center.md)
- [Collaboration Tools](services/collaboration-tools.md)
- [Business Solutions](services/business-solutions.md)

# User Guide
- [Service Portal](guide/service-portal.md)
- [Account Management](guide/account-management.md)
- [Billing & Payments](guide/billing-payments.md)
- [Support Tickets](guide/support-tickets.md)

# API Reference
- [Overview](api/overview.md)
- [Authentication](api/authentication.md)
- [Endpoints](api/endpoints.md)
- [Services](api/services.md)
- [Rate Limits](api/rate-limits.md)
- [SDKs](api/sdks.md)
- [Billing](api/billing.md)
- [Support](api/support.md)

# Integration
- [API Keys](integration/api-keys.md)
- [Webhooks](integration/webhooks.md)
- [SSO](integration/sso.md)
- [Third Party](integration/third-party.md)

# Troubleshooting
- [Common Issues](troubleshooting/common-issues.md)
- [Network Diagnostics](troubleshooting/network-diagnostics.md)
- [Service Status](troubleshooting/service-status.md)
- [FAQ](troubleshooting/faq.md)

# Resources
- [White Papers](resources/white-papers.md)
- [Case Studies](resources/case-studies.md)
- [Compliance](resources/compliance.md)
- [SLAs](resources/slas.md)

# Development
- [Contributing](development/contributing.md)
- [Code Standards](development/code-standards.md)
- [Testing](development/testing.md)
- [Deployment](development/deployment.md)

# Appendix
- [Glossary](appendix/glossary.md)
- [License](appendix/license.md)
- [Contact](appendix/contact.md)
```

#### Create `src/introduction.md`
Path: `src/introduction.md`

See: `C:\Users\solve\AppData\Local\Temp\SOLVEFORCE-mdbook\src\introduction.md`

### Step 3: Upload Remaining Files
Use GitHub's **Upload files** feature to upload all files from:
`C:\Users\solve\AppData\Local\Temp\SOLVEFORCE-mdbook\src\`

---

## Option 2: Clone Repository & Deploy Locally (Recommended)

### Step 1: Clone Repository
```powershell
# Choose a location
cd C:\Users\solve\Documents
mkdir GitHub -ErrorAction SilentlyContinue
cd GitHub

# Clone the repository
git clone https://github.com/solveforceapp/SOLVEFORCE.COM.git
cd SOLVEFORCE.COM
```

### Step 2: Copy All Files
```powershell
# Set paths
$source = "C:\Users\solve\AppData\Local\Temp\SOLVEFORCE-mdbook"
$dest = "C:\Users\solve\Documents\GitHub\SOLVEFORCE.COM"

# Copy everything
Copy-Item -Path "$source\*" -Destination $dest -Recurse -Force

# Verify SUMMARY.md
Test-Path "$dest\src\SUMMARY.md"
# Should return: True
```

### Step 3: Commit & Push
```powershell
cd C:\Users\solve\Documents\GitHub\SOLVEFORCE.COM

git status
git add .
git commit -m "Add complete mdbook structure with SUMMARY.md (fixes #231 build error)

- Added book.toml configuration
- Created src/SUMMARY.md (required for mdbook build)
- Added 44 documentation pages across 9 sections
- Updated contact info to (888) 765-8301

This resolves: Error: Couldn't open SUMMARY.md in src/ directory"

git push origin main
```

---

## Option 3: Quick PowerShell Script

Save this as `quick-deploy.ps1` and run it:

```powershell
# Quick Deploy Script
$repoPath = "C:\Users\solve\Documents\GitHub\SOLVEFORCE.COM"
$sourcePath = "C:\Users\solve\AppData\Local\Temp\SOLVEFORCE-mdbook"

# Clone if doesn't exist
if (-not (Test-Path $repoPath)) {
    New-Item -ItemType Directory -Path "C:\Users\solve\Documents\GitHub" -Force
    cd C:\Users\solve\Documents\GitHub
    git clone https://github.com/solveforceapp/SOLVEFORCE.COM.git
}

# Copy files
Copy-Item -Path "$sourcePath\*" -Destination $repoPath -Recurse -Force

# Commit and push
cd $repoPath
git add .
git commit -m "Add complete mdbook structure (fixes build error)"
git push origin main

Write-Host "✅ Deployment complete!" -ForegroundColor Green
Write-Host "Watch build at: https://github.com/solveforceapp/SOLVEFORCE.COM/actions"
```

Run with:
```powershell
cd C:\Users\solve\AppData\Local\Temp\SOLVEFORCE-mdbook
.\quick-deploy.ps1
```

---

## After Deployment

### 1. Watch GitHub Actions
Visit: https://github.com/solveforceapp/SOLVEFORCE.COM/actions

**Expected**: Green checkmark (build succeeds)

### 2. Verify Site
Visit: https://solveforceapp.github.io/SOLVEFORCE.COM/

**Check**: 
- All pages load
- Contact shows (888) 765-8301
- Navigation works

### 3. If Build Fails
Read: `GITHUB-ACTIONS-DEBUG.md`

---

## Files to Deploy (57 total)

**Critical** (must include):
- `book.toml` (root)
- `src/SUMMARY.md` (table of contents)
- `src/introduction.md` (welcome)

**All files** available at:
`C:\Users\solve\AppData\Local\Temp\SOLVEFORCE-mdbook\`

---

## Contact Updated
All pages now reference: **(888) 765-8301**

---

**Need help?** See `GITHUB-ACTIONS-DEBUG.md` for troubleshooting.

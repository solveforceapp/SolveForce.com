# GitHub Actions mdbook Build Debugging Guide

## Current Workflow Status
**47 runs** - Most recent (#45-#47) showing **Failure**

## Root Cause Analysis

### The Error
```
Error: Couldn't open SUMMARY.md in "/home/runner/work/SOLVEFORCE.COM/SOLVEFORCE.COM/src" directory
```

### Why It Fails
mdbook **requires** `src/SUMMARY.md` as the table of contents. Without it, the build cannot proceed.

### Solution Provided
✅ This package includes `src/SUMMARY.md` with complete table of contents for all 44 pages.

## Verify Fix After Deployment

### 1. Check File Exists in Repository
Visit: `https://github.com/solveforceapp/SOLVEFORCE.COM/blob/main/src/SUMMARY.md`

Should show:
```markdown
# Summary

[Introduction](introduction.md)

# Getting Started
- [Installation](getting-started/installation.md)
- [Configuration](getting-started/configuration.md)
- [Quick Start](getting-started/quick-start.md)
...
```

### 2. Monitor GitHub Actions
Visit: `https://github.com/solveforceapp/SOLVEFORCE.COM/actions`

**Successful build should show**:
```
Build with mdBook
  mdbook build
  ✓ Successfully built book
  Deploy to GitHub Pages
  ✓ Published to gh-pages branch
```

### 3. Common Issues & Fixes

#### Issue: "SUMMARY.md not found"
**Cause**: File wasn't committed to repository  
**Fix**: Ensure `git add src/SUMMARY.md` before commit

**Verify**:
```bash
git ls-files src/SUMMARY.md
# Should output: src/SUMMARY.md
```

#### Issue: "Parse error in SUMMARY.md"
**Cause**: Malformed markdown in SUMMARY.md  
**Fix**: SUMMARY.md syntax must be exact:

```markdown
# Section Name
- [Page Title](path/to/file.md)
  - [Subsection](path/to/subsection.md)
```

**Rules**:
- Use `-` for list items
- Use `[Title](path)` for links
- Paths relative to `src/` directory
- No `.md` extension in section headers

#### Issue: "File not found: getting-started/installation.md"
**Cause**: Referenced file doesn't exist  
**Fix**: Ensure all 44 files from this package are copied

**Verify**:
```bash
ls -R src/
# Should list all directories and files
```

#### Issue: Workflow uses wrong directory
**Cause**: Workflow runs from wrong path  
**Fix**: Check `.github/workflows/mdbook.yml`:

```yaml
- name: Build with mdBook
  run: mdbook build
  # Should run from repository root where book.toml exists
```

### 4. Expected Workflow Output (Success)

```
Run mdbook build
2024-10-31 19:30:00 [INFO] (mdbook::book): Book building has started
2024-10-31 19:30:00 [INFO] (mdbook::book): Running the html backend
2024-10-31 19:30:01 [INFO] (mdbook::cmd::build): Building book...
✓ Successfully built book

Deploying to GitHub Pages...
✓ Published
```

### 5. Workflow File Check

Your `.github/workflows/mdbook.yml` should contain:

```yaml
name: Deploy mdBook to Pages

on:
  push:
    branches: ["main"]
  workflow_dispatch:

permissions:
  contents: read
  pages: write
  id-token: write

concurrency:
  group: "pages"
  cancel-in-progress: false

jobs:
  build:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      
      - name: Setup mdBook
        uses: peaceiris/actions-mdbook@v1
        with:
          mdbook-version: 'latest'
      
      - name: Build with mdBook
        run: mdbook build
      
      - name: Upload artifact
        uses: actions/upload-pages-artifact@v2
        with:
          path: ./book

  deploy:
    environment:
      name: github-pages
      url: ${{ steps.deployment.outputs.page_url }}
    runs-on: ubuntu-latest
    needs: build
    steps:
      - name: Deploy to GitHub Pages
        id: deployment
        uses: actions/deploy-pages@v2
```

## File Structure Verification

After deployment, your repository should have:

```
SOLVEFORCE.COM/
├── .github/
│   └── workflows/
│       └── mdbook.yml          ✓ Workflow file
├── src/
│   ├── SUMMARY.md              ✓ REQUIRED - Table of contents
│   ├── introduction.md         ✓ Welcome page
│   ├── getting-started/        ✓ 3 files
│   ├── services/               ✓ 12 files
│   ├── guide/                  ✓ 4 files
│   ├── api/                    ✓ 8 files
│   ├── integration/            ✓ 4 files
│   ├── troubleshooting/        ✓ 4 files
│   ├── resources/              ✓ 4 files
│   ├── development/            ✓ 4 files
│   └── appendix/               ✓ 3 files
├── book.toml                   ✓ mdbook config
├── .gitignore                  ✓ Excludes book/ output
└── README.md                   ✓ Project info
```

**Total files**: 53 (all included in this package)

## Quick Diagnostic Commands

### Check SUMMARY.md exists
```bash
cat src/SUMMARY.md | head -20
```

### Verify all linked files exist
```bash
grep -o '([^)]*\.md)' src/SUMMARY.md | sed 's/[()]//g' | while read file; do
  if [ ! -f "src/$file" ]; then
    echo "Missing: src/$file"
  fi
done
```

### Test build locally (if mdbook installed)
```bash
mdbook build
# Should create book/ directory with HTML output
```

### Check GitHub Pages settings
1. Go to repository Settings > Pages
2. Source should be: "GitHub Actions"
3. After successful build, site URL will appear

## Contact Information Verification

All pages should reference:
- **Phone**: (888) 765-8301

Verify with:
```bash
grep -r "765-8301" src/
# Should show matches in introduction.md and other pages
```

## Still Failing?

If deployment completes but build still fails:

1. **Check workflow logs**: Click on failing run in Actions tab
2. **Look for specific error**: Note exact error message
3. **Common fixes**:
   - Ensure `book.toml` is in repository root
   - Verify `src/SUMMARY.md` exists and is valid markdown
   - Check all referenced files exist
   - Ensure no syntax errors in .md files

4. **Manual verification**:
   ```bash
   # Clone fresh copy
   git clone https://github.com/solveforceapp/SOLVEFORCE.COM.git
   cd SOLVEFORCE.COM
   
   # Install mdbook (if not installed)
   # cargo install mdbook
   
   # Test build
   mdbook build
   ```

## Success Indicators

✅ GitHub Actions shows green checkmark  
✅ "Deploy to GitHub Pages" step completes  
✅ Site accessible at `https://solveforceapp.github.io/SOLVEFORCE.COM/`  
✅ All 44 pages load without 404 errors  
✅ Contact info shows (888) 765-8301  

---

**Package Version**: 1.0  
**Files Included**: 53  
**Build Error Fixed**: SUMMARY.md included  
**Contact Updated**: (888) 765-8301  

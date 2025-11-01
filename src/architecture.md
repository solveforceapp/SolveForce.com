# Site Architecture

**SolveForce Dual-Site Architecture** — Two repositories serving different purposes with proper DNS separation.

---

## 🏗️ Architecture Overview

SolveForce operates a **dual-repository architecture** to separate concerns and optimize deployment:

### 📚 Documentation Site (SOLVEFORCE.COM)
- **Repository**: `solveforceapp/SOLVEFORCE.COM`
- **URL**: https://solveforceapp.github.io/SOLVEFORCE.COM/
- **Purpose**: Comprehensive technical documentation (75+ pages)
- **Technology**: mdBook (Rust-based static site generator)
- **DNS**: No custom domain - uses default GitHub Pages URL
- **Content**: 
  - 📚 Axionomic Codex v5.18 (126 Nomos, 9 operators)
  - 🧩 Five Pillars documentation
  - 🛠️ Services & integration guides
  - 📋 Complete site directory

### 🌐 Portal Site (portal-solveforce)
- **Repository**: `solveforceapp/portal-solveforce`
- **URL**: https://portal.solveforce.com (custom domain)
- **Purpose**: Modern landing page and service portal
- **Technology**: Pure HTML/CSS/JavaScript
- **DNS**: Custom domain via CNAME (portal.solveforce.com)
- **Content**:
  - 🎨 Modern gradient design
  - 🏢 Service overview cards
  - 📞 Contact information
  - 🔗 Links to documentation

---

## 🔧 DNS Configuration

### Portal Repository (portal-solveforce)
```
CNAME file content: portal.solveforce.com
GitHub Pages: Enabled with custom domain
Cloudflare CNAME: portal → solveforceapp.github.io
```

### Documentation Repository (SOLVEFORCE.COM)
```
No CNAME file (correctly absent)
No custom domain configuration
Uses default GitHub Pages URL: /SOLVEFORCE.COM/
```

---

## 🚀 Deployment Strategy

### Why Separate Repositories?

1. **Different Technologies**: mdBook vs. static HTML
2. **Different Purposes**: Documentation vs. marketing/portal
3. **Different DNS Needs**: Custom domain vs. GitHub Pages default
4. **Independent Deployment**: Changes to portal don't affect docs
5. **Scalability**: Each site can evolve independently

### Cross-References

Both sites maintain cross-references:
- **Portal → Documentation**: Links to comprehensive guides
- **Documentation → Portal**: References modern landing page
- **Consistent Branding**: Shared contact info (888) 765-8301

---

## 📊 Current Status

| Aspect | Documentation Site | Portal Site |
|--------|-------------------|-------------|
| **Status** | ✅ Deployed | ✅ Deployed |
| **URL** | GitHub Pages default | Custom domain |
| **Pages** | 75+ | 1 (landing) |
| **Technology** | mdBook | HTML/CSS/JS |
| **DNS** | None | CNAME configured |
| **Purpose** | Technical docs | Marketing/portal |

---

## 🔗 Quick Links

- [🌐 Portal Site](https://portal.solveforce.com) — Modern landing page
- [� Portal Repository](https://github.com/solveforceapp/portal-solveforce/) — Portal source code
- [�📚 Documentation](https://solveforceapp.github.io/SOLVEFORCE.COM/) — Technical guides
- [📂 Documentation Repository](https://github.com/solveforceapp/SOLVEFORCE.COM/) — Documentation source code
- [🛸 Xenonomics](codex/xenonomics.md) — Latest framework addition (v5.18)
- [📋 Site Directory](sitemap.md) — Complete page index

---

**Contact**: 📞 (888) 765-8301 • ✉️ contact@solveforce.com

*Architecture: Dual-site separation | DNS: Portal custom, docs default | Status: Fully operational*
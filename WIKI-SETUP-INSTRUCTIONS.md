# 🚀 GitHub Wiki Setup Instructions

## Quick Git Method (Advanced Users)

1. **Clone the Wiki Repository**:
```bash
git clone https://github.com/solveforceapp/SOLVEFORCE.COM.wiki.git
cd SOLVEFORCE.COM.wiki
```

2. **Copy Wiki Content**:
```bash
# Copy all wiki files from the main repository
cp ../SOLVEFORCE.COM/wiki-content/*.md .

# Rename Home.md to Home.md (GitHub Wiki main page)
# Files should be named exactly as they appear in the wiki-content folder
```

3. **Commit and Push**:
```bash
git add .
git commit -m "📚 Initialize comprehensive SolveForce Wiki

Complete documentation including:
- Five Pillars framework
- Axionomic Framework v5.18
- Getting started guide
- Provider directory (180+ providers)
- Fiber availability checker
- Comprehensive FAQ

Ready for enterprise use at:
https://github.com/solveforceapp/SOLVEFORCE.COM/wiki"

git push origin master
```

## 📋 File Mapping for Wiki

| Wiki Page Name | Source File | Purpose |
|----------------|-------------|---------|
| **Home** | `Home.md` | Main landing page |
| **Five-Pillars-Overview** | `Five-Pillars-Overview.md` | Core framework |
| **Axionomic-Framework** | `Axionomic-Framework.md` | Technical specs |
| **Getting-Started** | `Getting-Started.md` | User onboarding |
| **Provider-Directory** | `Provider-Directory.md` | Service providers |
| **Fiber-Availability-Checker** | `Fiber-Availability-Checker.md` | Tool docs |
| **FAQ** | `FAQ.md` | Q&A support |

## 🎯 Post-Setup Checklist

After creating the Wiki pages:

- [ ] Verify all internal links work correctly
- [ ] Test navigation between pages
- [ ] Confirm contact information is accurate
- [ ] Update any specific URLs or references
- [ ] Add Wiki link to main repository README
- [ ] Announce Wiki availability to team/users

## 📞 Support

For Wiki setup assistance:
- **Phone**: 888-765-8301
- **Email**: support@solveforce.com
- **Documentation**: https://solveforce.com
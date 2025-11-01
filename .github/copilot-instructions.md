# AI Coding Instructions for SOLVEFORCE.COM

## Project Overview
SOLVEFORCE.COM is a telecommunications service comparison platform helping users find and compare internet providers nationwide. The platform features **180+ total providers** across all connection types (fiber, cable, DSL, satellite, wireless). **Only a subset of these are fiber providers** - the majority offer other technologies.

**Live Site**: https://solveforceapp.github.io/SOLVEFORCE.COM/

## Architecture & Structure

### Key Pages & Features
- **fiber-availability.html** - Primary landing page for fiber internet provider search
  - Interactive availability checker widget
  - Comprehensive **fiber-specific** provider listings (AT&T Fiber, Verizon Fios, Lumen, Frontier, Ziply, etc.)
  - Business vs residential service breakdowns
  - Speed tier comparisons and pricing ranges
  - Regional availability maps
- **Total provider database: 180+ carriers** (includes fiber, cable, DSL, satellite, wireless)
- **Fiber providers: Subset of total** - only specific providers offer fiber technology
- Markdown source files in `src/` directory
- Static site generated with documentation framework

### Page Structure Pattern
- Emoji-prefixed section headers (🌐, 📍, 🚀, etc.)
- Checklist-style user guidance
- Provider comparison tables
- Contact CTAs: (888) 765-8301, fiber@solveforce.com

### Key Directories
- `src/` - Markdown source files (e.g., `fiber-availability.md`)
- `src/tools/OpenAI/` - AI integration for provider recommendations and customer support
- GitHub Pages deployment at https://solveforceapp.github.io/SOLVEFORCE.COM/

## Provider Data Conventions

### CRITICAL: Provider Count Distinction
- **180+ total providers** = ALL telecommunications carriers in database (fiber + cable + DSL + satellite + wireless)
- **Fiber providers** = Much smaller subset that offer fiber optic technology
- **Never claim "180+ fiber providers"** - this is inaccurate and misleading

### Fiber Providers in Database
The platform features specific fiber providers including:

**Major Carriers:**
- AT&T Fiber (up to 5 Gbps residential, 10+ Gbps business)
- Verizon Fios (up to 2 Gbps residential)
- Lumen/CenturyLink (up to 940 Mbps residential, multi-gig business)
- Frontier Fiber (up to 2 Gbps symmetrical)

**Regional Providers:**
- Ziply Fiber (Pacific Northwest)
- Consolidated Communications (Northern New England, Northern California)
- FirstLight (New England and New York)
- Zayo (Enterprise/carrier solutions)

### Provider Information Requirements
When adding or updating providers, include:
- **Speed Tiers**: Residential and business options (100 Mbps to 10+ Gbps)
- **Coverage Areas**: States/regions served
- **Features**: Data caps, contract terms, SLA guarantees
- **Pricing Ranges**: Monthly costs for different speed tiers
- **Service Types**: Residential vs business (DIA, Ethernet, Wavelength)

### Speed Tier Standards
- **100-300 Mbps**: Basic/Light use ($40-70/month)
- **500 Mbps - 1 Gbps**: Standard/Premium ($60-100/month)
- **2+ Gbps**: Ultra-premium/Multi-gig ($100-200/month)
- **Business DIA**: Custom pricing with SLA guarantees

### Critical: Technology Accuracy
**The 180+ provider count includes ALL connection types, not just fiber:**
- Fiber optic providers (subset of 180+)
- Cable internet providers
- DSL providers  
- Satellite internet providers
- Fixed wireless providers
- Hybrid/multi-technology providers

**When discussing providers:**
- Use "180+ providers" only when referring to the TOTAL database
- Specify "fiber providers" when discussing fiber-specific options
- Never conflate the total count with fiber-only count
- Always verify and accurately represent connection technology types
- Distinguish symmetrical vs asymmetrical speeds
- Clarify "up to" speeds vs guaranteed bandwidth (especially business services)
- Differentiate dedicated vs shared connections

## OpenAI Integration (`src/tools/OpenAI/`)

### Purpose
AI tools support the telecommunications comparison platform:
- **Provider matching**: Location-based recommendations from 180+ provider database
- **Needs assessment**: Analyzing speed requirements based on use cases
- **Natural language queries**: "What fiber is available in Seattle?" or "Best business internet for video conferencing"
- **Cost optimization**: Comparing pricing across providers and speed tiers
- **Technical support**: Answering questions about DIA, Ethernet, Wavelength services

### Data Integration Points
AI tools should reference:
- **Total provider database**: 180+ carriers across all technologies
- **Fiber provider subset**: Specific carriers offering fiber optic service
- Speed tiers, coverage areas, and pricing per provider
- Speed recommendation matrix (Light/Moderate/Heavy/Business use cases)
- Regional availability data
- Business vs residential service differentiators
- SLA and uptime guarantees for enterprise services

### Best Practices for AI Responses
- **Accuracy**: Only recommend providers actually listed in the database
- **Count precision**: Use "180+ providers" for total database, NOT for fiber-only count
- **Technology clarity**: Always specify fiber vs cable vs DSL vs other technologies
- **Verification**: Don't hallucinate speeds or coverage areas - check actual data
- **Business context**: Understand DIA vs best-effort, symmetrical vs asymmetrical
- **Regional awareness**: Consider geographic limitations (Rural, Islands, Mountainous regions)
- **CTA integration**: Include contact info (888) 765-8301 in recommendations

## Content Guidelines

### Page Structure Conventions
- Use emoji prefixes for section headers: 🌐, 📍, 🚀, 🏢, 💼, 🏠, 🔍, 📞, 🗺️, 📈, 📋, 🎯
- Include interactive elements (availability checker widgets)
- Provide clear CTAs with phone number: **(888) 765-8301**
- Include email contact: **fiber@solveforce.com**
- Add checklists for user guidance (Before Ordering, During Installation, After Installation)

### Accuracy Requirements
- Verify speed claims with actual provider capabilities
- Distinguish between "up to" speeds and guaranteed speeds
- Always specify symmetrical vs asymmetrical for fiber services
- Include SLA details for business services (e.g., 99.9% uptime)
- Note regional limitations and expanding coverage areas

### User-Facing Language
- **Speed tiers**: Use consistent terminology (Light Use, Moderate Use, Heavy Use, Business Use)
- **Service types**: Clearly differentiate residential vs business offerings
- **Technical terms**: Explain DIA (Dedicated Internet Access), Ethernet Services, Wavelength, Dark Fiber
- **Regional**: Specify geographic coverage accurately (states, regions, metropolitan areas)

### Documentation Standards
- Markdown source files in `src/` directory (e.g., `src/fiber-availability.md`)
- Maintain consistent formatting across provider listings
- Include "Previous chapter" and "Next chapter" navigation links
- Provide "Edit" links to GitHub source

## Development Workflow

### Local Development
```powershell
# Navigate to project root
cd c:\Users\solve\Documents\GitHub\SOLVEFORCE.COM

# Serve static site locally (if using a local server)
# python -m http.server 8000
# or use Live Server extension in VS Code
```

### Deployment
- Site deploys to GitHub Pages automatically
- Base URL: https://solveforceapp.github.io/SOLVEFORCE.COM/
- Ensure all internal links use relative paths or full URLs

## Common Tasks

### Adding New Provider to Database
1. Gather complete provider information:
   - Speed tiers (residential and business)
   - Coverage areas (states/regions)
   - Pricing ranges for each tier
   - Features (data caps, SLA, contract terms)
   - Service types (DIA, Ethernet, Wavelength if business-focused)
2. Choose appropriate category (Major Carrier vs Regional Provider)
3. Follow markdown formatting pattern with bullet lists
4. Include symmetrical/asymmetrical speed designation for fiber
5. Update total provider count if adding to database
6. Test that provider appears in search/filter results

### Updating fiber-availability.html Content
Source file: `src/fiber-availability.md`

**Section updates:**
- **🏢 Fiber Internet Providers**: Add to Major Carriers or Regional Providers
- **🏠 Residential Fiber Plans**: Update speed tiers and pricing ranges
- **💼 Business Fiber Solutions**: Update DIA, Ethernet, Wavelength offerings
- **🗺️ Fiber Availability by Region**: Add regional coverage updates

**Formatting requirements:**
- Use emoji section headers
- Maintain bullet list formatting
- Include speed specifications with units (Mbps/Gbps)
- Add pricing in consistent format ($XX-YY/month)

### Creating New Provider Comparison Pages
1. Start with markdown file in `src/` directory
2. Include standard sections: Benefits, Providers, Speed Tiers, Pricing, How to Choose
3. Add availability checker widget embed code
4. Include contact CTAs: (888) 765-8301, fiber@solveforce.com
5. Add navigation links (Previous/Next chapter)
6. Provide GitHub edit link for community contributions

---

**Key Patterns to Remember:**
1. **Provider count accuracy**: 180+ = TOTAL carriers (all technologies), NOT fiber-only count
2. **Technology precision**: Always distinguish fiber from cable/DSL/satellite/wireless
3. **Verify claims**: Check actual provider data before stating speeds, coverage, or capabilities
4. **Emoji structure**: Use consistent emoji prefixes for section headers across all pages
5. **Contact CTAs**: Always include (888) 765-8301 and fiber@solveforce.com in user-facing content
6. **Business vs Residential**: Clearly distinguish service types and pricing models
7. **Speed tiers**: Use standardized categories (Light/Moderate/Heavy/Business) for consistency
8. **Regional awareness**: Account for geographic limitations in provider recommendations
9. **Markdown source**: All pages are generated from `src/*.md` files - edit source, not HTML

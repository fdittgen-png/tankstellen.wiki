# Reporting Bugs & Suggesting Features

Tankstellen is open-source and we welcome your feedback. All bug reports, feature requests, and suggestions go through GitHub Issues.

## Quick Links

- 🐛 **Report a bug**: [New Bug Report](https://github.com/fdittgen-png/tankstellen/issues/new?template=bug_report.yml)
- ✨ **Suggest a feature**: [New Feature Request](https://github.com/fdittgen-png/tankstellen/issues/new?template=feature_request.yml)
- 🌍 **Request a new country**: [New Country API](https://github.com/fdittgen-png/tankstellen/issues/new?template=new_country.yml)
- 📚 **Documentation issue**: [New Doc Issue](https://github.com/fdittgen-png/tankstellen/issues/new?template=documentation.yml)
- 📋 **Browse all issues**: [Issue tracker](https://github.com/fdittgen-png/tankstellen/issues)

---

## Reporting a Bug

### Before You Report
1. **Search existing issues** — your bug may already be reported: [Search issues](https://github.com/fdittgen-png/tankstellen/issues?q=is%3Aissue)
2. **Update the app** — make sure you have the latest version
3. **Check known issues** in the [[CI-CD]] page

### How to Report
1. Go to [New Bug Report](https://github.com/fdittgen-png/tankstellen/issues/new?template=bug_report.yml)
2. Fill in the template:
   - **What happened?** — Describe the unexpected behavior
   - **What should happen?** — Describe what you expected
   - **Steps to reproduce** — Number them so we can follow along
   - **Device info** — Phone model, Android version, app version
   - **Screenshots** — Drag-and-drop into the issue (very helpful!)
3. Submit

### What Makes a Good Bug Report
- **Specific title**: "App crashes when opening favorites with no internet" — not "App is broken"
- **Reproducible steps**: We can fix what we can reproduce
- **Screenshots or screen recordings**: A picture is worth a thousand words
- **App version**: Find it in Settings → About
- **Device + Android version**: Settings → About phone

---

## Suggesting a Feature

### Before You Suggest
1. **Search existing requests** — your idea may already be tracked
2. **Check the [[Features]] page** — it may already exist
3. **Consider the project scope** — Tankstellen is privacy-first, ad-free, free forever, no Google services

### How to Suggest
1. Go to [New Feature Request](https://github.com/fdittgen-png/tankstellen/issues/new?template=feature_request.yml)
2. Describe:
   - **The problem** you're trying to solve
   - **Your proposed solution**
   - **Alternatives** you've considered
   - **Why it matters** to other users
3. Submit

### What Makes a Good Feature Request
- **Focus on the problem**, not just the solution — there may be a simpler way
- **Real use case** — explain when and how you'd use it
- **Privacy-conscious** — features that require tracking or external accounts are unlikely
- **Discussion welcome** — comment on existing requests to add support or context

---

## Requesting a New Country

If your country isn't supported yet:
1. Go to [New Country API](https://github.com/fdittgen-png/tankstellen/issues/new?template=new_country.yml)
2. Provide:
   - **Country name** and ISO code (e.g., DE, FR, ES)
   - **Official fuel price API URL** (must be free and public)
   - **API documentation link**
   - **Sample request/response**
   - **License terms** (must be open data)
3. Submit

If you're a developer, see [[Adding-a-Country]] for the implementation guide.

---

## Issue Lifecycle

After you submit:

1. **Triage** — Maintainer adds labels (`type/bug`, `priority/P0-P3`, `area/*`)
2. **Investigation** — Maintainer reproduces and confirms
3. **Implementation** — Bug gets fixed or feature implemented
4. **Testing** — Changes are tested in a PR
5. **Release** — Fix ships in the next version
6. **Closed** — Issue is closed when the PR is merged

You'll get GitHub notifications when your issue is updated.

---

## Priority Labels

| Label | Meaning |
|-------|---------|
| `P0-critical` | Crash, security, or data loss — fix ASAP |
| `P1-high` | Significant bug or important feature |
| `P2-medium` | Standard improvement, fix when possible |
| `P3-low` | Nice to have |

---

## Code Contributions

If you want to fix a bug yourself or implement a feature, see [[Contributing]] for the developer workflow.

---

## Getting Help

- **Questions about using the app**: Use [GitHub Discussions](https://github.com/fdittgen-png/tankstellen/discussions) (if enabled) or open a documentation issue
- **Privacy questions**: See [[Security]]
- **Build/setup issues**: See [[Getting-Started]]

---

## Code of Conduct

We follow the [Contributor Covenant](https://github.com/fdittgen-png/tankstellen/blob/master/CODE_OF_CONDUCT.md). Be kind, be constructive, and respect other contributors.

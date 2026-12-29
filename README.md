# Rafał Antas — Personal Website

A lightweight, custom static portfolio focused on cloud migration, Azure operations, enterprise infrastructure, and automation.

## Run locally

No package manager, framework, or build step is required.

```sh
python3 -m http.server 4173
```

Open http://localhost:4173.

## Project structure

- `index.html` — page content, SEO/social metadata, and Person structured data
- `css/portfolio-v2.css` — responsive visual design, motion, and accessibility styles
- `js/site.js` — scroll reveals and pointer interactions
- `images/rafal.jpg` — portrait asset
- `favicon.svg` — custom RA network mark
- `scripts/validate_site.py` — dependency-free HTML structure and local-reference checks
- `.github/workflows/quality.yml` — automated pull-request and push checks

## Quality checks

Run the same checks locally:

```sh
node --check js/site.js
python3 scripts/validate_site.py
```

The validator checks duplicate IDs, broken local file references, missing in-page anchor targets, and basic CSS delimiter balance. GitHub Actions runs these checks on pushes and pull requests targeting `master`.

## Hosting and caching

The site is a static root-served project with no build step or runtime dependencies. Cloudflare Pages project settings are managed in the Cloudflare dashboard. The root `_headers` file asks browsers to revalidate static responses after deployments.

## Content notes

The experience timeline retains titles and dates aligned with Rafał's LinkedIn profile. Responsibilities include PowerShell patching automation for more than 8,000 servers, 24/7 on-call support, client technology-lead responsibilities, on-premises-to-Azure migration and operations, monitoring, development and database restore environments built from production using Azure DevOps pipelines and Bicep, and Active Directory remediation following an attempted intrusion. AI and machine learning are presented as areas of interest rather than unverified professional specialization.

## Accessibility

The page includes a keyboard skip link, visible keyboard focus, semantic landmarks, descriptive image text, and reduced-motion handling. Motion and contrast should still be reviewed in real browsers and with assistive technology before claiming formal WCAG conformance.

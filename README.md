# Rafał Antas — Personal Website

A lightweight, custom static portfolio focused on cloud migration, Azure operations, enterprise infrastructure, and automation.

## Preview locally

No package manager, framework, or build step is required. From the repository root, run:

```sh
python3 -m http.server 4173
```

Then open <http://localhost:4173>.

## Project structure

- `index.html` — page content and social metadata
- `css/portfolio-v2.css` — responsive visual design and motion effects
- `js/site.js` — scroll reveals and pointer interactions, with reduced-motion support
- `images/rafal.jpg` — existing portrait asset, kept unchanged
- `favicon.svg` — custom RA network mark

The page uses system fonts and has no external runtime dependencies. Cloudflare Pages applies `Cache-Control: no-cache, must-revalidate` to static responses so browsers revalidate assets after each deployment. CSS transforms and opacity power the animation; reduced-motion preferences disable it. The site remains a static root-served project, with no repository-level Cloudflare configuration or build command. Cloudflare Pages project settings are managed in the Cloudflare dashboard.

## Content notes

The experience timeline retains titles and dates aligned with Rafał's LinkedIn profile. Responsibilities include PowerShell patching automation for more than 8,000 servers, 24/7 on-call support, client technology-lead responsibilities, on-premises-to-Azure migration and operations, monitoring, development and database restore environments built from production using Azure DevOps pipelines and Bicep, and Active Directory remediation following an attempted intrusion. The current Accenture role is **Cloud Migration & Implementation Specialist**. Cloud experience is described as more than eight years. AI and machine learning are presented as interests in infrastructure, not as an unverified claim of professional specialization.

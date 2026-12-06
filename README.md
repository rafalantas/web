# Rafał Antas — Personal Website

A small, static portfolio for Rafał Antas, focused on enterprise infrastructure, cloud technologies, and professional experience.

## Preview locally

No package manager, build step, or JavaScript runtime is required. From the repository root, run:

```sh
python3 -m http.server 4173
```

Then open <http://localhost:4173>.

## Project structure

- `index.html` — page content and metadata
- `css/main.css` — responsive site styles
- `images/rafal.jpg` — existing portrait asset
- `favicon.svg` — custom RA network mark; `favicon.ico` is retained as a fallback
- `LICENSE-free.txt` — retained attribution terms for the original Creative CV template

The site uses Google Fonts (Manrope and DM Mono) when a network connection is available, with local sans-serif fallbacks.

The page title, search description, and social-sharing metadata use the “Rafał Antas on the Net” identity.

## Hosting

This repository is a static site served from its root. It has no framework, build command, or repository-level Cloudflare configuration. Cloudflare Pages project settings are managed in the Cloudflare dashboard and are not changed by edits to this repository. The original template credit remains in the site footer as required by the retained license notice.

## Content notes

The experience timeline uses role titles and dates from Rafał's LinkedIn profile, with descriptions based on the profile and career details already confirmed in the conversation. It includes PowerShell patching automation for more than 8,000 servers, 24/7 on-call support, client technology-lead responsibilities, on-premises-to-Azure migration and operations, monitoring, development and database restore environments built from production using Azure DevOps pipelines and Bicep, and Active Directory remediation following an attempted intrusion. The current Accenture role is shown as **Cloud Migration & Implementation Specialist**. Cloud experience is described as more than eight years, as confirmed by Rafał. AI and machine learning are presented as areas of interest and practical exploration in infrastructure, not as an unverified claim of professional specialization.

Certification dates are reproduced from the previous site as historical information. Current validity has not been confirmed.

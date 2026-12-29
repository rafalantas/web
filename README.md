# Rafał Antas — Cloud & Infrastructure

Personal portfolio for my work across cloud migration, enterprise infrastructure, operations and automation.

**Live site:** https://rafalonthe.net/

## Focus

- Cloud migration and Azure operations across enterprise and hybrid environments.
- Windows infrastructure, complemented by Linux systems experience.
- Infrastructure automation with PowerShell, Azure DevOps and Bicep.
- Reliability, monitoring, recovery and infrastructure remediation.
- Practical exploration of AI and machine learning for operational analytics.

## Selected engineering projects

### ThermoFLOW

A self-hosted monitoring and analytics platform for a live heating installation. It integrates eModul controller data, ThingSpeak telemetry and Fibaro HC3 events; persists operational history in SQLite; and combines collectors, API services and a dashboard in Docker. The project also includes fuel-consumption analytics and a backup workflow designed around verified database snapshots and off-site storage.

Source: https://github.com/rafalantas/thermoflow

### E-paper energy display

Firmware for a Seeed XIAO ESP32-C3 and a 7.5-inch, 800 × 480 monochrome e-paper display. It presents solar production, battery state, household consumption and energy prices, uses deep sleep between refreshes, and supports release-based OTA firmware updates.

Source: https://github.com/rafalantas/epaper-dashboard

## Run locally

The portfolio is a static site with no package manager, framework or build step.

```sh
python3 -m http.server 4173
```

Open http://localhost:4173.

## Quality checks

```sh
node --check js/site.js
python3 scripts/validate_site.py
```

The dependency-free validator checks document structure, unique IDs, in-page anchors, local assets, image alternatives, metadata, structured data, stylesheet delimiters and security headers. GitHub Actions runs these checks for pull requests and pushes to `master`, then collects Lighthouse reports for review.

## Hosting

The site is served as static files. Cloudflare Pages project settings (custom domain, deployment branch and build settings) are managed in the Cloudflare dashboard. No secrets or runtime API credentials are required by this repository.

The root `_headers` file sets conservative cache revalidation and browser security headers.

## Accessibility and performance

The site includes semantic landmarks, a skip link, visible keyboard focus, descriptive image text and reduced-motion handling. Lighthouse CI collects performance, accessibility, best-practices and SEO audits. Scores should be reviewed against real deployments and devices; this repository does not claim formal WCAG conformance.

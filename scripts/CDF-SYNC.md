# Maintaining the Common Data Foundations

The BIH Competence Tracker is the source of truth. Do not edit generated notes manually. This exporter uses a fixed allowlist of teaching sources and runs the public teaching visual definitions at default inputs to produce static Markdown and SVGs. It does not call the website's private pack, database, grading engine, assessment answer banks or runtime endpoints. It explicitly skips protected/reinforcement quiz visuals.

## Regenerate or verify

With checkouts of both public repositories side by side, use Node.js 22:

```sh
node LEARNING-RESOURCES/scripts/sync-cdf.cjs BIH-competence-tracker LEARNING-RESOURCES --write
node LEARNING-RESOURCES/scripts/sync-cdf.cjs BIH-competence-tracker LEARNING-RESOURCES --check
```

The source-integrity manifest records Git blob SHA-1 values for the selected sources. The checker regenerates and compares the generated course files directly in Common Data Foundations, detecting changed, missing and obsolete generated files. Curriculum count and module-map changes intentionally stop the export for a maintainer to update the mapping. The source scripts run in a bounded Node VM in the read-only generation job; the separate optional PR job only copies the generated document artifact. Never point this exporter at untrusted source code.

Historical reference files and the legacy modules folder are excluded from the generated-file drift check and refresh replacement.

The workflow checks PRs and main pushes and polls website main daily. On scheduled/manual drift it creates a review PR if repository Actions settings permit GitHub Actions to create pull requests. Otherwise the generated artifact remains available; a maintainer can regenerate and open the PR manually. No workflow auto-merges or modifies the website or participant records.

## Limits

This is an export of website repository teaching sources, not a scrape of a particular production account or the protected V2.2 pack. GitHub cannot execute the website simulations, code studio or dynamic progress UI. Static results use the source's default inputs; learners must visit the website to change inputs. SVG and table snapshots should be visually reviewed. V3 official assessment remains authoritative; V5 additions are review teaching, not a grading migration.

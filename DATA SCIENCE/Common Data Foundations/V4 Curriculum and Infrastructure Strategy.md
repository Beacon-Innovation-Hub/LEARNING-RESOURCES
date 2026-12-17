# Common Data Foundations — V4 Open Learning & Interactive Mastery

> Historical V4 strategy. For the website-aligned version, current module order and V5 review status, see [Common Data Foundations](README.md).
Status: approved strategy; implementation and lesson publication remain review-gated.
Date: 2026-12-15. Teaching baseline: Python for Data V2.2 Emphasis and Reinforcement Edition. Application baseline: existing V3 assessment curriculum.

## Mandate
Anyone may read the complete approved teaching notes, worked examples, videos and interactive teaching demonstrations without an account or department prerequisite. Formal practice questions (including answer reveals), code execution, labs, personal progress, mastery attempts and submissions are available only to eligible approved BIH members; existing administrator/assessor privileges and departmental/sequential restrictions remain. Public practice descriptions may invite registration, but no public assessment bank, private answers or test assets. Do not store confidential material in a public Git repository.

## Teaching standard
Teach in simple English and chronological order. For each major concept: precise definition, how and why, basic example, at least three worked variations, line-by-line reasoning, common errors and corrections, interactive exploration when useful, graduated independent practice, industrial/scientific applications woven into the lesson, links to related concepts. Distinguish discrete countable values from continuous quantities that can take any value in an interval; recording precision does not change the underlying variable. Use synthetic or rights-reviewed public data, cite sources and never use private participant data.
The complete V2.2 teaching text must be mapped section by section before publication. Separate worked teaching examples from exercises and answer reveals. Human technical, rights and pedagogical review per pinned revision; no automatic approval just because a file is committed.

## Curriculum and additional formative labs
| Module | Coverage | Additional labs |
| --- | --- | ---: |
| 00 Understanding data | classification, measurement, sources, structure | 4 |
| 01 Python fundamentals | variables, types, operators, conditions, loops, collections, functions, exceptions | 16 |
| 02 NumPy | arrays, axes, broadcasting, numerical statistics | 8 |
| 03 Pandas | DataFrames, import/export, filtering, grouping | 10 |
| 04 Data cleaning | missingness, duplicates, validity, standardisation | 8 |
| 05 Data integration | keys, joins, cardinality, reconciliation | 6 |
| 06 Data visualisation | charts, axes, distributions | 6 |
| 07 EDA | statistics, correlation, outliers, limitations | 6 |
| 08 Validation and documentation | tests, reproducibility, documentation | 6 |
| 09 Integrated foundation | existing capstone | 0 |
| Total | long-term formative target | 70 |

Preserve the existing 34 V3 labs, 188 V3 practice questions, six phase assessments and capstone. V3 practice gate remains 80%; ordinary lab submission advances the sequence; phase assessments and capstone require official 65% pass. Preserve 60 practical / 30 defence / 10 documentation and modification rubric, previous credits, IDs, revisions, all grades and attempt history. The nine legacy labs and assessment contracts must remain traceable, not be added as redundant mandatory gates. New supplementary labs do not alter official marks or progression. Initial pilot: 15 supplementary labs, 100 additional practice questions, 12 new or expanded BILM families, first three modules for controlled study, 5–10 eligible participants.

## Mapping to existing V3 units
Module 00 is new formative orientation. Python maps to labs 01–08; NumPy 09–13; Pandas 14–19; cleaning and integration 20–25; visualisation and EDA 26–30; validation/documentation 31–34; integrated foundation maps to existing capstone. Each concept has a stable ID, slug, source commit/checksum, review state, teaching-only content, approved demonstration references and a separate protected practice mapping. Public URL stays stable across revisions.

## Infrastructure
Canonical curriculum: this repository. Application: https://github.com/learnxul-lang/BIH-competence-tracker. Deployment-pinned approved content, safe Markdown renderer, allowlisted BILM components with validated configuration and static fallback; no arbitrary source scripts. Public views separate from existing /learning/ views. Existing Django/PostgreSQL/Vercel design retained; browser-first isolated Pyodide for approved members only. No untrusted execution in Django; browser test reports advisory. Keep private questions and results out of public HTML, static files, shared caches and analytics. No paid resources without approval.

## SEO and conversion
Public server-rendered routes /learn/, /learn/python-for-data/, /learn/python-for-data/<module>/<lesson>/ with stable descriptive slugs, unique title and description, canonical production URL, breadcrumbs, crawlable related links, sitemap of approved public URLs, robots guidance, staging noindex and access protection. No guarantee of rankings or rich results. Core Web Vitals targets LCP <=2.5s, INP <=200ms, CLS <=0.1 at p75 once field data exists; initial compressed page target <250 KB excluding requested media; no automatic Pyodide or video downloads. Verify production domain and Search Console property, submit sitemap, monitor indexing/clicks/impressions/CTR. First-party conversion events: public_lesson_view, simulation_interaction, practice_cta_click, registration_started, registration_submitted, membership_approved, first_practice_completed. Deduplicate server events, respect consent/retention, unknown source stays unknown, never send personal data or grades to marketing analytics.

## Release sequence
1. alpha.1: public route boundary, pinned representative teaching content, permission regression.
2. alpha.2: complete V2.2 lesson mapping and instructor review.
3. alpha.3: metadata, canonical URLs, sitemaps, breadcrumbs, redirects.
4. alpha.4: initial 12 reusable BILM component families; accessible controls, independent instances, accurate boundaries.
5. alpha.5: 100 new practice questions, 15 supplementary labs; approved member access.
6. alpha.6: protected Python Studio, pinned datasets, NumPy/Pandas/Matplotlib compatibility, limits/reset.
7. alpha.7: mastery reinforcement and existing assessment integration.
8. beta.1: verified Search Console and privacy-conscious conversion reporting.
9. rc.1: synthetic accounts, controlled pilot, security/accessibility/performance and full regression.
10. 4.0.0: approved production release; remaining 55 labs in later increments.

## Acceptance and governance
100% teaching section mapping and reviewed published lessons; 100% published simulations passing functional checks; 100% existing assessment regression and grade preservation; >=95% runtime startup on supported devices; zero unresolved critical/high security defects or known protected-route bypass. Evaluate equivalent baseline/post-learning/delayed recall, not page counts alone. Use separate staging database with synthetic records; additive migrations only, verify backups and record integrity, preserve rollback compatibility. No production rollout or spending until explicitly approved. No real user data in Git. All test claims require actual evidence. Production hostname, hosting capacity and Search Console ownership are unresolved.

## V4 release candidate integration record
The V2.2 teaching-only projection is committed as V2.2 Teaching Lessons.json (43 individual pages across all ten modules; Git blob b59f69ab1a44b1fd201a3302acbeb77f1490c4bc, source commit 3d902bca2a95d4701f86ee6e6f7ef3b04695d732). Formal practice content and answer reveals are excluded from public teaching. Six module-level guide links and two course video links are retained in the application. Initial private pack: 373 practice activities including 100 new exact-check questions, plus 15 supplementary labs; keep private pack outside public Git and approve/import securely. 46 public teaching variants; two quiz markers intentionally restricted. Official V3 curriculum remains unchanged. Stable release depends on instructor and rights review, CI, controlled pilot, security and deployment verification. The remaining 55 supplementary labs remain follow-on work.

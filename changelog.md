# Changelog

## 2026-12-22: second edition

### Site

- moved from Material for MkDocs to Zensical, with the top bar and theme of the other docs sites
- 100 overlapping pages became 48 in nine tabs, and all 99 old addresses forward to the new pages
- 23 pages that contained only a title are written or merged
- new: illustrations of every attack type, nine charts and three calculators
- Mermaid diagrams are replaced, so pages load nothing from other servers
- new checks for links, sections, redirects, images and charts run on every push

### Corrections

- removed invented statistics, bank case studies, prices, conversion rates and a return on investment of 80x; [real incidents](docs/attacks/incidents.md) with sources replace them
- iBeta: levels, limits and effort follow the lab's own page, and a letter is no longer called a certificate
- NIST: requirements come from SP 800-63A-4, and the PAD test of 2023 is described as closed
- APCER and BPCER are no longer mixed with the error rates of a face match
- challenges and pulse signals are no longer described as proof against live face swaps
- injection attacks have their own pages and their own standard (CEN/TS 18099)
- SafetyNet and bitcode are gone; Play Integrity and App Attest take their place
- India: storage and transfer rules separate RBI from the data protection law
- monitoring no longer shows APCER and BPCER for live traffic, which nobody can measure without labels
- one score scale everywhere: 0 to 100, higher is more likely live

## Before 2026-12: advanced pages

- added `docs/12-fusion-and-meta-model.md`
- added `docs/13-dataset-strategy.md`
- added `docs/14-score-calibration-and-thresholding.md`
- added `docs/15-error-analysis.md`
- added `docs/16-monitoring-and-operations.md`
- added `docs/17-security-hardening.md`
- added `docs/18-device-and-platform-matrix.md`
- added `docs/19-model-governance.md`
- added `docs/20-faq.md`
- added `docs/21-troubleshooting.md`
- added `docs/22-case-studies.md`
- added `docs/23-system-architecture.md`
- added `docs/appendix/A8-attack-coverage-matrix.md`
- added `docs/appendix/A9-data-collection-and-labeling.md`
- added `docs/appendix/A10-experiment-design.md`
- extended MkDocs navigation for engineering, governance, troubleshooting, and architecture pages
- updated `README.md`, `docs/index.md`, `docs/00-overview.md`, and `docs/11-advanced-topics.md` to link the new pages

## Before 2026-12: practical pages

- added `docs/05-real-world-examples.md`
- added `docs/06-api-and-response-examples.md`
- added `docs/07-decision-logic.md`
- added `docs/08-evaluation-playbook.md`
- added `docs/09-common-failures.md`
- added `docs/10-product-guide.md`
- added `docs/11-advanced-topics.md`
- extended MkDocs navigation for the practical playbook path
- updated `README.md`, `docs/index.md`, `docs/00-overview.md`, and `docs/04-best-practices.md` to link the new pages

## 2026-03-18

### Navigation and usability polish
- added stronger in-page navigation across the main guide
- added **Who should read this page** sections to the main docs
- added **Related docs** and **Read next** sections
- added simple comparison tables to key pages
- added simple Mermaid diagrams for reading flow, eKYC flow, pipeline view, deployment view, and lifecycle view
- added appendix back-links to the main guide
- enabled MkDocs previous/next page navigation support
- added Mermaid initialization script for the docs site

### Earlier updates
- reorganized the repo into a simpler main guide plus appendix structure
- rewrote main guide pages in simpler English
- fixed non-clickable internal links across overview, README, and appendix pages

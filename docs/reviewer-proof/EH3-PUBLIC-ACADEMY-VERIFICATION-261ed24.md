# EH3 Public Academy Verification — commit 261ed24

**Exhibition:** An Infrastructure Odyssey  
**Authoritative source:** `Infrastructure-Academy/infra-acad003`, `main`, GitHub Pages `/docs`  
**Public host:** https://www.infrastructure-academy.com  
**Verification method:** public browser render, final post-load view, page text inspection, and screenshot capture  
**Verification date:** 12 December 2026 (Asia/Singapore session)

## Result

All twelve public Hall routes were opened on the authoritative Academy host and checked after the supplied iCard image finished rendering. Each route showed its correct Hall marker, relay title, era, supplied card image, and the five authored sensory fields: Sight, Sound, Touch, Smell, and Temperature.

| Hall | Relay | Public route | Permanent screenshot |
|---:|---|---|---|
| 1 | Fire | [Hall 1](https://www.infrastructure-academy.com/explore/1/?proof=261ed24) | `eh3-public-hall-01.webp` |
| 2 | Tree | [Hall 2](https://www.infrastructure-academy.com/explore/2/?proof=261ed24) | `eh3-public-hall-02.webp` |
| 3 | River | [Hall 3](https://www.infrastructure-academy.com/explore/3/?proof=261ed24) | `eh3-public-hall-03.webp` |
| 4 | Horse | [Hall 4](https://www.infrastructure-academy.com/explore/4/?proof=261ed24) | `eh3-public-hall-04.webp` |
| 5 | Roads | [Hall 5](https://www.infrastructure-academy.com/explore/5/?proof=261ed24) | `eh3-public-hall-05.webp` |
| 6 | Ships | [Hall 6](https://www.infrastructure-academy.com/explore/6/?proof=261ed24) | `eh3-public-hall-06.webp` |
| 7 | Loom | [Hall 7](https://www.infrastructure-academy.com/explore/7/?proof=261ed24) | `eh3-public-hall-07.webp` |
| 8 | Rail | [Hall 8](https://www.infrastructure-academy.com/explore/8/?proof=261ed24) | `eh3-public-hall-08.webp` |
| 9 | Engine | [Hall 9](https://www.infrastructure-academy.com/explore/9/?proof=261ed24) | `eh3-public-hall-09.webp` |
| 10 | AAA Triad | [Hall 10](https://www.infrastructure-academy.com/explore/10/?proof=261ed24) | `eh3-public-hall-10.webp` |
| 11 | Orbit | [Hall 11](https://www.infrastructure-academy.com/explore/11/?proof=261ed24) | `eh3-public-hall-11.webp` |
| 12 | Human Nodes | [Hall 12](https://www.infrastructure-academy.com/explore/12/?proof=261ed24) | `eh3-public-hall-12.webp` |

## Evidence directory

The twelve final rendered browser screenshots are stored in `docs/reviewer-proof/eh3-public/`. The earlier Hall 1–3 browser HTML records remain in the sandbox evidence directory; final rendered public views were also captured for Halls 4–12. SHA-256 checksums for the evidence files were generated at capture time in the session log.

## Deployment correction record

EH3 was initially published to the wrong temporary Twin Earth host. That was a deployment-source mistake. The corrected production source is now `Infrastructure-Academy/infra-acad003`, serving `www.infrastructure-academy.com`; the Academy homepage and existing EH2/archive material were preserved. This record is evidence of the corrected production publication and must not be interpreted as authorising Twin Earth as a source of truth.

## Readability update — commit 6cca42b

The shared `RelayICardLanding` component was updated so all twelve Hall routes use larger sensory specification text: 15 px with 1.5 line-height on compact screens and 16 px from the small-screen breakpoint, with sensory labels increased to 12 px. TypeScript checks passed. All twelve live Academy route shells were then checked over HTTP and reference the new bundle `assets/index-CRnZe5Re.js`. A final post-load browser screenshot of the enlarged Hall 12 panel is preserved as `eh3-public-hall-12-readable-6cca42b.webp`.

## EH3 navigation correction — source fix

The mobile screenshot review identified that the EH3 bottom-nav item was hard-coded to the temporary `realityeng-epdhlkrn.manus.space` host. The source navigation was corrected to `https://www.infrastructure-academy.com/explore/prologue`, and the public prologue header now visibly identifies itself as `EH3 · DAVID PROLOGUE`. The corrected bundle is deployed to all twelve Academy Hall shells; the new bundle contains the Academy EH3 URL and no Twin Earth URL.

## Public navigation screenshot — commit 419083c

The corrected public prologue was rendered at `https://www.infrastructure-academy.com/explore/prologue/?proof=419083c`. The final screenshot shows the explicit `EH3 · DAVID PROLOGUE` marker, while the live bundle check confirms the EH3 navigation destination is the Academy host and contains no `realityeng-epdhlkrn.manus.space` URL. Evidence: `eh3-public-prologue-navigation-419083c.webp`.

## Independent audit — 12 December 2026

The independent audit is recorded in `EH3-INDEPENDENT-AUDIT-2026-12-12.md`. It confirms the twelve supplied iCards and Hall routes as a credible prototype specification layer, but records that the Guimet-equivalent continuous 3D digital-twin claim is not yet met on the public Academy deployment: the source walk scene exists, while `https://www.infrastructure-academy.com/eh3/` returned HTTP 404 during the audit. The report includes the auditor-facing mission statement, benchmark comparison, M+ accessibility comparison, evidence inventory, and release blockers.

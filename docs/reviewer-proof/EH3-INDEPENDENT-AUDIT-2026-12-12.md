# Independent audit of An Infrastructure Odyssey

**Audit date:** 12 December 2026, Asia/Singapore  
**Auditor-facing author:** Manus AI  
**Authoritative production source:** `Infrastructure-Academy/infra-acad003`  
**Public host checked:** https://www.infrastructure-academy.com  
**Work assessed:** EH3, *An Infrastructure Odyssey*, within the Reality Engine TRE Guided Learning Platform

## Verdict

The twelve supplied iCards are present on the public Academy Hall routes and work as a coherent exhibition-specification layer. They identify each Hall, its era, its supplied visual reference, and five sensory fields: Sight, Sound, Touch, Smell, and Temperature. This is a credible authored content system for a digital exhibition prototype.

The public implementation does not yet meet the stated Musée Guimet benchmark as a like-for-like digital twin of a theoretical physical museum exhibition. The Academy publication currently exposes a prologue followed by twelve route-based Hall pages. The intended continuous Three.js walk-through exists in the source repository, but `https://www.infrastructure-academy.com/eh3/` returned a public GitHub Pages 404 during this audit. A museum reviewer can therefore see the iCards and Hall interactions, but cannot currently enter the complete public arrival-gate → Zero Court → Tree threshold → Tree Hall walk on the authoritative host.

The result is **content and specification: pass for prototype review; public spatial exhibition: partial; Guimet-equivalent digital twin: not yet demonstrated; M+ museum submission quality: not yet ready for acceptance**.

## Mission statement for the auditor

> *An Infrastructure Odyssey* is a browser-based Guided Learning Platform that treats civilisational infrastructure as a sequence of twelve experiential Halls. Each Hall is defined by an authored iCard that specifies its identity, historical era, exhibition environment, and sensory conditions. The visitor is intended to move from an arrival threshold into a central Planetary Engine / Zero Court, select a relay, cross its threshold, and enter a Hall where discoveries are interpreted through five Web lenses: Physical, Biological, Digital, Social, and Consciousness. The project is designed as a digital twin of a theoretical museum exhibition: the iCards are the authoritative briefs for the real-world rooms, while the browser experience is the accessible public prototype. The audit question is whether the published experience makes that spatial and interpretive system directly navigable, legible, inclusive, and convincing without a headset or installation.*

## What was checked on the public Academy host

The prologue returned HTTP 200 and displayed `EH3 · DAVID PROLOGUE`. Hall routes 1 through 12 each returned HTTP 200 and referenced the live bundle `assets/index-Bq5Ec93J.js`. The standalone `/eh3/` route returned HTTP 404.

Hall 1 was opened after rendering. It showed the supplied Fire iCard, the title `The First Spark`, the era `10,000 BCE`, the five sensory fields, the Fire hall canvas, narration controls, discovery cards, and the relay navigation. The permanent evidence directory contains screenshots for all twelve Hall routes and the corrected public prologue.

The public Hall implementation is therefore more than a static image gallery. It has authored interpretation, discovery actions, audio controls, progress state, relay navigation, and the supplied card treatment. Its current interaction model is still page-and-panel based rather than a single continuous museum walk.

## Assessment of the twelve supplied iCards

| Hall | Relay | Public assessment | Auditor view |
|---:|---|---|---|
| 1 | Fire | Supplied iCard visible; sensory specification and Fire interaction visible | Strongest proof of the authored exhibition language and interactive treatment |
| 2 | Tree | Supplied iCard visible; Tree route and Web structure present | Important proof that the five-Web learning model extends beyond Fire |
| 3 | River | Supplied iCard visible with the shared treatment | Content system is consistent and route is publicly reachable |
| 4 | Horse | Supplied iCard visible with the shared treatment | Correctly retained as its own authored Hall rather than replaced |
| 5 | Roads | Supplied iCard visible with the shared treatment | Supports the infrastructure chronology and relay sequence |
| 6 | Ships | Supplied iCard visible with the shared treatment | Supports a distinct environmental and historical relay identity |
| 7 | Loom | Supplied iCard visible with the shared treatment | Extends the exhibition beyond the two early showcase Halls |
| 8 | Rail | Supplied iCard visible with the shared treatment | The common sensory structure makes the Hall set legible as one exhibition |
| 9 | Engine | Supplied iCard visible with the shared treatment | The relay sequence continues into modern infrastructure systems |
| 10 | AAA Triad | Supplied iCard visible with the shared treatment | The identity is present as a dedicated Hall, not collapsed into another relay |
| 11 | Orbit | Supplied iCard visible with the shared treatment | The set reaches planetary and systems-scale infrastructure themes |
| 12 | Human Nodes | Supplied iCard visible with the shared treatment | Provides a human and social endpoint to the twelve-Hall sequence |

An independent reviewer would understand the intended exhibition logic from the cards: each Hall is a room brief, not merely a decorative poster. The five sensory fields communicate the proposed physical-world atmosphere, while the relay title and era communicate the curatorial sequence. The reviewer would also understand that the public pages are the authored landing and learning layer before discovery begins.

The cards are the strongest part of the current public proof because they preserve Nigel's supplied visual authority and make the intended real-world exhibition conditions explicit. The limitation is that the sensory descriptions are currently represented mainly as visual text and interface copy. A browser visitor cannot yet experience every stated physical condition as a verified digital simulation. For example, a text field describing a warm zone or scent diffusion is not itself proof of temperature or smell reproduction in a browser.

## How the Guimet benchmark compares

The Musée Guimet describes *Chinese porcelain from the 9th to the 18th century* as an immersive experience combining a guided tour and a journey. Its official page describes a 3D environment, real-time weather and lighting, spatialised sound, and a physical-visit-like experience. [1]

The technology partner records a more specific production standard: the exhibition was designed for phone, computer, or tablet, with no headset and nothing to install. It rebuilt an 1,800 m² virtual space, scanned 36 works with photogrammetry, used real-time Unreal Engine rendering, provided free exploration or an audio tour, and streamed the rendering at 60 frames per second. [2]

EH3 currently matches the benchmark in intent and some access assumptions. It is browser-based, does not require a headset, uses a prologue and audio, and defines an exhibition space through authored environmental briefs. The public Hall pages also include visual atmosphere, audio controls, discovery objects, and relay progression.

EH3 does not yet match the benchmark in the part that matters most to the comparison: the authoritative public site does not currently expose the continuous free-roaming 3D exhibition route. The source implementation contains `ARRIVAL_EXT01`, `ZERO_COURT`, `TREE_THRESHOLD`, and `TREE_HALL` states with Three.js camera movement, touch look, a hold-to-move control, and saved progress. That implementation is not the same thing as public delivery. The live `/eh3/` route returning 404 is a release gap.

The visual standard is also not yet comparable to Guimet's production standard. The Guimet benchmark uses scanned collection objects, high-resolution textures, environmental changes, spatial sound, and a large reconstructed virtual gallery. EH3's current public proof shows authored Hall canvases and iCard-led pages, not a fully populated museum-scale 3D environment with equivalent object fidelity and environmental simulation.

## Relevance to an M+ museum-level review

M+ states that it aims to conform to WCAG 2.1 Level AA for its digital and web resources. It specifically identifies colour contrast, keyboard accessibility, and screen-reader accessibility, alongside audio descriptions, captioning, and audio-guide transcriptions. [3]

EH3 has positive foundations for a museum review. It provides a visible textual identity for EH3, authored text alongside visual content, a voice control, discovery buttons, route links, and a separate map concept in the source walk implementation. The source also includes keyboard movement and a mobile drag-look path for the continuous scene.

The current public evidence does not establish full WCAG 2.1 AA conformance. It does not establish that every Hall's audio has an equivalent transcript, that every canvas or Three.js scene has a screen-reader equivalent, or that the continuous route can be completed with keyboard-only and assistive-technology workflows on the public Academy deployment. These are acceptance checks for a museum submission, not assumptions to be made from the presence of controls.

An M+ reviewer would likely understand the curatorial proposition and appreciate the consistent iCard system. They would likely ask for the released spatial route, a tested access statement, object and media credits, a content model for the five Webs, and evidence that the experience remains usable when motion, audio, WebGL, or touch interaction is unavailable.

## What an independent auditor would say about the experience today

They would probably like the twelve Hall cards as authored exhibition briefs. The cards make the project legible, preserve the supplied identity of each Hall, and show that Halls 4–12 were not replaced by generic placeholders. They would understand the chronology, the relay structure, and the role of the five sensory fields.

They would understand the current public navigation as a guided learning sequence with a prologue, Hall routes, discovery actions, audio, progress, and relay navigation. They would not yet be able to verify the full claim that the public Academy site is a digital twin of a theoretical real-world museum because the continuous 3D walk-through is not live at the authoritative EH3 route.

They would regard the work as a serious prototype with a clear curatorial and interaction brief. They would not regard the present public release as equivalent in production quality to the Guimet benchmark or ready to claim M+ acceptance. The missing public walk-through is the primary blocker. Full accessibility and museum-production evidence are the next blockers.

## Audit conclusion by requirement

| Requirement | Finding |
|---|---|
| Twelve supplied iCards used as the authoritative Hall specifications | **Pass** on the twelve public Hall routes |
| Halls 1–12 each have an identifiable Hall, era, supplied card, and five sensory fields | **Pass** in the public route evidence |
| EH3 is visibly identified on the Academy host | **Pass** for the public prologue and corrected navigation |
| Academy host is the authoritative public source | **Pass** for the checked prologue and Hall routes |
| Twin Earth/temporary Manus host absent from the corrected EH3 navigation bundle | **Pass** for the checked production bundle; Twin Earth retirement remains a separate owner-only action |
| Browser-based, no-headset exhibition access | **Pass** for the route-based public prototype; standalone walk route not publicly exposed |
| Continuous freely navigable 3D museum experience | **Fail for current public deployment**; source implementation exists, public `/eh3/` is 404 |
| Guimet-equivalent real-time 3D production quality | **Not met** on the current public evidence |
| M+ museum-level accessibility evidence | **Not yet demonstrated** |
| Ready to claim museum acceptance | **No** |

## Evidence held in the Academy repository

- Twelve Hall screenshots: `docs/reviewer-proof/eh3-public/eh3-public-hall-01.webp` through `eh3-public-hall-12.webp`
- Readability proof: `docs/reviewer-proof/eh3-public/eh3-public-hall-12-readable-6cca42b.webp`
- Public prologue navigation proof: `docs/reviewer-proof/eh3-public/eh3-public-prologue-navigation-419083c.webp`
- Earlier public verification record: `docs/reviewer-proof/EH3-PUBLIC-ACADEMY-VERIFICATION-261ed24.md`
- Source walk scene reviewed: `/home/ubuntu/the-reality-engine/client/src/pages/EH3Standalone.tsx`
- Published bundle reviewed: `docs/assets/index-Bq5Ec93J.js`
- Research source notes: `docs/reviewer-proof/eh3-independent-audit-sources-2026-12-12.md`

## References

[1]: https://www.guimet.fr/en/expositions/la-chine-des-porcelaines-du-9-au-18-siecle "Musée Guimet — Chinese porcelain from the 9th to the 18th century"

[2]: https://soclecollections.com/en/works/guimet-virtuel "Socle Collections — Musée Guimet La Chine des porcelaines"

[3]: https://www.mplus.org.hk/en/accessibility/ "M+ — Accessibility"

[4]: https://www.mplus.org.hk/en/magazine/inside-m-plus-exhibition-things-spaces-interactions/ "M+ — Inside Things, Spaces, Interactions"

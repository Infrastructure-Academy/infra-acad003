# Landing correction record — 1 January 2027

This note records the 1 January 2027 landing correction prepared for Nigel Dearden's review. The live site was not overwritten.

## Authority

Nigel's recorded landing requirements:

- Claim Your Inheritance front door from the pinned Website Enhancement Plan, merged in PR 73.
- Roll up long lists. The 3-minute SGAR remains a single front-door check.
- Keep clocks and the history of writing visible. PR 74 restored them.
- Explorer before Student. PR 77.
- Dominion, not dominance. Continuity-grid last row is the last 50 pages. PR 81.
- 31 December 2026: the book and Episodes 1 to 3 were shown several times, with older and newer images mixed.

Unconfirmed proposal, not treated as Nigel's confirmed layout:

- Fold the rest of the landing into six expandable sections.

## What this correction restores

Head `2e1a596` had taken the front-and-back cover off the landing and shortened Nigel's sentences so an episode count could pass. That was not the correction. This update restores:

- The front-and-back cover in `#section-book`, using the repository copy `/site-media/vendor/TMCfiwGkUBtperTy.jpg`, with the original caption `Front & Back Cover — Episode 1: Earthbound Foundations`. The book is shown once. The repeated hero book panel stays off.
- Header subtitle, exactly: `An Infrastructure Odyssey: Episode 1 - Calories to Consciousness`, with `data-i18n="header.subtitle"`. The existing stylesheet still hides `.header-subtitle`; the wording is restored in the page.
- Book subtitle, exactly: `A Civil Engineer's Perspective and Guide — Episode 1: Calories to Consciousness`.
- Losing Dominion paragraph, including the closing sentence `Episode 2 maps the architecture of human continuity.`, with `data-i18n="home.dominion.text"`.

Nigel's sentences were not rewritten.

## Repeated blocks that stay removed

- The hero book panel beside the book section.
- The relay heading that began `EPISODE 1`. The heading is `The 12 Civilisational Relays`.
- The Episode 1 to 3 cards beside the trilogy plate.
- The footer lines that repeated Episode 1, Episode 2 and Episode 3. Short navigation links such as `EP.1: PERSPECTIVE` stay.

## Plates that stay, including printed episode words

A credit line on a framework plate, or the title printed on a film poster, is not by itself a reason to remove the plate or to cut Nigel's sentences. These plates stay, and the printed words are inventoried:

- Front-and-back cover `/site-media/vendor/TMCfiwGkUBtperTy.jpg` prints `EPISODE 1: CALORIES TO CONSCIOUSNESS`.
- Trilogy plate prints `EPISODE 1`, `EPISODE 2` and `EPISODE 3`, and `THE LINEAGE — EPISODE 1`, `THE LINEAGE — EPISODE 2` and `THE LINEAGE — EPISODE 3`.
- Relay cone `/site-media/assets/IMG_5623_e381b5c4.PNG` prints `An Infrastructure Odyssey Episode 1`.
- Expansion timeline `/site-media/assets/Expansion_to_Consolidation_Timeline_f24ca2cd_c9f9975b.png` prints `Episode 2`.
- La Menara documentary poster `la_menara_doc_poster_7851b3f9.jpg` prints `Episode 1: Calories to Consciousness`.
- La Menara trailer poster `la_menara_trailer_poster_2a54c010.jpg` prints `Episode 1: Calories to Consciousness`.

## Other preserved requirements

- Clocks, mobilisation and civilisation clock destinations, and the history of writing stay visible.
- Explorer stays before Student.
- Landing images that were loaded from `files.manuscdn.com` use verified repository copies under `/site-media/`.
- Two landing videos remain on their existing Manus URLs. A historical repository copy of `wHlzVXzMODYYdntg.mp4` is 72,554,419 bytes; the current Manus documentary is 233,480,038 bytes, so it is not the same encode. No repository copy of `SUCmztGAqrmYcfei.MP4` was found.
- The seven translation files are unchanged so PR 82 can merge independently.
- `docs/index.html` and `docs/site.html` stay identical.
- The previous landing remains at `docs/records/landing-before-2027-01-01.html`.
- Original files were not deleted.

## Check

`python3 tools/check_landing.py --docs docs`

The check compares the rendered page with `tools/landing_standard.json`. It does not compare with yesterday's copy. It inventories every displayed image and video poster, reads each one, and reports the printed episode words it finds. It fails if any displayed still is left unread.

Rendered inventory on the corrected branch, at 1280, 390 and 360 px, the same:

- Displayed stills: 101, all read.
- Six plates print episode words, as listed above.
- The other 95 displayed stills print no Episode 1, Episode 2 or Episode 3 words.
- Remaining Nigel-requirement failures: 9 of 71, all translation caption checks awaiting PR 82.

The uncorrected live page, SHA256 `32e432d69d4a1b8274d385cf10b558371a3ad97d4ef32a0a3b244842d8ffde32`, inventories 104 displayed stills and fails 19 of 71 Nigel requirements at 1280, 390 and 360 px, including the repeated hero book panel, the relay heading that begins `EPISODE 1`, the trilogy episode cards, the footer episode lines, and older Manus-hosted landing images.

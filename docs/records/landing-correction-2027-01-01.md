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

## What this correction does

- Presents the book once, in `#section-book`. The unique panorama stays with that book presentation.
- Keeps Movie and Game in the hero row.
- Keeps the trilogy vision plate as the one presentation of Episodes 1, 2 and 3. The plate prints those episode names. The separate episode cards beside it are removed. The plate file is unchanged.
- The front-and-back cover file stays in the repository. It is not shown on the landing, because the cover prints Episode 1 and the trilogy plate is the one episode presentation.
- Removes the repeated Episode 1 lines from the header subtitle and the book section. The original wording remains in `docs/records/landing-before-2027-01-01.html`.
- The Losing Dominion paragraph stays. The closing clause that named Episode 2 is removed from the landing so it is not a second Episode 2 presentation. The original sentence remains in the preserved landing record.
- Keeps the unique 12-relay card map, clocks, mobilisation and civilisation clock destinations, and the history of writing.
- Points landing images that were loaded from `files.manuscdn.com` at verified repository copies under `/site-media/`.
- Uses the current River Valley Civilization poster already on the movies catalogue.
- Restores the portrait cover on phone widths. A previous mobile rule had hidden it.
- Removes the hidden mobile framework carousel, which repeated the same plates already shown in the framework section.
- Leaves two landing videos on their existing Manus URLs. A historical repository copy of `wHlzVXzMODYYdntg.mp4` is 72,554,419 bytes; the current Manus documentary is 233,480,038 bytes, so it is not the same encode. No repository copy of `SUCmztGAqrmYcfei.MP4` was found. The movies-catalogue Reality Engine trailer is a different file.
- Leaves Manus tool links unchanged.
- Leaves the seven translation files unchanged so PR 82 can merge independently.
- Keeps `docs/index.html` and `docs/site.html` identical.
- Preserves the previous landing as `docs/records/landing-before-2027-01-01.html`.

## Check

`python3 tools/check_landing.py --docs docs`

The check compares the rendered page with `tools/landing_standard.json`. It does not compare with yesterday's copy. It counts visible presentations, including words printed on the trilogy plate and the front-and-back cover. It fails when a plate prints an episode that is also presented elsewhere.

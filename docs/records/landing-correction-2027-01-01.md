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
- Presents Episode 1 once, in the book section, which is Episode 1.
- Presents Episode 2 and Episode 3 once each, as the trilogy cards.
- Keeps the unique 12-relay card map. The map heading no longer presents Episode 1 a second time.
- Turns the footer episode lines into short navigation links. A short navigation link is not a second presentation.
- Keeps the trilogy vision plate, clocks, mobilisation and civilisation clock destinations, and the history of writing.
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

The check compares the rendered page with `tools/landing_standard.json`. It does not compare with yesterday's copy.

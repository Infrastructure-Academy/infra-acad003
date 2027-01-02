# Landing correction record — 2 January 2027

This note continues draft PR 83 on `cursor/landing-dedupe-images-0ff7`. The live site was not overwritten. The live homepage SHA256 remains `32e432d69d4a1b8274d385cf10b558371a3ad97d4ef32a0a3b244842d8ffde32`.

## Relay heading

On main, the relay heading is `EPISODE 1 — THE 12 CIVILISATIONAL RELAYS + FRACTAL CONNECTOR`, with `data-i18n="home.relays.title"`. The earlier draft removed the repeated Episode 1 label and also removed `+ FRACTAL CONNECTOR` and the translation key.

The English heading is now `THE 12 CIVILISATIONAL RELAYS + FRACTAL CONNECTOR`, with `data-i18n="home.relays.title"`.

Only Chinese has an existing `home.relays.title` translation: `第一集 — 12个文明接力 + 分形连接器`. The seven translation files were not edited, so PR 82 can still merge independently. The landing page keeps that existing Chinese wording and removes only the repeated episode label, leaving `12个文明接力 + 分形连接器`. The other six languages have no `home.relays.title` key, so they keep the English heading.

## Race Tracker

`RACE TRACKER` pointed to `/race`, which returned HTTP 404 on 2 January 2027. Repository history shows `/race` was the Manus Race Tracker route. No `race.html` or `race/index.html` was ever published on GitHub Pages. The 12 November 2026 hygiene note recorded that `/race` navigation was removed and the 8th Scholar card was marked COMING SOON.

`docs/x-growth-race.html` is the Academy race-board page under its own name. `docs/news.html` already says a separate race board, if kept, lives there and not on News. The page is a stub. It does not invent follower counts. The residual Manus host `xgrowthtrk-2a93yo5z.manus.space` still titles itself IAAI X Growth Race Tracker, but that host was also the NEWS door and was not used as the restored destination.

`docs/race.html` now opens `/x-growth-race.html`, following the existing `/icards` redirect pattern. The landing link stays `/race`. The grouped EXPLORE menu now includes RACE TRACKER so the link remains reachable after navigation optimisation.

## Other landing links and anchors

- CHARTER pointed to `site.html#charter`, but the charter section id is `section-charter`. The landing link and the grouped CHARTER link now use `#section-charter`.
- The homepage changelog pointed to `site.html#leaderboard`. The leaderboard widget is now wrapped with `id="leaderboard"`.
- Rendered landing links and anchors otherwise resolve, except `/nodes`.

## Unresolved

- `/nodes` is still linked from the grouped PEOPLE menu as NODE REGISTER. It was a React and database route. No public Node Register page exists in the repository. The archive note `DCSN_NODE_REGISTER.md` was not published.
- Two landing videos still load from `files.manuscdn.com`:
  - `wHlzVXzMODYYdntg.mp4`, 233,480,038 bytes, SHA256 `4702c8b5f646711d84a7e8f46e9836bc3e3c80cfbe1078d7f86fb2ad3188b827`. A historical repository copy is 72,554,419 bytes, SHA256 `dedd0aee1fcee223fb938c39c02823d87ac9ffb6f45ff5146b54945c16026e8e`, so it is not the same encode. The current file exceeds GitHub's file limit.
  - `SUCmztGAqrmYcfei.MP4`, 43,917,375 bytes, SHA256 `6b6400f699e637467d18dfe1912770449c03bcd95295656ce9f4e16c9a475bb3`. No repository or Academy-hosted copy of that file was found. The movies-catalogue Reality Engine trailer is a different file.
- The seven translation caption checks remain until PR 82 merges.

## Unique trilogy and footer content

The Episode 1 to 3 cards stay removed as repeated presentations. Their unique subtitles and descriptions are restored under the trilogy plate, with the original translation keys. Episode destinations remain `/volumes/volume1/index.html`, `/volumes/volume2/index.html`, and `/play`. The footer keeps the short EP.1, EP.2 and EP.3 navigation links.

## Preserved

- Book cover, Nigel's exact sentences, clocks, clock destinations, history of writing, and Explorer before Student.
- The unconfirmed six-section fold was not applied.
- `docs/index.html` and `docs/site.html` stay identical.
- Original files were preserved. This record sits beside `docs/records/landing-correction-2027-01-01.md`.

## Check

`python3 tools/check_landing.py --docs docs`

Corrected branch at 1280, 390 and 360 px: 11 of 118 Nigel-requirement failures. Two are the unresolved `/nodes` link on home and site. Nine are translation caption checks awaiting PR 82. Relay headings, race route, restored anchors, unique trilogy descriptions, book cover, and image inventory passed.

Uncorrected live page at 1280, 390 and 360 px: 34 of 118 Nigel-requirement failures, including `/race` 404, the unrestored relay heading, and the repeated presentation blocks.

# Race Tracker and Node Register — 2 January 2027

This note continues draft PR 83 on `cursor/landing-dedupe-images-0ff7`. The live site was not overwritten. The live homepage SHA256 remains `32e432d69d4a1b8274d385cf10b558371a3ad97d4ef32a0a3b244842d8ffde32`.

The earlier note `docs/records/landing-correction-2027-01-02.md` is preserved. That note recorded the redirect from `docs/race.html` to `docs/x-growth-race.html`. That redirect does not stand.

## Race Tracker

`RACE TRACKER` stays pointed at `/race`. `docs/race.html` is now a self-contained read-only page. It does not open `docs/x-growth-race.html`.

`docs/x-growth-race.html` is unchanged. It remains an internal stub and is not the public Race Tracker door.

The restored page uses the original visitor-facing form and wording from the Academy Race Tracker, and the filtered public record captured on 2 January 2027:

- Title: `X FOLLOWER RACE TRACKER`
- Subtitle: `Construction Programme S-Curve — 19 → 1,000 in 60 Days`
- Period: 13 March 2026 to 12 May 2026
- 61 snapshot rows, Day 0 to Day 60
- Two recorded actual follower counts: 28 on 13 March 2026 and 29 on 14 March 2026
- Missing actuals, gains, posts, replies and notes are left missing

The page states that this is the historical record, not a current live follower count. It does not seed targets, log a day, or depend on the old Manus host.

## Node Register

`/nodes` is now `docs/nodes.html`, a self-contained read-only page. The landing PEOPLE menu still labels it `NODE REGISTER` and points to `/nodes`.

The restored page uses the original visitor-facing form and the filtered public register captured on 2 January 2027:

- Title: `DCSN NODE REGISTER`
- Subtitle: `Diamond-Class Spider Network — Confirmed Nodes`
- 17 confirmed nodes
- 12 pending nodes
- 5 challenge cards
- Footer: `Per Arya Ad Astra — The Network Assembles — iAAi`

No email addresses, user IDs, admin editing, adding, seeding or logging are on the page. The page does not depend on the old Manus host.

## Landing links

- `RACE TRACKER` remains in the landing navigation and in the grouped EXPLORE menu, pointing to `/race`.
- `NODE REGISTER` remains in the grouped PEOPLE menu, pointing to `/nodes`.
- On a phone width, both links are reached through the hamburger menu, then EXPLORE or PEOPLE.

## Check

`tools/check_landing.py` now opens `/race` and `/nodes` and checks the restored content. A successful HTTP response, or the internal stub, is not enough.

## Unresolved

- Two landing videos still load from `files.manuscdn.com`:
  - `wHlzVXzMODYYdntg.mp4`, 233,480,038 bytes, SHA256 `4702c8b5f646711d84a7e8f46e9836bc3e3c80cfbe1078d7f86fb2ad3188b827`. The historical repository copy is a different encode, and the current file exceeds GitHub's file limit.
  - `SUCmztGAqrmYcfei.MP4`, 43,917,375 bytes, SHA256 `6b6400f699e637467d18dfe1912770449c03bcd95295656ce9f4e16c9a475bb3`. No matching repository or Academy-hosted copy was found.
- The seven translation caption checks remain until PR 82 merges.

## Preserved

- Relay heading: English `THE 12 CIVILISATIONAL RELAYS + FRACTAL CONNECTOR`; Chinese `12个文明接力 + 分形连接器`.
- Book cover, Nigel's exact sentences, clocks, clock destinations, history of writing, and Explorer before Student.
- `docs/index.html` and `docs/site.html` stay identical.
- The seven translation files were not edited.
- The unconfirmed six-section fold was not applied.
- Original records were preserved. This note sits beside them.

# Master Plan: Visual reference guide from 25 top Roblox games

## Unverified
| ID | Claim | What would verify it |
|---|---|---|
| U1 | Each of the 25 games has a 2026 gameplay video on YouTube with the HUD visible (no full-screen facecam) | Phase 2-6 search per game; E2/E4 handle misses |
| U2 | Shrunk JPEGs (≤960 px wide, quality 80) average ≤150 KB | Phase 1 runs the tool on the test frame and prints the size |
| U3 | Roblox does not limit or flag the user's account for this browsing | Cannot be verified in advance; E18 stops Roblox access at the first sign |

## Objective
Extend `09-reference-library/` with a visual guide to 25 games from Roblox's "Top Playing Now" chart (27 Dec 2026), across genres: about 150 committed screenshots with captions saying what each shows, why it works, what to borrow and what to avoid, plus a new **sound** area and a cross-game patterns page. An agent building a polished game can then look at real top-game UI, effects and art, and read sourced sound practice. Done when the 25 game pages, the sound area and the patterns page exist, every image link resolves, and `python scripts/check_kb.py` reports 0 problems. Tier M. Effort High.

## References
| ID | Reference | Contributed | Used in |
|---|---|---|---|
| R1 | User seed: Chrome research of successful Roblox art references (effects, sounds, UI) into a repo guide | Scope, Chrome as the tool | Objective, F1-F5 |
| R2 | User mid-run message: "visual references are of utmost importance"; take screenshots | Screenshots are the core output | F1, F2, N1 |
| R3 | `09-reference-library/` (185 entries, storm/driving focused, no sound area, notes-and-links-only rule) | Format, columns, evidence labels, rules to change | Context, F5, F8 |

## Context
- **Library today:** `09-reference-library/README.md:6-9` says 185 entries, notes and links only, nobody played. Areas: `ui` 51, `art` 70, `effects` 64 (README.md:13-17). Evidence is mostly `image` (store gallery) and `page` (python csv count, 2026-12-27). Genres are storm, driving, boat, fishing (index.csv categories).
- **CSV columns** (all three `index.csv`): `id, area, game_or_source, place_id, category, pattern, what_to_borrow, what_to_avoid, evidence, link, checked` (`09-reference-library/README.md:22`).
- **Sound today:** `09-reference-library/effects/feel-and-sound.md` (numbers from Roblox samples) and `03-art-and-ui/audio-and-licensing.md` (soundscape layers, mix targets). No game-by-game sound references.
- **Download tool:** `09-reference-library/art/fetch_references.py:1-14` fetches store images through Roblox APIs into the git-ignored `_cache/` (`_cache/.gitignore:1` ignores `*`).
- **Checker:** pages in `09-reference-library/` are not routed but need "Key takeaways" in the first 12 lines; CSV rows must match the header width; relative links must exist; `_cache` and `master-plans` are skipped (`scripts/check_kb.py:21-26,99-104,146-155`).
- **Rules to follow:** `CONTRIBUTING.md` (cite only opened pages, label evidence, paraphrase, never invent), `CLAUDE.md:19-21` (update folder README and the skill table when adding pages).
- **Terms read 2026-12-27:** Roblox Terms (effective 1 Nov 2026) forbid automated access in connection with AI and harvesting content "for any purpose", covering websites and forums [S1]. YouTube [S2] and Fandom [S3] forbid automated access without permission.
- **Test capture worked:** YouTube gameplay frame saved as PNG via Chrome `zoom` + `save_to_disk` (630×356, 398 KB). DevForum search returned a rate-limit message; thread pages open fine.
- **Chart snapshot (Top Playing Now, US, computer, 27 Dec 2026):** source of the game list below.
- **Conventions:** plain direct English, tables, Key takeaways first, Sources last, dates on anything that ages; commits short and imperative, ending with the Co-Authored-By line; commit to `main` and push after each phase (previous plan's D4).

## Session Skills
Status: undecided. Keep the skills below out of commits until the user decides. They are excluded through `.git/info/exclude`.

| Skill | Path | Use it for |
|---|---|---|
| capture-game-references-chrome | `master-plans/2026-12-27-game-art-reference-guide-skills/capture-game-references-chrome/SKILL.md` | Phases 1-7: charts, YouTube capture, DevForum, terms, checker rules |

- Before each phase, read the skills that fit it by path, unless their text is still in your context. Give subagents the paths.
- When the build proves a line wrong or finds something worth reusing, edit the skill.
- After the last phase, or as soon as the user drops the plan, tell the user in one line what each skill holds and ask whether to keep them in this project, keep them for all projects, or remove them.
- Keep: cut the lines that matter only to this plan, then move each folder into the project's `.claude/skills/` or the user's skills folder. If the name is taken there, rename the folder and its `name` together. Remove: delete only the folders listed here, then their parent folder if it is empty.
- Then replace this section with what was decided.
- No clear answer, or the move is refused: leave the files, keep the status, and name the path.

## Decisions (user, 2026-12-27)
| ID | Decision |
|---|---|
| D1 | Extend `09-reference-library/`; same CSV format and rules, broadened to top games of every genre |
| D2 | "Successful" = high on Roblox's charts, spread across genres |
| D3 | Evidence: store pages, gameplay videos (frames described in words), developer posts and talks |
| D4 | About 25 games; Claude picks them, no approval needed |
| D5 | Claude drives the user's Chrome while the user watches, view only. Told that this is still automated AI access under the terms in [S1]-[S3]; the user accepted the account risk |
| D6 | `fetch_references.py`: keep it, add a clear warning about the Nov 2026 terms |
| D7 | Screenshots are committed to the repo (private), shrunk, with a rights notice |
| D8 | Sound: developer posts, Roblox write-ups and visible cues only; every sound entry says "not heard" |
| D9 | About 6 screenshots per game |

## Games
Chosen from the 27 Dec 2026 chart for genre spread. Slug is the folder and page name.

| # | Game | Slug | Genre | Players on chart |
|---|---|---|---|---|
| 1 | Blox Fruits | blox-fruits | Anime adventure | 722.7K |
| 2 | Murder Mystery 2 | murder-mystery-2 | Social deduction | 563.8K |
| 3 | Brookhaven RP | brookhaven | Roleplay | 441.2K |
| 4 | Adopt Me! | adopt-me | Pets, roleplay | 413.9K |
| 5 | Fisch | fisch | Fishing | 227.4K |
| 6 | Bee Swarm Simulator | bee-swarm-simulator | Simulator | 206.4K |
| 7 | 99 Nights in the Forest | 99-nights-in-the-forest | Survival horror | 194.1K |
| 8 | RIVALS | rivals | Shooter | 185K |
| 9 | Dandy's World | dandys-world | Cartoon horror | 130.3K |
| 10 | Volleyball Legends | volleyball-legends | Sports | 109.8K |
| 11 | The Strongest Battlegrounds | strongest-battlegrounds | Fighting | 107.8K |
| 12 | Steal a Brainrot | steal-a-brainrot | Steal tycoon | 102.5K |
| 13 | Pet Simulator 99 | pet-simulator-99 | Pet simulator | 87K |
| 14 | Forsaken | forsaken | Asymmetric horror | 68.1K |
| 15 | Grow a Garden | grow-a-garden | Farming | 57.8K |
| 16 | Dress To Impress | dress-to-impress | Fashion | 57.7K |
| 17 | Evade | evade | Movement survival | 60.6K |
| 18 | Sol's RNG | sols-rng | RNG collection | 36.1K |
| 19 | Dead Rails | dead-rails | Western survival | 32.8K |
| 20 | BedWars | bedwars | PvP | 30.8K |
| 21 | Creatures of Sonaria | creatures-of-sonaria | Creature survival | 24.1K |
| 22 | Anime Adventures | anime-adventures | Tower defense | 61.5K |
| 23 | Tower Defense Simulator | tower-defense-simulator | Tower defense | 19.7K |
| 24 | Hypershot | hypershot | Arena shooter | 19.4K |
| 25 | Piggy | piggy | Chapter horror | 17.8K |

Substitutes, in order, if one fails (E4): Flee the Facility, Jujutsu Shenanigans, Natural Disaster Survival, Driving Empire, Build a Bakery.

## Requirements
| ID | Requirement | Ref |
|---|---|---|
| F1 | One page per game at `09-reference-library/games/<slug>.md` with: Key takeaways (3-5 lines), Snapshot (genre, chart players and date, store link), Screenshots (5-7), Sound, Sources | R1, R2, D4, D9 |
| F2 | Each screenshot: image link plus a caption giving what it shows, why it works, borrow, avoid, source URL with timestamp (or "store gallery"), video upload date | R2, D3 |
| F3 | Shot list per game, as available: S1 HUD in play, S2 shop/inventory/menu, S3 reward or reveal moment, S4 signature effect, S5 wide world/art-style view, S6 first minute or store gallery image | R1, D9 |
| F4 | `09-reference-library/games/shots.csv`: `file, game, shot, area, source_url, timestamp, video_date, captured, caption` — one row per committed image | R2 |
| F5 | New sound area: `09-reference-library/sound/README.md`, `sound/index.csv` (same columns + `image`), `sound/soundscape-patterns.md` (Key takeaways in the first 12 lines); ≥25 rows, ≥1 per game; evidence `not-heard` plus its source | R1, D8 |
| F6 | ≥75 new rows (about 3 per game) across `ui/`, `art/`, `effects/` `index.csv`, continuing the ID series, evidence `video` or `image`, `image` column pointing at the shot | R3, D1 |
| F7 | `09-reference-library/games/patterns.md` (Key takeaways in the first 12 lines): ≥8 cross-game patterns, each naming ≥3 games with image links | R1 |
| F8 | `09-reference-library/games/shrink_shots.py`: converts a saved PNG to JPEG ≤960 px wide, quality 80 stepping down to 60 until ≤200 KB, optional crop box, writes to `games/img/<slug>/<nn>-<shot>.jpg`, prints size | N1 |
| F9 | `fetch_references.py` docstring and `art/README.md` carry a warning quoting the 1 Nov 2026 terms (≤15 words) and saying running it may breach them | D6 |
| F10 | Docs: `09-reference-library/README.md` (counts, areas table with `games` and `sound`, new evidence labels `video` and `not-heard`, the rights notice replacing "notes and links only"), root `README.md` 09 row, `CONTRIBUTING.md` (image and video evidence rules), `.claude/skills/roblox-kb/SKILL.md` rows for games and sound | R3, CLAUDE.md:19-21 |
| F11 | Rights notice in `09-reference-library/games/README.md`: images belong to their creators, kept for private reference, the repo must stay private, how to remove an image on request | D7 |
| N1 | Images ≤960 px wide, ≤200 KB each, average ≤150 KB, total committed images ≤30 MB | D7 |
| N2 | No readable usernames, chat or faces of other people in committed images: crop them out; captions never name players | Privacy |
| N3 | `python scripts/check_kb.py` → 0 problems; every CSV opens with `csv.DictReader` | CLAUDE.md:21 |
| N4 | Browsing pace: one page load or capture at a time, no scripts fetching Roblox or YouTube, no downloads except Chrome screenshots | D5 |
| N5 | Quotes from any source ≤15 words, at most one per page section; descriptions paraphrased | CONTRIBUTING.md |

## Edge Cases
| ID | Req | Case | Expected behavior | Test |
|---|---|---|---|---|
| E1 | F2, F3 | Pre-roll or mid-roll ad playing | Wait or press Skip; capture only game frames | Each committed image reviewed visually before commit |
| E2 | F3, N2 | Facecam, overlay or chat covers the UI | Pick another timestamp or video; crop chat away | Visual review; `shots.csv` caption notes any crop |
| E3 | F2 | Video shows an old version | Prefer 2026 uploads; caption states the upload date | `video_date` column filled for every video shot |
| E4 | F1 | Game removed, private, or no usable video | Use the next substitute; note it in the games README | README table lists 25 games with pages |
| E5 | F1 | Store page gated (age, login prompt) | Skip the store shot; use a video frame for S6 | Page has ≥5 shots |
| E6 | F5 | DevForum search rate-limited | Find threads with WebSearch, open the thread URL | Sound rows cite thread URLs |
| E7 | N4 | YouTube consent or sign-in prompt | Choose the most private option or close it; never sign in or accept terms | Observed during capture |
| E8 | N2 | Other players' names or chat in a frame | Crop with the F8 crop box; if impossible, don't commit that frame | Visual review of every image |
| E9 | N1 | JPEG still >200 KB at quality 60 | Reduce width to 800, then 640 | F8 prints final size; `du -sh games/img` ≤30 MB |
| E10 | N3 | Commas, quotes, newlines in captions | Write CSVs with Python `csv` | Checker CSV width check |
| E11 | F6 | Game already in the library (Dead Rails, Driving Empire, Natural Disaster Survival) | Link existing row IDs; no duplicate rows for the same pattern | `grep` the id before adding |
| E12 | F5, D8 | Sound described without hearing | Only state what a source or the screen shows; label `not-heard` | Every sound row has `not-heard` and a source |
| E13 | F11 | A creator asks for removal | Delete image, `shots.csv` row and links; commit | Steps written in the rights notice |
| E14 | F11 | Repo made public later | Notice says to remove `games/img/` first | Notice text |
| E15 | N4 | Chrome tool fails 2-3 times or extension disconnects | Stop and ask the user | — |
| E16 | D5 | Any sign of account limits from Roblox (warning, captcha, rate-limit page) | Stop opening roblox.com at once; tell the user; continue with YouTube only if they agree. Never solve a captcha | Observed |
| E17 | F1-F4 | Context compacted mid-build | Resume from `shots.csv` and existing pages: a game with a page and ≥5 rows is done | `shots.csv` row counts per game |
| E18 | F1 | Chart numbers change daily | All numbers are "27 Dec 2026 snapshot" | Snapshot line on each page |
| E19 | F8 | Saved PNG path in a random temp folder | Tool takes the path as an argument; deletes nothing in temp | Run in Phase 1 |

## Tech Stack
| Layer | Choice | Version | Serves |
|---|---|---|---|
| Browsing and capture | Claude in Chrome (`navigate`, `get_page_text`, `find`, `computer` zoom with `save_to_disk`) | current extension | F1-F3, D5 |
| Image shrink | Python 3.12 + Pillow | 13.0.0 (cp312 wheel exists, `pip download`, 2026-12-27) | F8, N1 |
| Data | CSV via Python `csv` | stdlib | F4-F6, N3 |
| Checks | `scripts/check_kb.py` | repo | N3 |
| Search | WebSearch | — | E6, sound sources |

**Stack Verdict**
- **Pillow 13.0.0.** Fit: resize, crop and JPEG quality control in a few lines, for F8/N1/E8/E9. Rivals: Chrome `scale` alone still gives ~400 KB PNGs (measured), failing N1; a canvas-in-browser conversion would run code on third-party pages, against N4; ImageMagick isn't installed and adds a system install. Cost: one `pip install --user` (pandas was installed the same way before); 13.0.0 is a security release with many fixes [S4]. Only `Image.open`, `crop`, `thumbnail`, `save(JPEG)` are used, which are stable APIs.
- **JPEG over WebP.** Close call: WebP is smaller, but JPEG previews everywhere (editors, older viewers) and quality 80 meets N1. Deciding factor: universal preview.
- **Chrome extension.** Required by the user (R1, D5); the only tool that can view YouTube frames.
- `scripts/check_kb.py` (scripts/check_kb.py:1-172) and Python `csv`: kept as is.

## Architecture
```
09-reference-library/
  games/
    README.md          index of 25 games, capture method, rights notice (F11)
    patterns.md        cross-game patterns with image links (F7)
    shots.csv          one row per image (F4)
    shrink_shots.py    PNG -> JPEG tool (F8)
    <slug>.md          25 game pages (F1)
    img/<slug>/<nn>-<shot>.jpg
  sound/
    README.md, index.csv, soundscape-patterns.md   (F5)
  ui|art|effects/index.csv   + new rows, + `image` column (F6)
```
- **Capture flow per game:** store page (snapshot, gallery frame) → YouTube search → pick a 2026 video with clear HUD → open at timestamps → zoom-capture the player region with `save_to_disk` → `python 09-reference-library/games/shrink_shots.py <png> <slug> <nn>-<shot> [--crop x0 y0 x1 y1]` → append `shots.csv` → write the page → add index rows.
- **`image` column:** appended to all four `index.csv` files; old rows empty. Path relative to `09-reference-library/`.
- **Evidence labels added:** `video` (frame from a gameplay video we watched), `not-heard` (sound fact from a source, not listened to).
- **Shot naming:** `<nn>-<shot>` with shot in `hud, menu, reward, effect, world, first-minute, store`.

## Implementation Phases
| # | Phase | Steps | Files | Reqs | Done when |
|---|---|---|---|---|---|
| 1 | Setup | `python -m pip install --user pillow==13.0.0`; write `shrink_shots.py`; run it on the test frame `C:\Users\caden\AppData\Local\Temp\claude-chrome-screenshots-HT6Gt7\screenshot-1798425001745-0.png` into scratch (not committed); append `image` column to the three `index.csv`; create `games/README.md` (rights notice, method, empty table), `games/shots.csv` header, `sound/` skeleton; fetch-tool warning | `games/shrink_shots.py`, `games/README.md`, `games/shots.csv`, `sound/README.md`, `sound/index.csv`, three `index.csv`, `art/fetch_references.py`, `art/README.md` | F8, F9, F11 | Tool prints a JPEG ≤200 KB (U2); checker 0 problems; commit + push |
| 2 | Games 1-5 | Capture per the flow (Architecture); pages from the F1 layout; rows; add each game to the `games/README.md` table | `games/<slug>.md`, `games/img/<slug>/`, `games/shots.csv`, `games/README.md`, three `index.csv`, `sound/index.csv` | F1-F6 | 5 pages, ≥25 images, rows added, checker 0; commit + push |
| 3 | Games 6-10 | Same | same | F1-F6 | as above |
| 4 | Games 11-15 | Same | same | F1-F6 | as above |
| 5 | Games 16-20 | Same | same | F1-F6 | as above |
| 6 | Games 21-25 | Same | same | F1-F6 | 25 pages; ≥125 images; ≥75 new index rows; ≥25 sound rows |
| 7 | Synthesis | `patterns.md` (≥8 patterns); `sound/soundscape-patterns.md` from dev posts and Roblox write-ups, linking `effects/feel-and-sound.md` and `03-art-and-ui/audio-and-licensing.md` instead of repeating them; README counts | `games/patterns.md`, `sound/soundscape-patterns.md`, `games/README.md`, `sound/README.md` | F5, F7 | Each pattern cites ≥3 games with images |
| 8 | Docs and close | F10 updates; final checker; `du -sh games/img`; session-skills question | `09-reference-library/README.md`, `README.md`, `CONTRIBUTING.md`, `.claude/skills/roblox-kb/SKILL.md` | F10, N1, N3 | Verification all pass; push |

## Pitfalls
| Pitfall | Source | Countermeasure |
|---|---|---|
| P1 `get_page_text` on `/charts` finds no text | Capture test 2026-12-27 | Open the "Top Playing Now →" sort |
| P2 Query-string hrefs blocked in `javascript_tool` | Capture test | Read visible text; build URLs from IDs |
| P3 Ads before videos | Capture test | E1 |
| P4 DevForum search rate limit | Capture test | E6 |
| P5 Checker rejects pages without Key takeaways in the first 12 lines | scripts/check_kb.py:99-104 | Template puts it at line 3 |
| P6 Windows console can't print some characters | Earlier runs | `PYTHONIOENCODING=utf-8` |
| P7 Game names with emoji and tags on the chart | Chart text | Use the plain name in pages and CSVs |
| P8 `core.autocrlf=true` | earlier plan | `.gitattributes` already sets LF; binary images are auto-detected |

## Verification
- `PYTHONIOENCODING=utf-8 python scripts/check_kb.py` → `0 problems` (N3, all links and image links resolve).
- `python -c` count script: 25 pages in `games/`, ≥125 rows in `shots.csv`, every `file` exists, every image ≤200 KB, `du -sh 09-reference-library/games/img` ≤30 MB (F1, F4, N1).
- Count new rows per `index.csv` (≥75 total) and `sound/index.csv` (≥25, all `not-heard`) (F5, F6).
- Visual review of every image before its commit for ads, overlays, names and chat (E1, E2, E8, N2).
- `grep -c` quotes longer than 15 words: manual skim of captions (N5).

## Risks
| Risk | Likelihood | Impact | Mitigation |
|---|---|---|---|
| Roblox, YouTube or Fandom act on the terms breach (D5) against the user's account | Unknown | Account limits | Light pace (N4), view only, stop at the first sign (E16) |
| Copyright claim over committed screenshots (D7) | Low while private | Takedown | Rights notice and removal steps (F11, E13); keep repo private |
| Repo made public with images | Low | Wider exposure | Notice E14 |
| Videos misrepresent the current game | Medium | Stale references | Video date per shot (E3) |
| Sound section thin without listening | Medium | Weaker sound guidance | D8 labels; sources from developers |

## Out of Scope
Playing games; recording or storing audio or video; downloading store images with scripts; Fandom wikis (terms, no added value over videos); changing existing storm-specific pages beyond cross-links.

## Assumptions
| Assumption | Default taken |
|---|---|
| Commit and push after each phase | Same as the previous plan's D4 |
| Image format | JPEG quality 80, ≤960 px wide |
| Store page visits | One per game, for the snapshot and a gallery frame |
| Substitute games | List under Games, in order |

## Sources
- [S1] Roblox Terms of Use, effective 1 Nov 2026: https://en.help.roblox.com/hc/en-us/articles/115004647846-Roblox-Terms-of-Use
- [S2] YouTube Terms of Service: https://www.youtube.com/static?template=terms
- [S3] Fandom Terms of Use: https://www.fandom.com/terms-of-use
- [S4] Pillow releases: https://github.com/python-pillow/Pillow/releases
- [S5] Roblox charts, Top Playing Now (viewed 27 Dec 2026): https://www.roblox.com/charts

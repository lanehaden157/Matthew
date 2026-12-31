# Session Index

Read this first. 3 lines max per session.

## 2026-09-07 — kickoff + Phase 1
- Set project direction: static site rebuild of the 28-unit Matthew study;
  wrote CLAUDE.md guide + PLAN.md (9 phases). 8 source artifacts on hand (units 1–8).
- Phase 1 done: pipeline/ extracts source artifacts → units/unit-NN.html
  (script stripped, translit-only, data-root spans, prefixed endnote ids).
- Phase 2 done: index.html + app/main.js router + css/styles.css; all 8 units
  render in-browser, responsive, footnote jump works.
- Phase 3 done: live at https://lanehaden157.github.io/Matthew/
- Phase 4 done: data/threads.json (16 threads), two-tier colour engine
  (threads.js), occurrence pipeline + verify, data-driven legends, retrofit tags
  applied. Verified on live deploy.
- Phase 5 done: root hover tip + click popover (thread trajectory w/ jump
  links). Spotlight split (light * notes vs ✦ rendering boxes). heavens->skies.
- Phase 5 done (cont.): root hover/click popovers.

## 2026-09-07 — Phase 9 (author ergonomics)
- Artifact contract v2: pure `<article>` fragment + `<script id="unit-meta">` JSON
  block, `data-root` only, no `<style>`/colours. Rewrote matthew_study_style_reference.md
  + new instructions.md; threads-digest.md now generated.
- New pipeline: unit_meta.py, port_artifact.py (single-unit port + thread-delta),
  refresh_meta.py, threads_digest.py; folded into build.py.
- Units 1–8 re-normalized = meta block only, zero prose/tag change.
- Unit 9 ported (first v2 artifact) — clean after a porter hue-collision fix.
  Promoted son-of-david / mercy / save / fringe to threads.json. build green.
- Dropped the motif tier entirely (Lane's call) — every tracked item is a plain
  root now. Stripped kind/members from data + fragments + app/threads.js + css +
  style reference; deleted apply_taxonomy.py.
- Then hardened to "one Greek lexical root per colour" retroactively: split
  wise/foolish + build/rock, trimmed wage→misthos & seen→theaomai, dropped
  said/isay/yall/new-old. Fixed titles (son-of-man etc.) kept as the exception.
- Doc reconciliation: deleted old memory.md + old instructions.md (folded live
  bits into instructions.md), rewrote instructions.md as the single chat-side +
  artifact spec, de-Greeked units.json glosses, fixed PLAN/CLAUDE staleness.
  build green, 9 units. Next: Unit 10 (9:35–11:1, Mission discourse).

## 2026-09-08 — Unit 10 ported (Mission discourse)
- `port_artifact.py 10` clean; local hues worthy/receive/harvest/send-out.
- Promoted 4 candidates to threads.json: hand-over (paradidōmi, opens 10:4),
  cross (stauros, 10:38), lose (apollymi, 10:6), fear (phobeō, 10:26). Kept
  `worthy` local. Added unit-10 payoff refs to throw/authority/son-of-man/save/
  wise/nations/follow. build green — 10 units, 374 occurrences, 29 threads.
- main.js hoistStructureBlocks(): all section.block (rings/tables/itineraries)
  now render at the top of every unit, under the legend, before the translation.
- Section headings normalized to <h3 class="pericope"> (Unit 8's form) via
  main.js + fixed at source for units 6/7/10; style ref updated. Units 1-5, 9
  have no dividers — needs authored titles (asked Lane).
- spotlight.js "show all notes" bar now anchors consistently (was above the
  masthead in units 9/10). Asset version 26 → 28.

## 2026-09-09 — Synoptic parallel component
- Designed synoptic-comparison feature: chat-side research produces a markdown
  handoff file, backported into units 1-10, then built-in going forward.
- Wired `.synpar` into spotlight.js/css as a 3rd collapsible kind (crimson
  accent). Style reference + checklist updated. Waiting on handoff file.
- Corrected: reused Lane's already-produced synoptic_parallels_units_01_10.md
  (28 boxes, aside.synoptic + data-anchor format) instead of re-requesting.
  Wrote pipeline/splice_synoptic.py, spliced 27/28 automatically, 1 by hand
  (unit 6 Lord's Prayer poem block). spotlight.js/style-ref updated to match.

## 2026-09-09 (cont.) — book-map centering + cross-unit thread audit
- Fixed contents-map strip: `.book-map`/`.movement-label` had `margin: … 0 …`
  overriding the `.unit-nav > *` centering; → `margin: … auto …`.
- Retro-tagged tracked roots at every morphological occurrence in U1–10
  (35 spans, `retrofit-tags.json`): flagship = `sea` ×4 in U8 storm, missing.
  New policy in threads.json `_note`; audit in pipeline/out/thread-retrofit-audit.md.
- Colour ripple fixed: `release` thread #147a63→#0e6a3f, 8 local hexes nudged.

## 2026-09-10 — desktop width + `sin` thread
- css: `--maxw` 790px → 100% (kill desktop dead space; mobile untouched).
- New tracked thread `sin` (hamartia/hamartanō, #8a4a5a): opens 1:21, payoff
  9:2-6 + 26:28. Tagged 5 occ (U1 v21, U3 v6, U9 v2/5/6) via retrofit-tags.json.
  threads.json + refresh_meta + scan/verify + digest all green.

## 2026-09-10 (cont.) — thread-add tooling
- `audit_thread_coverage.py` + `thread-stems.json`: scans MatthewSBLGNT.txt
  (git-ignored, repo root) for every morphological occ. of a thread's Greek
  root, flags built-unit gaps. Caught 3 missed `sin` (9:10/11/13, ἁμαρτωλός
  "sinner") — now fixed. Seeded stems for 8 threads; 16 still undefined.
- `strip_span` op added to apply_retrofit (`.star` device now encoded).
- Known: `hand-over` has 2 pre-opening gaps (4:12, 5:25) — deferred, needs a
  distinct colour (currently shares #8a3c70 with apo-tote → same-unit collision).
- build.py made safe: dropped extract_units from its STEPS (it's now a
  port_artifact-only library), added the coverage audit as an advisory step.
  Fragments are the source of truth; build.py replays retrofit + regenerates
  data only. Verified idempotent.

## 2026-09-10 (cont. 2) — thread-add tooling phases 1-3 + stems
- Phase 1: `--forms` mode + research-prompts.md (stems prompt). Phase 2: exact
  chapter/verse alignment from the Greek + `--unit`/coverage_for_unit. Phase 3:
  new meta fields (opens/payoffs `note`, candidate `stems`) + richer
  thread-delta report (coverage gaps, stem previews) + `port_artifact --src`.
- All 16 remaining stems folded in (research project). Coverage now 0 gaps
  across 24 threads: tagged throw (pre-opening + unit-07 `do` misfix, recolour),
  torment, hand-over (recolour off shared purple). occurrences 423 -> 437.
- Phase 4 DONE: `threads.retro[]` fix-list for earlier units (dry-checked,
  merged into generated retro-tags.json, applied); porter structure checks
  (pericope headings + ·C:V range, no old heading classes, aside.synoptic
  data-anchor + translit-only). All 5 phases of the thread-add restructure
  complete. Remaining: Phase 5 = update the style reference (repo-root
  matthew_study_style_reference.md) to describe the new meta fields.

## 2026-09-10 (cont. 3) — OT citation pointer standardized
- Unit 3's trailing linked `(Book C:V)` Bible Hub pointer on OT-quoting `p.v`
  verses applied to U1/2/4/7/8/9/10 (10 verses; U2 quote-links unwrapped).
- Sermon antitheses left alone by decision; style reference + checklist updated
  so future artifacts emit the pointer.

## 2026-09-10 (cont. 4) — buried synoptic asides
- 8 synoptic asides (U1/4/5/8/9/10) were spliced inside an unclosed .gloss span
  or .compare box → rendered with a bare `*`/`✦` chip instead of `✧`. Pulled out
  to sibling position, split glosses rejoined. Porter now flags this. build green.

## 2026-09-10 (cont. 5) — Unit 11 ported
- `port_artifact.py 11` clean. Promoted 6 new global threads (skandalon,
  metanoia, generation, come-here, gentle, well-pleased) per the artifact's own
  "Lane's decision this session" retro notes; reopened law-prophets (11:13).
  Fixed 4 same-unit colour collisions the porter's hue-assigner missed. `seize`
  left as a local candidate (Lane to decide on promotion). build green — 11
  units, 464 occurrences, 36 threads. Verified in-browser. Next: Unit 12.

## 2026-09-10 (cont. 6) — Settings tab + 17 new global threads + Lord to Master/Yahweh
- Added a Settings topbar popover (center/left text-align toggle, localStorage). Fixed
  threads.js legend header bug (Unit 9's all-threads-no-local-roots case rendered unlabeled).
- Promoted 17 roots to global threads (raise/peace/good-news/wage/father/righteous/seek/
  spirit/kingdom/evil/gehenna/test/fulfill/worship/call/withdraw/worthy); retro-tagged ~90
  gaps across units 1-11 via thread-stems.json + retrofit-tags.json; build green, 53 threads.
- Reworded ~30 "Lord" occurrences to Master (addressing Jesus/a human master) or Yahweh
  (divine-name/OT-quote sense) across units 1-11, leaving NASB/Rev quotes and the "Lord's
  Prayer" title alone. Next: Unit 12, plus stems for come-here/generation/gentle/metanoia/
  skandalon/well-pleased (currently undefined, audit-flagged advisory only).

## 2026-09-12 — translation-choices.md audit + rulings applied
- Audited the glossary against unit 1–11 verse text; surfaced ~12 drifts as open calls.
- Lane ruled on all 12: reworded units 1-11 (turn/loyal-love/wage/gentle/Father-in-the-skies/
  Immerser/leprous/filled-full/look/amen/pulled-apart-with-care/good-news hyphen/y'all's);
  kept dikaios-family + "stupid" + synagōgē-split as deliberate context-drift.
- New global thread acts-of-power (dynamis); promoted immerse/anxious/clean from local to
  global (each spread to a 2nd unit); fixed 5 tagging bugs (debts/generations/learn/deeds/
  glosses). build.py green — 575 occurrences, 0 collisions, 0 coverage gaps.

## 2026-09-19 — G5 Matthew hygiene (platform review B2/B5/B6/B7/B4 + the unit-11 legend)
- Fixed the live bug first: unit 11 shipped with no colour key. Recoloured 5 threads
  (3 exact hex duplicates + shake/cross at dE00 1.68) and added book-wide palette
  checks — hard fail on a shared hex, advisory report of the closest pairs.
- Corrected unit 2's legend data (name/save/david), the stale status text in CLAUDE.md
  and the style reference, `egerō`→`egeirō`; archived the six Joshua-fork drafts.
- Built `project-side/synced/` + sync scripts so the Claude.ai project pulls the style
  reference, glossary, digest and SBLGNT over its GitHub connector instead of pasting.
- (cont.) Desaturated the five chrome accents so furniture stops competing with
  meaning-bearing colour; 16 roots had been sitting on chrome, 11 exactly.
  Added pipeline/palette.py + assign_color.py and moved colour separation from a
  book-wide rule to a per-unit one — that is what lets the thread count keep growing.
- (cont.) instructions.md and CLAUDE.md's paste block now point the research project
  at project-side/synced/ with how to find files and which copy wins.

## 2026-09-20 — Unit 12 port (Matt 12:1–50)
- Ported unit 12; new threads sign/defame/house/permitted/counsel/rest, judge/fruit/treasure
  promoted from local; earlier occurrences retro-tagged in units 2–11 (0 coverage gaps).
- Lane's rulings: blasphēm- → "defame" everywhere (9:3 changed); epitimaō → "charge sharply" (8:26 changed).

## 2026-09-21 — C1–C9 cross-project decisions (prep for G6)
- Resolved all nine platform-design-review.md C-items (translit form, promotion authority,
  named commentators, note requirement, threads sub-keys, legend text, notes markup, .gloss
  definition, endnote-marker placement). Fixed two real bugs found along the way: note
  dropped on every regen (Joshua's A2, one level up), and 24 endnote markers nested inside
  .gloss spans across 5 units. Also touched Joshua's repo for C7 (one unit's notes markup).
- C3 (forbid named commentators) is forward-only from unit 13 — existing 64 instances across
  units 1-12 (18 in unit 12 alone, 10x the review's estimate) are a tracked backlog, not done.

## 2026-09-22 — Intertext pass adopted from Joshua (forward from unit 13)
- New `pipeline/canon_leads.py` (+ `fetch_corpus.py`, `greek_corpus.py`): MorphGNT SBLGNT
  (NT) + CenterBLC Text-Fabric Rahlfs-1935 LXX, pinned commits, git-ignored under
  pipeline/corpus/. Generates canon-leads/canon-leads-unit-NN.md — rare-word + shared-phrase
  hits vs. the LXX and rest of NT, matched by transliterated lemma. Wired into build.py
  (advisory) and the project-side sync.
- New `echo` field on roots[] (word-level, popover "cf." line) and `aside.echo` (verse-level,
  shares .gloss's `*` toggle — Lane's call, no separate chip). Validated in unit_meta.py /
  port_artifact.py (anchor match, nesting, no data-root inside). CSS: --accent-slate border.
- instructions.md: 3 passes → 4, new pass 3 (intertext ledger) before the HTML artifact.
- Units 1-12 are a tracked backlog (shipped before this pass existed), not retrofitted.

## 2026-09-23 — unit-12 wording pass
- 12:25 made a wilderness; the Adversary (12:26, Mark 1:13); workless word; treat as common.
- Offspring of vipers (echidna = viper, not snake) awaiting Lane's call.

## 2026-09-25 — instruction files trimmed to pointers
- instructions.md and CLAUDE.md made light, pointing to the style ref, README, docstrings and PLAN.
- Stranded rules rehomed first. Fixed apply_text re-inserting the 12:26 gloss on every build.

## 2026-09-26 — Unit 13 ported (Matt 13:1–53)
- `port_artifact.py 13`; fixed palette collisions (4 local recolours, `fish` global recolour).
- Lane's rulings: 14 payoffs applied; 15 roots promoted (harvest, eye, hide, heart, thorn, enemy, joy, understand, gather, snatch, rotten, completion-of-age, weeping-grinding, lawlessness, householder), retro-tagged U2–12; dragnet untagged from `fish`.

## 2026-09-26 — Reference links synced
- Converted Lane's reference-links file to `matthew_reference_links.md`, now mirrored to `project-side/synced/`; pointers updated.

## 2026-09-29 — Pipeline speed
- Cached transliteration, indexed canon_leads, tokenize-once thread audit. Build steps 31s to ~10s, port 8.1s to 1.4s, output identical (uncommitted). See ../session_summary_2026-09-29_performance.md.
- **2026-09-29 (instructions review)**: Lane-approved cleanups from the cross-repo instruction-file review (style reference §4/§7, instructions.md, PLAN.md, CLAUDE.md, project-side README, pipeline docstrings). Uncommitted; instruction field needs a re-paste.
  Flags and decisions: `../instructions_review_2026-09-29.md`.

## 2026-09-30 — Reader features from Joshua/Numbers
- Lane asked for the core shell's settings. Dark mode already existed. Added the "All books" hub link and reading modes (notes / all open / plain) to Matthew's own shell, which stays standalone.
- Interlinear, print, verse jump + resume deferred to PLAN.md "Reader features" (Lane: interlinear its own session). Pushed `38a96eb`. Interlinear session prompt in `docs/interlinear-prompt.md` (pilot for core Greek books).

## 2026-09-30 — Interlinear mode
- Greek word by word under each verse: `build_words.py` + `verify_words.py` → `data/words/`, `data/lemmas.json`; `app/interlinear.js`; search takes `#/search/<query>` and lists every Greek lemma; site-wide MorphGNT credit footer.
- Copied from bible-core and adapted; data is byte-identical to core's. Porting notes in `docs/interlinear-pilot.md`. Lane still to eyeball it in the browser.

## 2026-09-30 — Table overflow at 375px
- Unit 8's thread table pushed the page 4px wide on phones. `main.js` now wraps every `table.exod` in `.table-scroll`; tables get 14px text and tighter cells under 720px (Lane: wrap + tighten).
- Units 1-13 measured at 375px: no page scroll, no table scrolling. Lane OK'd it; merged on top of the interlinear commit, assets v=41.

## 2026-10-01 — Onto bible-core, units 1-13 boxed (pass 1 of 2)
- Matthew now runs core 0.15.1 (`book.json`, vendored `biblecore/`, core's shell, corpus via `biblecore fetch`). Units 1-13 are stamped `contract: legacy`: prose unchanged (visible text identical), tags from the core-era work, two itinerary `</span>` fixes (units 4, 6). New 124-colour well (ΔE 7) and every colour re-assigned. `pipeline/` is in `archive/pipeline/`.
- Next: pass 2 (unit 14 through `port`, chat side rebased on the template). Don't `biblecore sync` before it. Details: `../session_summary_2026-10-01_matthew-box-pass1.md`.

## 2026-10-01 — Unit 14 and the chat side (pass 2 of 2)
- Unit 14 ported through core; seven threads promoted (grieve, waver, compassion, take-heart, bread, wilderness, astonish) and tagged into boxed units 3, 4, 7, 9-12 (tags only). Core 0.15.2 vendored. Chat side on the template: `CHAT_SIDE_INSTRUCTIONS.md` (needs re-paste), `resources.md`, `matthew-literary-unit-map.md`, style reference edited. Details: `../session_summary_2026-10-01_matthew-box-pass2.md`.

## 2026-10-03 — Synoptic panels stuck open
- Cause: the component's `display:block` overrode `hidden`. Fixed in core 0.15.4 (`core.css`), vendored; build and test green. Lane to eyeball the ✧ chips live.

## 2026-10-03 — Constable PDF gone; commentary access rewritten
- `matthew.pdf` removed from the project: `resources.md`/`matthew_reference_links.md` say Constable is web-only. Then the research project's link test folded into `resources.md` "On the web" (direct fetch by pattern; Barclay, Ellicott, Ryle, Edersheim, BibleProject), every URL re-tested here (StudyLight 403s curl from this machine; fine in a browser).

## 2026-10-03 — Constable back in the project; tool rule fixed
- `resources.md`: Constable (2026 ed.) moved to "In the project"; fetch-tool rule rewritten (search first, no pattern-built URLs, no `curl`); BibleHub Ellicott fallback checked; Ryle text-file grep dropped. Edition check on units 1-12 clean. `tools/constable_index.py` written; index waits on Lane's text copy. BibleProject guide link added to the instruction field (needs re-paste).

## 2026-10-03 — Unit 15 ported
- Ported unit 15 (Matt 15). Answers: make common, loaves of bread throughout, little dogs, fitting. Promoted `send-away` (apolyō) book-wide; asynetos added to `understand`; wilderness-provision type-scene kept. Retrofit tags in units 1, 5, 14; build, audit (0 gaps) and test green. Uncommitted.

## 2026-10-07 — Interlinear rework (core 0.16.0)
- Lane picked A+D: tap a verse number to fold its words open/shut; Plain / Notes / Greek pill in the top bar; Greek script above the translit (new `data/script/`, the one native-script exception); tracked English words light up with their column. "Every note open" became a settings switch; settings restyled (switches, segmented appearance). Vendored to all three books; not pushed.

## 2026-10-25 — Earlier-story boxes, passes reordered (core 0.17.0)
- Built `intertext-build-prompt.md`: core's new `aside.story` (◈ chip labelled "Type scene"/"Earlier story", slate-blue `--accent-olive`), story harvest into canon, Greek noun sweep on leads sheets (stoplist), workflow now briefing → research (notes file) → verse-by-verse → artifact; synoptic cap dropped.
- Core 0.17.0 vendored into all three books; Matthew enables `story`; style reference §1a/§3/§4 + ruling, instruction field rewritten. Not pushed; field needs re-paste; unit 15 pilot waits on the chat side.

## 2026-10-25 — Unit 15 rebuild and renderings
- Forced re-port of unit 15; fixed send-away retrofit and the Rahab story ref; pushed.
- Lane approved new renderings (handing-down, defile, speaks ill of, stripped of authority, to no purpose, show devotion to); guide recoloured.

## 2026-10-25 — Unit 14 rebuild
- Forced re-port of unit 14; story box plain, eulogeō ruled, `king` promoted with retrofit in units 1/2/5/10/11.

## 2026-10-28 — Unit 16 ported
- Ported unit 16 (Matt 16:1–20). Rulings: Anointed One, will have been bound/loosed, baskets/hampers, Hades/adulterous kept. Promoted `anointed` and `blessed` book-wide with retrofit adds in units 1, 2, 5, 11, 13; payoffs added to 11 existing threads. LXX checks run. Findings for the chat side in `chat-side-findings-unit-16.md`. Uncommitted.

## 2026-10-28 — Core 0.18.0, two-chat workflow
- Vendored core 0.18.0 (handoff template, `checks[]`, `threads.promote[]`); migrate refreshed unit metas; instruction field, style reference updated. Matthew consistency pass: CHAT_SIDE_INSTRUCTIONS, style reference, project-side/README, CLAUDE.md, resources.md updated for the two-chat flow. Build, test 9 ok.
- **2026-10-28 (core 0.19.0)**: Vendored core 0.19.0 (`lxx` lookup and `checks[]` runner, `audit` ready retrofit `add` JSON, `port --answers`, CRLF note). See session_summary_2026-10-28_core-0.19.0.md.

## 2026-10-29 — Unit 17 forced re-port
- Re-ported unit 17 from the newer source artifact (fixed an Exod par-ref); applied the thread delta (20 payoffs). Build, test 9 ok. Uncommitted. Core fixes noted in `../bible-core/NOTES-from-matthew-unit17.md`.

## 2026-10-30 — Instruction trim
- Trimmed field, style reference (37 → 16 KB, core section numbering), CLAUDE.md, translation-choices (rulings added, history cut), resources (absorbed reference links), unit map. PLAN.md and one-offs archived. Core sources trimmed, uncommitted.
- Needs: commit, core release, sync, field re-paste. See session_summary_2026-10-30_instructions-trim.md.
- Released as core 0.22.0, vendored, pushed and synced in all three books. Only the field re-paste is left.
- Core 0.22.1: warn-only `docs` size budget in `biblecore test`; Matthew's style reference budget set to 18 KB.
- `project-side/sync-state.json` untracked, as in Joshua and Numbers, so a sync no longer dirties the tree.
## 2026-10-30 — Unit 18 port
- Ported unit 18; promoted `debt`, `gain`, `mikros` (retrofit in units 6, 10, 11, 13, 17); applied the 28-entry thread delta. Build, audit (0 gaps), test (10 ok) green.
- Source needed fixes (non-ASCII root `kerdainō`; promote[] vs retro[] ordering). Nothing committed.
## 2026-11-04 — Core 0.25.0 and consistency fixes
- Core 0.23.2 -> 0.25.0 now vendored (precedence ladder, box list, popup-with-no-calls rule, logs check); migrate moved units 14-18 metas.
- Field, style ref, translation-choices, project-side/README aligned with core (precedence, cap wording, script exception). See session_summary_2026-11-04_core-0.25.0.md.

- 2026-10-30: Unit 18 ported (debt, gain, mikros promoted); instruction docs trimmed.
- 2026-11-04: Core 0.25.0 vendored; field, style ref, translation-choices aligned.
- 2026-11-05: Core 0.27.0 vendored (0.26.0 earlier); three-chat loop and template changes taken, base recorded. Packs from unit 19 only; `lxx --checks` covers Greek checks. Units 1-13 still boxed.
- 2026-11-11: Lean instructions (core 0.30.1 vendored): `CLAUDE.md` imports the shared guide, style reference holds only this book's differences, field points each chat at its card; workflow, handoff and ledger templates, `canon-decisions.md` and `project-side/README.md` removed; logs and summaries moved to `history/`. Pushed and synced; field needs a re-paste.
- 2026-11-19: Unit 19 ported; 8 threads promoted (inherit, rich, good, charge-sharply, child, whole, command, life), deuro added to come-here; old local roots command/life/whole renamed order/psyche/holos. Pushed and synced.
- 2026-11-24: v2 setup: repo copied to `Matthew v2`; sources indexed by verse in `sources/sections/` (Constable, France NICNT, D&A vol. 3 by OCR, Chrysostom, Catena, Ellicott, WEB parallels) and read through `tools/kit.py`; chat cards, field and sync removed. Per unit: study session, `fact-checker`, `builder`; instructions terse. Unit 20 pilot next.
- 2026-11-24: Unit 20 ported (v2 pilot); cup, serve, blind promoted and retrofitted (units 3, 8-12, 15, tags only); 14 local roots; test 12 ok. Pushed.
- 2026-12-05: Unit 21 ported; prophet, temple promoted (retrofit units 1-5, 7, 8, 10-16: tags and openers only). 25 older audit gaps (good, command, charge-sharply, child, life, inherit, rich) still open. Pushed.
- 2026-12-05: Closed the 25 older audit gaps (tags only, units 3-18); audit 0 gaps, test 12 ok. Pushed.
- 2026-12-08: Unit 22 ported; love promoted (retrofit units 5, 6, 19: tags and opener only); audit 0 gaps, test 12 ok. Pushed.
- 2026-12-21: Unit 23 ported; blood promoted (retrofit unit 16: one tag and opener); krisis "justice" at 23:23 only; audit 0 gaps, test 12 ok. Pushed.
- 2026-12-23: Unit 24 ported; wander, stay-awake promoted (retrofit units 18, 22: tags and thread rows); parousia "arrival", 24:15 "makes a wilderness"; audit 0 gaps, test 12 ok. Pushed.

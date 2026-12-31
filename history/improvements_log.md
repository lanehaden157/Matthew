# Improvements Log

## 2026-09-07
- Added CLAUDE.md, session_index.md, improvements_log.md.
- Reworked CLAUDE.md into the Matthew Study project guide (static site, /units +
  /data + /app + pipeline, two-tier colour policy).
- Wrote PLAN.md — 9-phase build plan; ideas.md folded into scope.
- Phase 1 complete:
  - pipeline/greek.py — deterministic Greek→Latin transliterator (matches the
    ē/ō/ch/ph/ps/rh scheme already in the artifacts).
  - pipeline/extract_units.py — converts source-artifacts/matthew_NN_translation.html
    → units/unit-NN.html: strips head/style/fonts, removes all Greek+Hebrew script
    (314 synth translits, 4 manual), rewrites root spans to data-root, adds rl for
    unit-local colour spans, prefixes endnote ids u0N-nK, rebuilds .greek-title.
  - source-artifacts/ holds untouched copies of all 8 originals.
  - pipeline/out/units.seed.json — per-unit local palettes + roots (for Phase 4).
  - pipeline/out/extract-report.md — every transliteration decision.
- Known colour gaps for Phase 4: U2 call/king aliases, U3 wild→wilderness,
  U7 needs a fresh palette (its style block was a stale copy).

## 2026-09-07 (cont.) — Phase 2: the shell
- data/units.json — 28-unit manifest (movement, passage, title, built flag) +
  local root→hex palettes for the 8 built units. Includes the Phase-4 colour
  fixes: U2 call/king aliases, U3 wild+wilderness, U7 fresh 9-hue palette.
- css/styles.css — one reconciled stylesheet: app chrome (topbar, collapsible
  28-unit picker, prev/next pager, footnote flash keyframes) + the superset of
  all 8 artifacts' component CSS, with chrome colours moved to stable --accent-*
  tokens (no longer borrowing a unit's root palette). Responsive ≤720px.
- index.html — shell: sticky topbar, collapsible Contents nav, #content pane.
- app/main.js — ES-module router: hash routes (#/unit-03, #/unit-03/u03-n5),
  loads fragment, injects per-unit [data-root] colour rules from units.json,
  builds nav + pager, footnote jump-with-flash and click-again-to-return.
- .claude/launch.json (python http.server :4180), .gitignore.
- Verified in-browser: all 8 units render, palettes inject (U7 included — 0
  uncoloured roots anywhere), footnote jump/flash/back-link works, no horizontal
  overflow at 375px.
- extract_units.py fixes found via browser QA: preserve trailing text when
  unwrapping Latin-in-gk spans; keep the closing paren on `(<gk>G</gk>, translit)`.

## 2026-09-07 (cont.) — Phase 3: git + GitHub Pages
- git init -b main; .gitattributes (eol=lf); .gitignore excludes root
  matthew_0*_translation.html dupes (canonical in source-artifacts/).
- First commit ff46900 (36 files), pushed to github.com/lanehaden157/Matthew (public).
- Pages enabled: source main / root. Live at https://lanehaden157.github.io/Matthew/
- Verified live on the /Matthew/ subpath: units load, palettes inject, footnote
  jump works, data/units.json fetches, zero console errors — relative paths hold.

## 2026-09-07 (cont.) — Phase 4: colour engine + threads
- data/threads.json — 16 tracked cross-unit threads (13 from memory + torment /
  urge / sea). id, colour, translit, gloss, opens, payoffs, status. Global tier:
  a root here is that colour in every unit; recolour = one hex edit.
- data/units.json roots → {color, translit, gloss} per root (was hex). Backfilled
  from the fragments' hand legends by extract_legends.py (+ legend-overrides.json).
- pipeline: scan_occurrences.py → data/occurrences.json; verify_occurrences.py
  (independent re-count + colour-resolution + perceptual-collision check);
  apply_retrofit.py (retrofit-tags.json); build.py runs the whole chain.
- Retrofit applied to fragments: nations 4:15, apo-tote 4:17, law-prophets
  5:17 & 7:12, little-faith 6:30, light 5:14 & 6:23, wise-foolish 7:24/26;
  retag 8:26 faith→little-faith; unwrapped a mis-tagged "deportation" (U1).
- app/threads.js — colour resolution + data-driven legend rebuild (thread pills,
  occurrence counts). main.js fetches are cache-busted (?v=ts); index.html
  script/css tagged ?v=4.
- Colour collisions fixed: U6 seen→#1596b8, little-faith global→#8f6f9a.
- Verified on the live Pages deploy (fresh origin): all retrofit tags render,
  global thread colours consistent across units, zero console errors.
- Note: local python http.server + the in-app browser cache fragments very
  stickily; trust verify_occurrences.py + a fresh-origin check, not ctrl+shift+r.

## 2026-09-07 (cont.) — Spotlight + footnote polish
- app/spotlight.js — per-verse .gloss / .compare asides gathered into one
  collapsible <aside class="spotlight"> (quiet ✦ toggle on the verse, unit-level
  show-all/hide-all, collapsed by default, auto-expands for print). Runs on each
  loaded unit; fragments untouched.
- styles.css — unified spotlight panel (soft tint, gold left-accent, one style
  for gloss + compare, dashed compare border dropped); .spot-toggle / .spot-all;
  print block hides toggles + topbar.
- Footnote "↩ back" link now removes itself after one use (was lingering dead).
- Verified on live deploy: 23 panels in U7, 0 loose asides, collapse/expand +
  show-all all work.

## 2026-09-07 (cont.) — wording: heavens -> skies
- pipeline/wording_skies.py — one-shot revision of source-artifacts: the study's
  own 'heaven(s)' -> 'sky/skies' (units 1-5 had old wording; 6-8 already matched).
  Verbatim NASB/Hart rows in compare boxes protected (still "kingdom of heaven").
  31 substitutions. Re-ran build.py. Style reference §4 updated for units 9-28.

## 2026-09-07 (cont.) — Phase 5: root interactions
- threads.js wireRoots() — hover any coloured root (desktop) -> tip with
  translit + gloss; click any root -> popover: swatch, translit, gloss,
  "N× in this unit · vv…", and for tracked threads the trajectory
  (opens … → payoff Unit N links, built = live / unbuilt = greyed),
  "also in Unit X", and the thread note. Dismiss on outside-click/Esc/scroll.
- CSS: .root-tip, .root-pop, [data-root] hover underline + .root-active.
- Skipped the "threads active here" footer (redundant with the legend).

## 2026-09-07 (cont.) — thread polish
- scan_occurrences: `count` is now verse-text only (was counting legend/gloss
  too); `total` kept for verify's token cross-check. Popover + legend N× fixed.
- threads.js injectPalette: tracked-thread roots get a dotted underline in
  their own colour ("thread" under the word) + colour glow on hover/active.
- rebuildLegend: split into two groups — "✦ Cross-unit threads" / "In this unit".
- Confirmed: occurrences.json regenerates every build.py; threads.json
  trajectory is hand-maintained per unit as loops close.

## 2026-09-07 (cont.) — Phase 6a: concordance search
- scan_occurrences: each root now carries `hits: [{v, pre, hit, post}]` context
  snippets (verse text only, sup/verse-number stripped). VBLOCK tightened to the
  verse element itself (was over-capturing trailing glosses).
- app/search.js — #/search route: type a translit root (diacritic-folded, so
  "aphiemi" finds "aphiēmi") or English gloss -> results grouped by root then
  unit, each hit a snippet linking to #/unit-NN/vNN (jumps + flashes the verse).
- topbar "Search" link; main.js verse-anchor (#/unit-06/v14) support.
- Note: U6 v14 tags "false steps" (paraptoma, the object) as data-root=release —
  author's choice; shows up bolded in search. Left as-is.

## 2026-09-07 (cont.) — discourse structure surfaced
- units.json: added `discourses` (Sermon 5-7, Mission 10, Parables 13,
  Community 18, Woes+Olivet 23-25).
- Contents nav: discourse units wrapped in a gold left-bar sub-block with a
  "◆ Discourse N · Label" heading, nested inside their movement.
- Each unit page: a placement line under the masthead —
  "Movement II · … — ◆ Discourse I: Sermon on the Mount (2 of 3)".

## 2026-09-07 (cont.) — book structure map (replaces nested discourse blocks)
- Contents panel now opens with a map of the whole book: 28 unit ticks in three
  movement groups (roman-numeral hairline headers), the 5 discourses drawn as
  gold brackets spanning the units they cover, and a two-row key naming the
  movements and discourses. Ticks: built = solid + clickable, unbuilt = dashed
  and faded, in-discourse = gold-tinted, current = gold fill.
- The unit grid below is left uninterrupted (no more brackets over a wrapping
  grid, which was the confusing part).
- Names live only in the key, so nothing in the map can truncate.
- Mobile: the strip scrolls inside its own container with a soft right edge; the
  page itself never scrolls sideways.

## 2026-09-07 (cont.) — contents map: centered + discourse highlight
- book-map strip, movement labels, and the movements/discourses key all centered.
- discourse units now clearly marked in BOTH places: map ticks get a gold tint +
  gold-ish border; picker chips get a gold left-bar, warm tint, and a "◆ N" mark.

## 2026-09-07 (cont.) — U1 structure normalized + book-map sizing
- extract_units.normalize_verses(): Unit 1 (built pre-conventions) had
  <div class="v"> with .gloss/.compare nested INSIDE and compare using
  div.row/.lab. Now reshaped to <p class="v">…</p> + sibling blocks with
  span.row/.src, matching units 2-8 — so spotlight collapse + occurrence
  scan work on it. 20 verses normalized, 3 compare boxes.
- book-map: .bm-row fills 100% width on desktop (movements flex by unit
  count) so it's genuinely centred/full; scrolls sideways only below tablet.

## 2026-09-07 (cont.) — legend box consistency
- extract_units.normalize_blocks(): Unit 1's colour-key was <section class="legend">
  (no panel box) while every other unit is "block legend". Normalized.
- rebuildLegend: the "In this unit" / "✦ Cross-unit threads" sub-headings now
  only appear when BOTH groups are present; a unit with no tracked threads
  (U1, U2) just lists its roots under the h2, no orphan sub-header.

## 2026-09-07 (cont.) — two formatting bugs
- extract_units: bare Greek in a tag (Logeion href, title=...) was being wrapped
  in <span class="translit">, which broke the <a> markup — U1/2/3/4/6/8 endnote
  links. strip_leftover_script now splits on tags and only transliterates
  visible text; script inside a tag is left as-is (Greek URLs resolve fine).
- ring-diagram labels longer than 2 chars (e.g. "HINGE" in U4) overflowed the
  narrow label column. normalize_blocks marks them .lab-word; CSS renders those
  small-caps at 11px so they fit.

## 2026-09-07 (cont.) — Unit 1 verse normalization rewritten
- normalize_verses was a flat regex that couldn't handle U1's 2-level div
  nesting (verse > compare > row). It truncated verse 23's compare box,
  leaving an unclosed <span>/<div> that swallowed everything after it —
  raw markup showing in the verses, endnotes trapped in a white box.
- Rewrote with a depth-counting div matcher (_match_close). All 8 units now
  tag-balanced; U1 verses + compare boxes well-formed; endnotes a clean
  top-ruled section like every other unit.

## 2026-09-07 (cont.) — root/motif taxonomy
- Every tracked item is now kind:"root" (one Greek lexeme/family/phrase — colour
  = the same word recurs) or kind:"motif" (kindred but distinct words — colour =
  thematic grouping, called out).
- threads.json: +emmanuel (meta/Emmanouēl, 1:23<->28:20), +son-of-man (opens
  8:20); build-rock & wise-foolish -> motif; fish label -> halieus.
- units.json relabelled to single lexemes; SPLIT name->call+name,
  david(+king via U2), test->test+slanderer, dark->dark+shadow,
  way->way+gate; UNTAGGED strays (Jesus off save, angel off dream, Anointed
  off david, 'false steps' off release, blepō off eye); wage/seen/said -> motif.
- fragment retags via retrofit-tags.json (new ops: retag_word, untag_word, text).
- 'demonized' -> 'demon-possessed'; 8:10 pistis -> 'trust'.
- legend: three sections (✦ threads / ◈ motifs / roots). In text: threads get a
  dotted underline, motifs a dashed one, plain roots colour only. Popover says
  "root — the same word, recurring" vs "motif — kindred words: …".
- extract_legends.py retired from build.py (units.json is hand-maintained now).
- Unit 1 pre-conventions structure fully normalized (verses, compare boxes,
  legend box, endnotes).

## 2026-09-07 — Phase 9: author ergonomics / drop-in artifact contract
- Artifact contract v2. The Claude.ai project now emits a pure site fragment:
  one `<article class="unit" data-unit="N">`, no `<head>`/`<style>`/fonts/`--c-*`,
  opened by `<script type="application/json" id="unit-meta">` (unit, passage,
  title, roots [translit+gloss, NO colour], threads {opens,payoffs,candidates}).
- pipeline/unit_meta.py — single shared definition of the meta block: parse(),
  strip(), inject(), validate(meta, threads_json), generate(n) from the data files.
- pipeline/port_artifact.py — `NN` ports one artifact: standalone→fragment if
  needed (reuses extract_units cleaners), validates meta vs threads.json, merges
  the unit into units.json (assigns a local hue per non-thread root, dE≥12
  collision check against the §1 well), writes pipeline/out/thread-delta-NN.md
  for Lane, runs retrofit+scan+verify. Never writes threads.json. `--dry` +
  `--backfill` modes.
- pipeline/refresh_meta.py — regenerate built fragments' meta blocks from the data
  (idempotent). pipeline/threads_digest.py — threads.json → threads-digest.md.
  Both added to build.py (order: extract → retrofit → refresh_meta → scan →
  verify → digest).
- Units 1–8 backfilled: meta block prepended, **zero** change to prose/tags/ids
  (git diff = pure insertions; pipeline/out/renormalize-report.md). build.py
  re-run green: 332 occurrences, all roots resolve, no collisions.
- Docs: matthew_study_style_reference.md rewritten to v2 (§1–4, §6a point at
  threads-digest.md); new instructions.md (v2 research-project instructions,
  `old instructions.md` kept); PLAN.md Phase 9 marked done; CLAUDE.md status +
  layout updated.
- Known carry-over (not touched): units.json glosses use `(γεν-)` morphology
  shorthand with Greek chars — pre-existing taxonomy choice, already renders in
  the site legend; revisit if strict translit-only matters there.
- extract_units.py now skips any source-artifact already in v2 fragment shape
  (`<article class="unit">`) — those go through port_artifact.py only.

## 2026-09-07 — Unit 9 ported (first v2 artifact)
- `matthew_09_translation.html` arrived already in v2 shape; `port_artifact.py 9`
  ran clean after a porter fix (local-hue assignment now also clears the global
  colours of threads the unit uses — first run collided release/mercy,
  son-of-man/save).
- Promoted all 4 candidates to `data/threads.json`: **son-of-david** (#8a3c70,
  opens 9:27), **mercy** (#2f6db3, opens 9:13, Hosea 6:6), **save** (#c0641a =
  its old local hue, opens 1:21 — now global across units 1/3/9), **fringe**
  (#455a6b, opens 9:20). Added unit-9 payoff refs to authority / son-of-man /
  follow / throw.
- build.py green: 9 units, 362 in-verse occurrences, every root resolves, no
  collisions. Unit 1 meta block gained the `save` open. Units 2–8 unchanged.

## 2026-09-07 — drop the motif tier (everything is a root)
- Reverses the root/motif taxonomy (8d096c9). A bundled word-family
  (`wage` = misthos/apechō/apodidōmi, `seen`, `emmanuel`, `build-rock`,
  `wise-foolish`, `new-old`) is now just a plain root — one slug, one colour,
  the family listed in its `translit` string. No re-tagging, no colour changes.
- `kind` + `members` stripped from data/threads.json, data/units.json, the
  fragments' meta blocks, and source-artifacts/matthew_09.
- app/threads.js: no more dashed-underline motif rendering or "◈ Grouped motifs"
  legend section or "kindred words" popover copy — two tiers again (thread /
  root). css: dropped `.legend-members`, `.lg-motif`, `.rp-members`, `.rp-k`.
- pipeline/unit_meta.py now *rejects* `kind`/`members` in a meta block;
  port_artifact.py + threads_digest.py drop them. pipeline/apply_taxonomy.py
  deleted (one-shot, baked into units.json, referenced the removed taxonomy).
- matthew_study_style_reference.md §1/§2/§3 updated: "Word-families" replaces
  "Motifs". build.py green.

## 2026-09-07 — one lexical root per colour (retroactive)
- Rule (style ref §1): a tracked root = one Greek stem + its same-stem forms
  (`baptizō · baptisma`), never a theme/formula/bundle of distinct words. The
  one exception: fixed titles/markers Matthew repeats verbatim (son-of-man,
  son-of-david, law-prophets, apo-tote) — kept as threads.
- Split: `wise-foolish` thread → `wise` (phronimos) + `foolish` (mōros);
  `build-rock` → `build` (oikodomeō) + `rock` (petra). New hues foolish #5e1822,
  rock #6b7280.
- Trimmed to the head word: `wage` → misthos only (untag apechō "in full",
  apodidōmi "pay back"); `seen` → theaomai only (untag phainō/aphanizō/blepō).
- Dropped: `said` / `isay` / `yall` (U5 — rhetorical formulae, not roots),
  `new-old` (U9 — one-passage wordplay; endnote already carries neos vs kainos).
- Normalized `/` → `·` on same-stem translits (faith, mercy); `emmanuel`
  translit → `meta`; `kingdom` → `basileia`.
- Fragment edits via retrofit-tags.json (untag_word/retag_word/add) so they
  survive re-ports; U9 edits in its source artifact. build.py green — 9 units,
  every root resolves, no collisions. Threads: 22 → 24.

## 2026-09-08 — one section-heading form + consistent "show all notes"
- Section titles: `<h3 class="pericope">Title <span>· C:V–V</span></h3>` (Unit 8's
  form) is now the only section-divider markup.
  - `app/main.js` `normalizeSectionHeadings()` rewrites legacy `h2.secthead` /
    `h3.panel` / `h3.movement` / `.sectionhead` to `h3.pericope` on load and
    wraps a trailing ` · range` in a `<span>` — covers past fragments and any
    future drift.
  - Also fixed at source: `source-artifacts/matthew_06/07/10_translation.html`
    and the regenerated `units/unit-06/07/10.html` (Unit 10 was `h2.secthead`
    with *no* matching CSS — rendered unstyled). Unit 6's two "Movement N · …"
    headers became pericopes keyed on their descriptive subtitle.
  - `matthew_study_style_reference.md` §3 + §4: `h3.pericope` spec + checklist.
  - Units 1 (`div.sectionhead` ×2) and 3 (`div.panelhead` ×2) already had
    dividers in other markup — converted at source + rebuilt.
  - Units 2, 4, 5, 9 had none — **23 pericope headings authored** (Lane approved
    the proposal, only edit: Unit 4 "Isaiah's light"). Inserted into the source
    artifacts (2/4/5) + `units/unit-09.html` (v2, not regenerated) + unit-09
    source. build.py green — every unit now carries `h3.pericope` dividers.
- "Show all notes" control (`app/spotlight.js` `addAllControl`): anchor was
  `.verses || firstVerse.parentElement`; in the v2 fragments (9, 10) there is no
  `.verses` wrapper so it fell to `article.before(bar)` — the bar rendered above
  the masthead. Now: find the article-level node containing the first verse, and
  if a section heading sits just above it, place the bar above that — so it
  always lands just under the structural blocks, as in Unit 6.
- Asset version 27 → 28.

## 2026-09-08 — structural blocks always render first
- `app/main.js` `hoistStructureBlocks()` — on unit load, every
  `section.block` (except the colour key) is moved to the top of the article,
  just under the legend, in authored order. Rings/chiasms, comparison tables
  (`table.exod`), and itineraries (`.itin`) now come before the translation in
  every unit; the research fragments can keep dropping them wherever they fall
  in the prose. Runs right after `renderPlacement`, before palette/legend/
  spotlight wiring. Fragments untouched — pure app-side transform, like
  spotlight.js. Visible change in units 4, 6, 10 (had blocks mid/after verses).
- Asset version bumped 26 → 27 (index.html, main.js, search.js imports).

## 2026-09-08 — Unit 10 ported (Matt 9:35–11:1, Mission discourse)
- `port_artifact.py 10` on `source-artifacts/matthew_10_translation.html` (v2
  fragment shape). Validated clean; merged into units.json (built:true), local
  hues: worthy #a8324a, receive #2f6db3, harvest #9c2f8f, send-out #1f8f5f.
- threads.json (Lane's call from the thread delta):
  - Promoted 4 candidates — **hand-over** (paradidōmi, #8a3c70, opens 10:4 →
    10:17/19/21, 17:22, 20:18-19, 26, 27), **cross** (stauros, #455a6b, opens
    10:38 → 16:24, 27:32-42), **lose** (apollymi, #8a6a2a, opens 10:6 → 10:28/39/
    42, 15:24, 18:11-14), **fear** (phobeō, #1c7d70, opens 10:26 → 14:26-27,
    17:6-7, 25:25, 27:54, 28:4-10). Each kept its porter-assigned unit-10 local
    hue as its thread colour. No retag needed — spans already in the fragment.
  - Kept `worthy` (axios) local — dense in U10 but only 22:8 later.
  - Added unit-10 payoff refs to throw / authority / son-of-man / save / wise /
    nations / follow (status unchanged — none close at U10).
- Re-ran port + build.py: green. 10 units, 374 in-verse occurrences, every root
  resolves, no perceptual collisions. threads-digest.md → 29 threads. Units 1-8
  fragments untouched (refresh_meta produced identical output).

## 2026-09-07 — doc reconciliation (no contradictions)
- Deleted `old memory.md` + `old instructions.md` — fully superseded. Their live
  content (Greek-handling rules, research bash patterns, Constable-dialogue
  principle, "y'all only for genuine plural", surgical-edit preference) folded
  into `instructions.md`.
- `instructions.md` rewritten as the single current chat-side + artifact spec:
  translit-only + gloss-always + never-assume-known + explain-grammar-plainly;
  three-pass per-unit workflow; one-lexical-root colour rule; threads-digest.md
  is the thread source of truth (not memory).
- `matthew_study_style_reference.md`: dropped the v1/v2 changelog framing (units
  1–8 already conform), fixed "colours decided fresh per unit" → site's job,
  marked Unit 9 built.
- Stripped Greek-script morphology from units.json glosses (`(γεν-)` → `(gen-)`
  etc.) — was rendering in the site legend against the translit-only rule. Zero
  Greek/Hebrew chars now in data, fragments, or digest.
- PLAN.md "What exists today" retitled as a non-maintained kickoff snapshot;
  softened the stale "~16 threads" mention. CLAUDE.md status → units 1–9 built,
  next Unit 10; added the one-root colour policy line.
- Synoptic-parallel component added: `.synpar` div (sibling after `<p class="v">`,
  same rule as `.gloss`/`.compare`) auto-wraps via spotlight.js into a collapsible
  ✦-chip aside — third kind alongside note/spotlight, crimson accent to
  distinguish from the gold "Rendering" boxes. CSS + spotlight.js updated;
  matthew_study_style_reference.md documents the markup + checklist rule
  (translit only, no data-root inside it — corrupts occurrence counts). Asset
  version 29 → 30. Not yet applied to units 1–10 — pending the Claude.ai
  research project's synoptic-parallels.md handoff file.
- Correction to the above: Lane had already produced `synoptic_parallels_units_01_10.md`
  (28 boxes) using self-contained `<aside class="synoptic" data-anchor="C:V">` blocks with
  their own `<h4>` header — not the `.synpar` div format first sketched. Reworked
  spotlight.js to match: it now hides pre-authored `aside.synoptic` siblings in place and
  adds a toggle chip per box, rather than wrapping a bare div. matthew_study_style_reference.md
  updated to document the real shape. New `pipeline/splice_synoptic.py` spliced 27/28 boxes
  automatically (anchor -> chapter:verse resolved via running pericope-heading state); the
  28th (unit 6, 6:13 — the Lord's Prayer poem block has no numbered `<p class="v">`) inserted
  by hand after the block's trailing `.compare` siblings. Verified: 0 `data-root`/`.r`/`.rl`
  inside any spliced box. Asset version 30 -> 31.
- Toggle-chip styling: spot-toggle (gold, ✦) and syn-toggle (crimson, ✧) now
  keep their outline colour at rest, not just on hover — outline stays visible
  always, fills solid on open/click. Synoptic symbol changed from ✦ to ✧ (open
  star) so it reads as a variant of the rendering-box chip, not identical to
  it. Asset version 31 -> 32.
- Cut 8 over-reaching structural diagrams per Lane's call — they didn't hold up:
  Unit 2 Magi ring + Exile/Return triptych, Unit 3 "Mackie's symmetry" 3-panel
  frame, Unit 5 Beatitudes chiasm, Unit 6 devotion-panel ring, Unit 8's own-shape
  ring, Unit 9 paralytic ring-inside-ring, Unit 10 discourse-shape ring + ladder-
  of-receiving ring. Left the comparison tables (Inverted Exodus, Ezekiel 34,
  Israel/Adam/Jesus) and the smaller triads/itineraries in place — only cut
  where Lane named it. scan_occurrences + verify_occurrences green after
  (374 occurrences, every root still resolves elsewhere in its unit).
- Persistent prev/next unit buttons: small subtle circular fabs fixed to the
  bottom corners of the viewport (`.unit-fab`), always reachable regardless of
  scroll position — not just the pager at the bottom of a long unit. Low
  opacity at rest, full on hover/focus; hidden while the contents overlay is
  open; excluded from print. Wired into buildPager() alongside the existing
  bottom pager. Asset version 32 -> 33.

## 2026-09-09 — book-map centering fix
- `.book-map` and `.unit-nav .movement-label` each carried `margin: … 0 …`,
  which (equal specificity, later in the source) overrode the
  `.unit-nav > * { margin-inline: auto }` centering rule — so the contents-map
  strip sat flush-left instead of centred on the 790px column. Changed both to
  `margin: … auto …`.

## 2026-09-09 (cont.) — cross-unit thread retroactive coverage
- New policy: a tracked root is coloured at EVERY morphological occurrence in
  U1–10 — `.r` from its opening unit on, `.rl` before. `opens` stays the
  editorial trajectory anchor, not the first sighting. threads.json `_note`
  updated; full audit at pipeline/out/thread-retrofit-audit.md.
- Scanned SBLGNT (new file `Matthew greek text.txt`) lemma-by-lemma vs the
  fragments. 35 spans added via retrofit-tags.json `add`:
  light 5:16/6:22/10:27 · nations 5:47/6:7/6:32 · SEA 8:24/26/27/32 (flagship
  miss — storm narrative was untagged) · release 3:15/4:20/4:22/5:24/5:40/7:4 ·
  faith 9:22/28/29 · fear 1:20/2:22/9:8 · lose 2:13/5:29/5:30/7:13/8:25/9:17 ·
  save 8:25 · mercy 5:7×2/6:2/6:3/6:4 · foolish 5:13/5:22 · urge 2:18/5:4.
- apply_retrofit.py `add` now takes optional "cls":"rl"; skips inline "_c" notes.
- Colour collisions from the new co-occurrences (12) fixed:
  release thread #147a63 → #0e6a3f (was dE 6.6 from fear teal, now co-occur U9);
  8 local hexes in units.json nudged (u1 name, u2 call/king, u5
  evil/gehenna/kingdom, u6 father, u8 raise). verify_occurrences green.
- On review: authority 7:29 tagged by nesting data-root around the .star span
  (keeps gold-italic + adds thread underline); release 4:11 tagged via `text`
  op ('leaves', no .n marker). throw pre-opening left untagged (Lane); nations
  ethnikos rl kept (Lane). New collision fixed: u7 `way` #6b2fb3 → #6a4a3a
  (vs authority thread purple). Total 37 spans, 9 local hexes, verify green.

## 2026-09-09 (cont.) — remove .star "motif" gold-italic device
- Lane: never sanctioned it. Stripped all `<span class="star">` wrappers from
  units 2 (star/rising wordplay), 3 (stones/fire/fruit/way/wrath — 14 of them),
  7 (anomia/exousia cap). Dropped `.unit .star` from css/styles.css. Trimmed the
  explanatory sentences (u3 legend cap, u3 n3 hodos note, u7 cap reworded — and
  exousia is now a tracked thread anyway).
- authority 7:29 is now a plain thread span (no nested .star).
- Still present in source-artifacts/ — noted in retrofit-tags.json _note.

## 2026-09-09 (cont.) — rl -> r on the retro-tags
- Lane's call: the 27 pre-opening/incidental thread spans added above used
  class="rl" for the "not counted" property, but scan_occurrences counts any
  data-root inside a <p class="v"> regardless of class — so `.rl` there was a
  misleading label. Downgraded all 27 to class="r". No doc changes needed:
  the `.rl` "not counted" wording in CLAUDE.md / style-ref stays correct for
  its actual use (legend rows, diagram labels, glosses — all outside verse
  blocks). threads.json _note + retrofit _c + audit report reworded to drop
  the .r/.rl split; policy is now simply "tag every occurrence as .r, even
  before the thread's opens".

## 2026-09-09
- css/styles.css: --maxw 790px -> 900px. Reduces desktop side margins;
  no effect on mobile (breakpoint 720px, narrower viewports already fill the
  column; 26px page padding unchanged).
- css/styles.css: --maxw 900px -> 1150px (further cut of desktop dead space).
- css/styles.css: --maxw -> 100% (full-monitor width; margins now just the
  26px side padding on .wrap/.topbar/.unit-pager). Mobile unchanged.
- data/threads.json: added `sin` thread (hamartia/hamartano, #8a4a5a, opens
  1:21, payoffs 9:2-6 and 26:28). pipeline/retrofit-tags.json: +5 add entries
  tagging sins at U1 v21, U3 v6, U9 v2/5/6. Regenerated occurrences.json,
  threads-digest.md; refresh_meta updated U1/U9 meta blocks. verify green.

## 2026-09-10 (cont.) — thread-add tooling
- pipeline/audit_thread_coverage.py (new): Greek-vs-fragment thread coverage
  audit. Reads MatthewSBLGNT.txt (repo root, git-ignored). `--stub <id>` emits
  retrofit-tags.json lines for the gaps. Accent-insensitive substring match.
- pipeline/thread-stems.json (new): Greek stems + exclude lists per thread.
  Seeded: sin, fear, sea, follow, fish, authority, hand-over, cross. 16 undefined.
- data/threads.json + retrofit-tags.json: sin thread extended to ἁμαρτωλός
  "sinner" — tagged U9 9:10, 9:11, 9:13 (the audit found these; 9:13 is the
  Hosea 6:6 verse). sin payoff ref 9:2-6 -> 9:2-6, 10-13.
- pipeline/apply_retrofit.py: new `strip_span` op (whole-unit span unwrap).
  retrofit-tags.json: 3 strip_span entries for the cut `.star` device (U2/3/7).
- .gitignore: /MatthewSBLGNT.txt (source text, outside-repo by policy).
- CLAUDE.md: documented the add-a-thread workflow + build.py danger.
- pipeline/build.py: dropped extract_units.py from STEPS. It was the Phase-1
  batch normalizer (source-artifacts -> units/); re-running it as a build step
  wiped post-extract direct edits (pericope headings, synoptic boxes, chiasm
  cuts — 8 units diverged in a test). extract_units stays as a library
  (port_artifact.py imports its cleaners). build.py is now
  apply_retrofit -> refresh_meta -> scan -> verify -> digest -> audit(advisory);
  fragments are the source of truth. Verified idempotent.

## 2026-09-10 (cont.) — 16 stems folded + pre-opening coverage pass
- pipeline/thread-stems.json: all 16 remaining threads defined (from research
  project). release retidied to ^αφι/^αφε/^αφη + 2 excludes; faith excludes
  ολιγοπιστ- (little-faith is its own phrase thread).
- audit_thread_coverage.py: final-sigma folding (ς->σ); "^" word-start stems;
  hole-filled verses exempt from over-tag check; --stub emits "nth" for
  cross-chapter verse-number collisions.
- apply_retrofit.py: add/retag take optional "nth" (Nth .v block with a number).
- Coverage brought to 0 gaps across all 24 audited threads:
  - throw (ballō): +11 tags units 3-6 (broad range — throw/cast/put/clothe,
    tag follows the Greek stem); unit-07 5 verses (6 spans) retagged from the
    local `do` root (poieō was wrongly on ekballō). Recoloured #a85520 ->
    #c2410c (old was colliding-adjacent to nations/save anyway).
  - torment (basanizō): +1 (4:24, pre-opening).
  - hand-over (paradidōmi): +2 (4:12, 5:25); recoloured #8a3c70 -> #0e8aa0
    off the shared purple so it can coexist with apo-tote in unit-04.
- occurrences 423 -> 437.

## 2026-09-10 (cont.) — Phase 4: retro fix-list + porter structure checks
- unit_meta.py: threads.retro[] (fix-list for EARLIER units, retrofit-tags shape)
  + note/stems already added in Phase 3. validate() checks each retro entry:
  real slug, not this unit, valid op, and root resolves to a colour.
- apply_retrofit.py: also loads pipeline/retro-tags.json (generated) alongside
  retrofit-tags.json. load_specs() merges the op arrays.
- port_artifact.py:
  - merge_retro(): dry-checks each retro entry against its target fragment,
    writes the ones that apply to retro-tags.json, reports MISS/SKIP ones.
  - thread-delta report: new "Retro fixes" and "Fragment structure" sections.
    Structure checks: pericope headings present + carry a ·C:V range, no old
    movement/panel/panelhead/sectionhead heading classes, aside.synoptic has
    data-anchor and contains no data-root/class=r spans.
- CLAUDE.md + port_artifact docstring updated.

## 2026-09-10 (cont.) — Phase 5: style reference updated
- matthew_study_style_reference.md §2: documented threads.note / candidates.stems
  / threads.retro. §3: pericopes crossing a chapter carry full C:V-C:V range.
  §4 + §6a checklist: tag EVERY occurrence of a Greek root (follow the lexeme,
  not the English gloss).
- pipeline/research-prompts.md §2: paste-note for re-syncing the research project.
- Thread-add restructure (5 phases) complete.

## 2026-09-10 (cont. 3) — OT citation pointer standardized
- Unit 3's format (trailing linked `(Book C:V)` Bible Hub pointer at the end of a
  `p.v` verse that quotes/cites an OT text) applied across all built units:
  - U1 1:23 (Isa 7:14); U2 2:6 (Mic 5:2), 2:15 (Hos 11:1), 2:18 (Jer 31:15),
    2:20 (Exod 4:19); U4 4:16 (Isa 9:1-2); U7 7:23 (Ps 6:8); U8 8:17 (Isa 53:4);
    U9 9:13 (Hos 6:6, mid-verse after the quote); U10 10:36 (Mic 7:6).
  - U2 2:15/2:18/2:20 previously wrapped the quoted words in the link — unwrapped,
    converted to trailing pointer.
  - Sermon "y'all heard it said" antitheses (U5 5:21-48) left unpointered by
    decision (not framed as citations; several are conflations).
  - Compare/synoptic boxes keep their own OT links (both is fine).
- matthew_study_style_reference.md: new "OT citation pointer" subsection under the
  verse component + checklist line — future artifacts emit this.

## 2026-09-10 (cont. 4) — buried synoptic asides fixed
- The 2026-09-09 synoptic splice had dropped 8 `<aside class="synoptic">` blocks
  *inside* an unclosed `<span class="gloss">` (U1 1:21, U4 4:17/4:23, U5 5:12,
  U10 9:36/10:6) or a `<div class="compare">` (U8 8:26, U9 9:13). spotlight.js
  rolled each into a plain note (bare `*` chip) or a `✦` spotlight instead of
  giving it the synoptic `✧` chip. Now every aside is a proper sibling; split
  gloss sentences rejoined. Verified in-browser: synChips == synBoxes, 0 buried,
  across all 10 units.
- port_artifact.py `_append_structure`: added a check that flags a synoptic aside
  nested inside an unclosed .gloss span or a .compare box.

## 2026-09-10 (cont. 5) — Unit 11 ported (Are You the Coming One?)
- `port_artifact.py 11` clean; local hues deeds/reed/reproach/seize/hide-reveal/
  yoke/burden. 464 occurrences, 36 threads.
- Promoted 6 new global threads from the artifact's retro notes (explicitly
  "Lane's decision this session" in the meta): skandalon (opens 5:29), metanoia
  (opens 3:2, subsumes unit-03's old local `repent` root via retag_word),
  generation (opens 11:16 itself — 1:17 tagged only for lexical completeness,
  different sense), come-here (opens 4:19), gentle (opens 5:5, unit-05's "meek"
  now tagged to it), well-pleased (opens 3:17). Added their retro-tag entries
  (corrected wording to match each unit's actual published English, which
  differed from the artifact's paraphrase) to pipeline/retrofit-tags.json.
- law-prophets reopened (11:13) — status closed -> open. Added unit-11 payoffs
  to hand-over (11:27), son-of-man (11:19), sin (11:19).
- Fixed 3 same-unit colour collisions the porter's local-hue assigner missed
  (it doesn't see tracked-thread colours absent from a unit's declared local
  `roots` list): seize/son-of-man, well-pleased/burden, gentle/righteous,
  skandalon/throw — new hexes picked by CIE76 dE>=12 against both unit-05 and
  unit-11's palettes.
- `seize` (harpazō, 11:12) left local/untracked — a candidate per the delta
  report, Lane's call to promote.
- New threads have no stems yet (thread-stems.json) — audit_thread_coverage.py
  flags this as advisory only, not blocking. build.py green.
- .gitignore: root-level source-artifact ignore pattern was `matthew_0*_*`
  (single-digit only) — widened to `matthew_[0-9][0-9]_*` for unit 11+.

## 2026-09-10 (cont. 6) — 17 new global threads + Lord→Master/Yahweh + legend fix
- Settings tab added to index.html/app/main.js/css: a topbar "Settings" popover
  with a "Center-align reading text" checkbox (localStorage `matthew:centerText`,
  applied pre-render to avoid flash). Bumped asset version to v=35.
- Fixed threads.js `rebuildLegend()`: the "✦ Cross-unit threads" header was
  hidden whenever a unit had only one legend group populated — exactly wrong for
  a unit like 9 that has threads but zero local roots, so it rendered as an
  unlabeled list. Headers now always show when their group is non-empty.
- Promoted 17 roots to global threads.json (most were already locally tagged,
  inconsistently, per unit): raise (egeirō), peace (eirēnē), good-news
  (euangelion), wage (misthos), father (patēr), righteous (dikaios/-osynē),
  seek (zēteō), spirit (pneuma), kingdom (basileia, excl. basileus "king"),
  evil (ponēros), gehenna (geenna), test (peirazō), fulfill (plēroō), worship
  (proskyneō), call (kaleō, excl. parakaleō/proskaleomai/ekklēsia/epikaleō
  compounds and legomenos), withdraw (anachōreō), worthy (axios). apostolos
  ("apostles") NOT tracked — occurs exactly once in the whole book, no
  cross-unit trajectory (Lane's call).
- Colours picked programmatically (CIE76 dE, muted-palette candidate sweep) to
  avoid collision with all 36 existing threads AND each other, book-wide (not
  just current same-unit overlaps, since several of these will co-occur with
  nearly everything eventually). Unified a pre-existing split: "right"
  (unit-03/06 local id) and "righteous" (unit-01/05/etc local id) were the same
  Greek word (dikaiosynē) under two different data-root ids — merged to
  "righteous" everywhere, "right" removed from units.json.
- Added all 17 to pipeline/thread-stems.json with hand-verified stems/excludes
  (several needed augmented-tense variants the naive stem missed, e.g.
  worship's aorist προσεκυν-/imperfect, test's aorist πειρασ-, withdraw's
  ανεχωρ-; call needed heavy excludes to keep out parakaleō/proskaleomai/
  ekklēsia/didaskale/klēronomeō homographs). Ran audit_thread_coverage.py,
  retro-tagged ~90 real gaps across units 1-11 (mix of retrofit-tags.json `add`
  entries and direct edits for same-verse duplicate-word cases the `add` op
  can't disambiguate). build green — 53 threads, 553 occurrences.
- Known deferred gaps (like the pre-existing hand-over ones): father@6:9 is
  actually tagged (inside the Lord's-Prayer `.prayer` block) but the audit's
  verse-hole-filling can't see it — false positive, not a real gap. fulfill@9:16
  (plērōma, rendered "patch") left untagged — no visible English lexical cue,
  tagging it as "fulfill"-coloured would mislead readers.
- Lord → Master (when addressing/describing Jesus, or "master" of a household/
  harvest) or → Yahweh (when standing for the divine name in OT quotations or
  direct address to God) across all 11 built units — ~30 occurrences reclassified
  by context and reworded. Left three categories untouched: NASB-labeled
  comparison quotes (unit-03, unit-07 — quoting what NASB actually says), a
  Rev 11:15-labeled quote (unit-03), and "the Lord's Prayer" as the passage's
  conventional English title (an idiom, not a translation of kyrios).

## 2026-09-12 — translation-choices.md audited against unit text
- Scripted a per-data-root dump of the actual English inside every span in
  verse text (p.v + .prayer) across units 1-11, plus greps for style terms.
  Rewrote translation-choices.md rows to match the text (apo-tote "from then",
  fringe, test/no "tempt", good-news/no "gospel", real Master/Yahweh split,
  secondary renderings for lose/raise/release/throw/urge/withdraw/worship),
  removed the stale local `repent` row, added 9 observed conventions
  (Adversary, stage-actors, sham-prophets, demon, messenger, slave, life, look,
  amen). ~12 real inconsistencies marked ⚑ + listed under "Open calls". No unit
  text changed.

## 2026-09-12 (cont.) — translation-choices.md open calls resolved
- Lane ruled on all 12 open calls; wording fixed in units 1-11: metanoia -> turn
  (3:2/3:8/3:11 already were, 4:17/11:20/11:21 changed from Repent/change(d)
  their minds); mercy 5:7 -> loyal-love; wage 5:12/5:46 -> wage (was reward);
  gentle 5:5 -> gentle (was meek); "Father in the skies" (5:48, 6:14, 6:26, 6:32,
  was "heavenly Father"); Immerser (11:11-12, was Baptizer); lepros 10:8 ->
  "cleanse the leprous" (was skin-diseased); fulfill formula unified to "filled
  full" (1:22, 2:15, 2:17, 2:23, 4:14, 8:17 — was split fulfilled/filled-full);
  "look" replaces "behold" in units 1-2 (1:20, 1:23, 2:1, 2:9, 2:13, 2:19); amen
  11:11 (was Truly); "pulled apart with care" 10:19 (was anxious); good-news
  hyphenated everywhere (10:35, 11:5); y'all's for plural possessive (11:17
  chests, 11:29 "y'all's beings" replacing "your souls"); unit-11 ring diagram
  "the Anointed" (was "the Christ"). Kept as deliberate context-drift per Lane:
  dikaios family (5 renderings), 7:26 "stupid", both synagōgē renderings,
  mercy-deed as a separate rendering from loyal-love.
- New global thread **acts-of-power** (dynamis, #9e6b1c): tagged at 7:22 and
  11:20/21/23, replacing untagged "miracles."
- Promoted three local roots to global threads (each had spread to a 2nd unit):
  **immerse** (unit-03 -> unit-11, John's title), **anxious** (unit-06 ->
  unit-10), **clean** (unit-08 -> unit-10). Colours picked via a script using
  verify_occurrences.py's own CIE76 Lab formula against every colour active in
  each unit (two rounds of manual guesses collided before switching to this).
- Tagging fixes: untagged 6:12 "debts"/"debtors" (wrongly under `release`, a
  different Greek root, opheilēma); consolidated 1:17's four "generations" onto
  `generation` alone (was double-tagged beget+generation on the first, `beget`
  alone on the rest); tagged the `learn` verb (manthanō) at 9:13 and 11:29 (was
  untagged, only the noun "learner" was); tagged `deeds` in 11:2's and 11:19's
  running verse text (was tagged only in the ring/structure diagram, not the
  translation itself); fixed three stale threads.json glosses (release "release
  / let go / leave" not "forgive"; gehenna "Gehenna" not "(hell)"; learn
  "learner" not "(disciple)").
- pipeline/retrofit-tags.json: updated the recorded literal text on 6 entries
  (mercy 5:7 x2, metanoia 4:17, fulfill 4:14, gentle 5:5, wage 5:12/5:46,
  good-news 10:35/11:5) so the retrofit replay stays idempotent against the
  new wording — apply_retrofit.py was failing to match the old strings.
- `pipeline/build.py` green throughout: 11 units, 575 in-verse occurrences, 0
  colour collisions, 0 coverage gaps across 41 audited threads (the 3 newly
  promoted + acts-of-power + 7 pre-existing threads have no Greek stems yet in
  thread-stems.json — flagged advisory-only, same as past sessions' practice).

## 2026-09-19 — G5 Matthew hygiene (platform-design-review.md B2, B5, B6, B7, B4)

- `units/unit-11.html`: added the missing `section.block.legend`. Unit 11 had
  shipped with no colour key since it was built — `rebuildLegend()` fails closed,
  so the page rendered its coloured words with nothing explaining them.
- `data/threads.json`: recoloured 5 threads. Three sets shared a hex outright
  (`sea`/`mercy` #2f6db3, `apo-tote`/`emmanuel`/`son-of-david` #8a3c70,
  `fringe`/`cross` #455a6b) and `shake` sat dE00 1.68 from `cross` — below the
  just-noticeable difference, so a fourth duplicate in practice. The more-used
  or more load-bearing member of each set kept its colour; the others moved:
  `sea` #183439, `apo-tote` #412e56, `emmanuel` #5b411f, `fringe` #9b5d4b,
  `shake` #56522e. Every pick clears BOTH the existing per-unit CIE76 threshold
  (>=12.5, the check uses 11) and CIEDE2000 >=9.4 against all 57 others and
  against `--ink`, at >=4.5:1 contrast on the cream background.
- `pipeline/verify_occurrences.py`: two new book-wide checks. (5) hard failure
  if two threads share a hex — the per-unit check only fires when they co-occur,
  which is why these sat unnoticed. (6) advisory CIEDE2000 report of the five
  closest pairs plus any thread sitting on a `--accent-*`/`--ink` value from
  styles.css. Advisory, not failing: at 58 threads a strict threshold is
  unreachable and a permanently red build is worse than no check.
  Left standing, reported by that advisory: `test`/`learn` at dE00 3.34, and
  `lose`/`cross`/`save` sharing hexes exactly with `--accent-gold`,
  `--accent-slate` and `--accent-warm`.
- `data/units.json`: unit 2's legend rows carried wrong data from the legacy
  backfill — `name` translit "kaleō"/"call", `save` "Iēsous"/'Jesus / "saves'
  (with a broken quote), `david` "basileus"/"king". Now onoma/name, sōzō/save,
  Dauid/David, matching unit 1. The 44 thread-shadowed local roots were KEPT
  (Lane's call): the local entry is the fallback if a thread is ever demoted.
  `_note` rewritten to say that, and to stop crediting retired extract_legends.py.
- `CLAUDE.md`: status 1–10 built / unit 11 next → 1–11 built / unit 12 next;
  documented `/project-side/`, `/docs/audit/`, the two sync scripts, and the
  fact that `refresh_meta.py` regenerates fragment meta FROM units.json (so a
  legend edit made in the fragment gets reverted by the next build — this bit
  us this session).
- `matthew_study_style_reference.md` §7.2: units 10 and 11 marked ✅.
- `data/threads.json`: `egerō` → `egeirō` (2x), matching translation-choices.md.
- `docs/audit/`: the six Joshua-fork drafts moved to
  `archive/joshua-fork-plan/` with a superseded banner on each and an
  `archive/README.md` saying what in them is still wanted by the shared core
  (BOOTSTRAP's irreversibility tiers, ARCHITECTURE's fork-before-generalize).
- `project-side/`: new. `synced/` is a flat generated mirror of TRACKED_FILES
  (style reference, translation-choices, threads-digest, MatthewSBLGNT.txt)
  for the Claude.ai project's GitHub connector, replacing hand-pasting.
  `pipeline/check_project_sync.py` holds TRACKED_FILES + the upload-only
  fallback; `pipeline/sync_to_github.py` refreshes the mirror.
  Diverges from Joshua deliberately: no 15-minute scheduled task (review
  A10/H9 — commit noise), and `build.py` runs the sync `--copy-only` so the
  mirror lands in the same commit as the change that caused it rather than
  committing and pushing on its own.

## 2026-09-19 (cont.) — chrome desaturation + a palette that scales

- **The ceiling was measured wrong the first time.** Ranking thread colours
  book-wide said the palette was nearly full at 58 threads. It isn't: 95 roots
  carry a colour but only 37% of pairs ever share a unit, and the densest page
  holds 27. The binding constraint is per-unit, not book-wide, and every built
  unit's tightest pair now sits at dE00 >= 6.05 against a ~2.3 JND. Room to grow.
- `css/styles.css`: the five chrome accents are now low-chroma neutrals —
  `--accent-crimson` #a8324a→#4c3d40, `--accent-gold` #8a6a2a→#6d6d54,
  `--accent-warm` #c0641a→#7f6357, `--accent-rust` #9c4f1c→#706766,
  `--accent-slate` #455a6b→#585a74. Sixteen roots sat on chrome, eleven
  byte-identical, and the stylesheet's own comment already claimed chrome was
  "independent of any unit's root palette". Saturated colour now means one
  thing only: this word is that word again. (Lane's call between desaturating
  chrome, moving chrome, or moving the 16 roots.)
- `pipeline/palette.py`: NEW. The colour policy in one place — CIE76 + CIEDE2000,
  the thresholds, the chrome accents parsed out of styles.css, the
  root-co-occurrence graph, and the candidate search. Its docstring is the
  rationale for per-unit-not-book-wide.
- `pipeline/assign_color.py`: NEW. Picks a colour for a new root instead of
  guessing. `assign_color.py <root>` (thread scope), `--unit N` (local root —
  a much weaker constraint, so better colours), `--recolour`, `--audit`.
- `pipeline/verify_occurrences.py`: rewritten around palette.py. Per-unit
  collisions now checked on BOTH metrics (dE76 >= 11, dE00 >= 6); new hard
  failure if any root sits within dE00 6 of a chrome accent or an ink value;
  the advisory now reports per-unit headroom and close pairs that never
  co-occur, which is the honest framing.
- Five roots recoloured to clear the new dE00 bar, which the old CIE76-only
  check had let through: `build` #6b5f4f→#284834 (was 4.84 from --ink-soft),
  `law-prophets` #7d6b3f→#74261a, `nations` #b06a3a→#c82d3a,
  `worthy` #2d449e→#2d47c8, `yoke` (local, unit 11) #8a3c70→#b52bbf.
- `instructions.md` + CLAUDE.md's paste-ready block: both now tell the research
  project that four files are authoritative in `project-side/synced/`, how to
  find them through the connector, that `project-side/README.md` is the index,
  and that a synced file beats an uploaded copy — say so rather than quietly
  picking one.

## 2026-09-20 — Unit 12 port

- `units/unit-12.html` ported from `source-artifacts/matthew_12_translation.html`;
  added tags the artifact left out: counsel 12:14, defame ×2 12:31, rest 12:43.
  Unit-10 retro fix from the artifact's meta: `unclean` 10:1 → `clean`.
- `data/threads.json`: 9 new threads, colours from `assign_color.py` —
  judge #105060, fruit #695b11, treasure #3d125e, sign #5c6aa3, defame #3b747d,
  house #766142, permitted #683b41, counsel #72133f, rest #1f3d51. 13 thread-delta
  payoffs applied (none closed).
- `pipeline/thread-stems.json`: stems for the 9; `raise` gained `εγερει`
  (ἐγερεῖ 12:11 was reported as over-tagged).
- `pipeline/retrofit-tags.json`: 32 `add` + text ops retro-tagging the new threads
  in units 2–11. Wording: 9:3 "blasphemes" → "defames"; 8:26 "rebuked" → "charged
  … sharply" (+ note label, Mark 4:39 row); 10:15 "judgement" → "judgment".
- `translation-choices.md`: 9 global rows, 5 new unit-local rows, epitimaō bullet, Log.
- CLAUDE.md status → units 1–12, next Unit 13; style-reference map title for Unit 12.
- build.py green: 727 occurrences, 0 gaps across 50 audited threads, tightest
  co-occurring pair dE00 6.05.

## 2026-09-20 — speak removed, with demoted (Lane)

- `speak` (laleō) untagged in unit 12 and dropped from its legend; no glossary row.
- `with` demoted from the global `emmanuel` thread to a unit-01-only local root
  (colour kept, #5b411f). Thread + `emmanuel` stems removed; unit-12 `with` spans
  unwrapped (retrofit `unwrap` ops); unit-01 meta and the style reference's
  Emmanuel note updated. 28:20 will not be tagged. build green, 713 occurrences.

## 2026-09-21 — C1–C9 cross-project decisions (prep for G6, parallel with G4)

- `pipeline/unit_meta.py`: `_threads_touching()` was dropping `note` on every
  `opens`/`payoffs` entry unconditionally, even though 114/228 entries in
  `threads.json` carry one — same bug class as Joshua's A2. Fixed to round-trip
  it when present. `note` stays optional (C4) rather than required: 114 entries
  don't have one written yet, and making it required now would fail the build
  over unwritten content, not a bug.
- `pipeline/unit_meta.py`: C5 — `threads.{opens,payoffs,candidates,retro}` are
  now all required (empty list if nothing to report), matching Joshua's
  stricter rule. `generate()` didn't emit `retro` at all before this.
- 24 instances across units 1 (14), 3, 4, 6, 9 (7) had their endnote
  `<sup class="en">` nested inside the preceding `.gloss` span instead of
  after it — surfaced while resolving C8 (Joshua's rule: markers never sit
  inside a `.gloss`). Fixed mechanically; no visible text changed.
- `units/unit-01.html`: `<section class="endnotes">` → `<div class="notes">`,
  matching the other 11 units (C7 — Matthew's shape won core).
- `matthew_study_style_reference.md`: fixed the legend text that said "may be
  a stub — the site rebuilds it from data" (C6). The site fills an *existing*
  `<ul>`; it doesn't create the section. This exact confusion is why unit 11
  shipped with no legend (B8, 2026-09-19).
- `instructions.md`: added the forward-only no-named-commentators rule for
  the artifact's prose, effective unit 13 (C3/B9). Units 1–12 keep their 64
  existing instances (18 in unit 12 alone) as a tracked backlog, not retrofit
  in this pass — Lane's call, given the real scope was 10x the review's
  estimate. Research-pass dialogue with named traditions (pass 2) is
  unaffected; this is an artifact-output rule only.
- `platform-design-review.md`: added a "C-resolved" section recording all
  nine C-item decisions with rationale, ahead of section D. C2 (who promotes
  a thread) was resolved as a per-project default rather than one forced
  policy — Joshua's autonomous-biased rule is a dated 2026-09-16 call, left
  untouched rather than overwritten by Matthew's "always ask" answer.
- Joshua repo (`../Joshua/`): converted its one built unit's
  `<section class="block notes">` to `<div class="notes">` (C7) and gave
  `css/styles.css` a plain top-divider `.notes` rule to replace the one it
  borrowed from the generic `.block` panel style — the code comment there
  already flagged this exact divergence. `pipeline/build.py` green after.

## 2026-09-22 — Intertext pass (ported from Joshua)
- `pipeline/fetch_corpus.py`: downloads MorphGNT's lemmatized SBLGNT (27 NT
  books, pinned `aaed91e5`) and 4 of CenterBLC's Text-Fabric Rahlfs-1935 LXX
  feature files (pinned `4829f374`) into `pipeline/corpus/` (git-ignored).
  Hand-parses the TF plain-text format (bare value / "start-end\tvalue" range
  lines) rather than pulling in the `text-fabric` package.
- `pipeline/greek_corpus.py`: loaders for both, keyed by
  `pipeline/greek.py`-transliterated lemma (the two corpora share no numeric
  id, so the deterministic transliterator's accent-stripped output is the
  join key — verified against the LXX's own `oslots.tf` book-boundary numbers).
- `pipeline/canon_leads.py`: ported from Joshua's Hebrew-Bible version.
  Rare-word cutoff (≤20 verses across LXX+NT) and shared-phrase cutoffs
  (word ≤300, pair ≤15 LXX verses) carried over unchanged. Synoptic hits
  (Mark/Luke) excluded from "later NT" — that material has its own
  `aside.synoptic` component already. First bug found in testing: frequency
  counter deduped per BOOK instead of per VERSE (a leftover from porting a
  set-comprehension too literally), flooding unit 13's draft with ~1300
  lines of noise; fixed, output dropped to 110 lines matching Joshua's
  quality bar. `--rare`/`--all` CLI mirrors Joshua's.
- `roots[].echo` (word-level) and `aside.echo` (verse-level) — the artifact's
  two intertext components, mirroring Joshua's. `aside.echo` shares `.gloss`'s
  note (`*`) toggle rather than getting its own chip (Lane's call, unlike
  Joshua's separate treatment) — `app/spotlight.js` buckets it with `.gloss`;
  `css/styles.css` gives it a `--accent-slate` border + CSS-prepended "cf.".
  `app/threads.js` renders a root's `echo` in the popover the same way.
- Validation ported from `bible-core`'s `check_echo()` into
  `pipeline/port_artifact.py`'s `_append_structure` (Matthew hasn't migrated
  onto the shared core, so this is a direct port, not an import): anchor
  present and `C:V`-shaped, anchor matches the verse it actually follows
  (tracks bare `<span class="n">` verse numbers same as `data_w`'s
  convention), not nested inside an unclosed `.gloss`/`.compare`, no
  `data-root`/`class="r"` inside. `unit_meta.py` validates the field itself
  (non-empty string) and now rejects any unknown `roots[]` key, not just
  `color`/`kind`/`members`.
- `build.py` runs `canon_leads.py` as a new advisory step (never fails the
  build, matching `audit_thread_coverage.py`); `check_project_sync.py`
  globs `canon-leads/canon-leads-unit-*.md` into `TRACKED_FILES` the same
  way Joshua's does.
- `instructions.md`: 3 passes → 4. New pass 3 (intertext ledger), the same
  shape as Joshua's chat-side instructions (a table: verse, target, kind,
  evidence, source, strength, verdict); pass 2's "check against
  threads-digest.md" bullet now also flags intertext candidates for pass 3
  instead of resolving them inline. `matthew_study_style_reference.md`:
  new §1a (`echo`), a `aside.echo` component snippet, checklist lines.
- Scope, per Lane: forward from unit 13 only; units 1-12 are a tracked
  backlog. LXX + rest-of-NT (not LXX-only) for the leads corpus. Own
  low-chroma chip design considered and declined in favor of the shared
  gloss toggle.

## 2026-09-23 — unit-12 wording pass (Lane)

- 12:25 "laid waste" → "made a wilderness"; 12:26 and Mark 1:13 (unit 3) "Satan" →
  "the Adversary", with a 12:26 gloss making the title explicit; 12:36 "idle" →
  "workless"; 12:5 "profane" → "treat … as common" (notes follow). All recorded as
  `text` ops in retrofit-tags.json. "Offspring of vipers" left unchanged: echidna is
  the viper (ophis is the general snake), decision pending.
- Fixed a bug from the unit-12 port: the two defame retro-ops matched text inside the
  unit meta's payoff notes and broke its JSON quoting; re-anchored them to the verse.

## 2026-09-25 — instruction files trimmed to pointers

- `instructions.md` 15.8 KB → 7.5 KB: dropped the re-described synced-file table, the
  pass-4 bullet list (now "follow the style reference, run §4"), and history asides.
- `CLAUDE.md` 16 KB → 4 KB: a "where things live" table plus workflow and guardrails.
  The layout tree defers to script docstrings, and the paste block defers to `instructions.md`.
- Rehomed first: no-named-commentators rule → style ref §4; `.gloss` marker placement
  → §4; units 1–12 backlogs (intertext, commentators) → PLAN.md "Tracked backlogs";
  "units.json wins" → `refresh_meta.py` docstring. Style ref's chat-side block → pointer.
- Bug: `apply_retrofit.apply_text` re-applied insertions whose `from` is inside `to`, so
  every build duplicated the 12:26 Adversary gloss. Fixed the already-applied guard.

## 2026-09-26 — Unit 13
- Ported unit 13; recoloured local hear/sow/hide/gather and global `fish` (#c52690) after palette FAIL.
- 14 unit-13 payoffs added to threads.json; 15 new global threads with stems (thread-stems.json); `test` stem excludes espeiras/speiras.
- retrofit-tags.json: ~40 adds/text ops across units 2–13; local hidden→hide (U6), hide-reveal split into hide + local `reveal` (U11), `seize` narrowed to biazō with harpazō as `snatch` (U11/12), fill-up→fulfill and phrase spans (completion-of-age, weeping-grinding) in U13; dragnet untagged from fish. Local `completion` kept as teleō (13:53). Build green, 0 coverage gaps.
- Follow-up (Lane): `joy` widened to chairō (2:10 "rejoiced", 5:12; stems ^χαιρ/^εχαρ); 7:15 harpax untagged and excluded from `snatch`; `gather` still excludes synagōgē. Build green, 0 gaps.

## 2026-09-26 — Reference links synced
- `reference links.txt` → `matthew_reference_links.md` (markdown, file inventory dropped in favour of `instructions.md`); added to TRACKED_FILES, README table, instructions.md synced list; style ref §5 points to it.
- instructions.md: Bible Project teacher notes cover Matt 1–8 only; from ch. 9 name the literary-canonical source used.

## 2026-09-29 — Pipeline speed (output unchanged)
- `pipeline/greek.py`: `transliterate` cached (canon_leads called it 761k times on ~5k distinct lemmas).
- `pipeline/canon_leads.py`: occurrence and LXX-pair indexes built once per corpus, not per rare lemma per unit.
- `pipeline/audit_thread_coverage.py`: verses tokenized once, `strip_accents` cached (was 2.3M calls; every thread re-scanned all of Matthew).
- Build steps 31s to ~10s; `port_artifact.py 13 --dry` 8.1s to 1.4s. canon-leads sheets and the audit output are byte-identical before and after.

## 2026-09-29 — Instruction-file review
- Each change approved by Lane (`../instructions_review_2026-09-29.md`, R1, R2, R7, R11, R15-R17, R20, R23, R24, R29, R30). Style reference: §4 endnote marker rule now matches §3 and the other books (end of the verse `<p>`, never inside `.gloss`); the `stems` native-script exception is named and the checklist example transliterated; "always sky/skies"; ✅ built marks and the scholars list removed. instructions.md: "in full" softened, stale sentence about older notes removed, synced-file list points to `project-side/README.md`, `Matt.txt` upload replaced by the synced `MatthewSBLGNT.txt` (needs a re-paste of the instruction field; the project's uploaded `Matt.txt` can go). PLAN.md: answered open question deleted, phases 6-8 status marked. CLAUDE.md pointer + colour default. project-side README: build only copies the mirror. pipeline docstrings only (stale counts, one-shot warnings on 4 scripts). `build.py` ok; nothing rebuilt or regenerated. Uncommitted; the synced mirror copy of the style reference was refreshed by the build (copy-only).

## 2026-09-30 — All books link + reading modes (from the core shell)
- "All books" top-bar link to the canon hub (`HUB_URL` in `app/main.js`; Joshua/Numbers read it from manifest.json).
- Settings regrouped like the core shell: Reading mode (with notes / every note open / translation only, `matthew:mode`), Appearance (now built in `main.js`, was an inline script in `index.html`; same `bible:theme` key), Layout. `openAll` exported from `app/spotlight.js`; `body.mode-plain` CSS hides toggles, asides, endnote markers and the notes section.
- Mobile: `.topbar-actions` wraps under 720px (four buttons overflow 375px). Asset versions bumped to v=39. Interlinear, print, verse jump + resume are PLAN.md backlog.

## 2026-09-30 — Interlinear mode (pilot for core's Greek books)
- Pipeline: `morphgnt.py`, `greek_morph.py`, `greek_lexicon.py` copied from bible-core @25efd85; `build_words.py` (from core's `emit.py`) writes `data/words/<ch>.json` for all 28 chapters and `data/lemmas.json` (18,329 words, 1,680 lemmas, all glossed), byte-identical to core's pre-revert output. New independent `verify_words.py`. Both are build steps, so the build now needs `pipeline/corpus/`. `fetch_corpus.py` also fetches `lexemes.yaml` at core's pinned commit.
- App: `app/interlinear.js` (`indexVerses`, `findVerse`, mount/unmount); fourth reading mode in `main.js`; notes and ✦ asides stay; word boxes link to `#/search/<lemma>`; 6:10–13 (inside the prayer block) get labelled boxes after it. `#/unit-NN/C:V` anchors now resolve.
- Search: `#/search/<query>` pre-fills and runs; "Greek words" block for every lemma (gloss, count, refs linked where built, dimmed where not); an exact lemma id shows that word first.
- Site-wide MorphGNT/SBLGNT credit footer. CSS: `.il*`, `.sr-lemma`, `.site-foot`; parsing hidden at ≤720px, shown in print. Asset versions v=40.
- `docs/interlinear-pilot.md`: changes from core and what core should take back. CLAUDE.md, PLAN.md updated.

## 2026-09-30 — Table overflow at 375px (unit 8)
- Unit 8's "Threads carried out" table was 348px at its narrowest in a 312px panel, so the page scrolled 4px sideways. `.table-scroll` existed in the CSS but nothing applied it: all 17 `table.exod` were bare (the other 16 fit).
- `app/main.js` `wrapTables()`: every `table.exod` is wrapped in `div.table-scroll` at render, so a too-wide table scrolls inside its panel. Fragments unchanged.
- `css/styles.css` under 720px: `table.exod` 15.5px → 14px, cells `7px 8px` (Lane's choice: wrap + tighten). The unit 8 table now fits at 312px with nothing scrolling. `styles.css` and `main.js` to v=41 (v=40 went out with the interlinear commit).

## 2026-10-01 — Onto bible-core (pass 1)
- `5666f47`: `book.json`, `data/roots.json`, `retrofit/`, `data/units.json` (groupings, units 1-13 `legacy`, unit 14 unbuilt) from tag `pre-revert-2026-09-29`; units 1-13 with `data-w`; core 0.15.0 vendored (shell, css, `Matthew-words.tsv`, `data/words/`); `data/palette.json` (124 colours) + `checks.colour_de_min: 7`, all colours re-assigned (`tools/recolour.py`); `css/theme.css` restored plus unit 8's phone-width table rule; units 4 and 6 itinerary stops closed; `pipeline/` to `archive/pipeline/`; `.github/workflows/tests.yml`; CLAUDE.md and `project-side/README.md` rewritten. `c0a5e84`: core 0.15.1 vendor.

## 2026-10-01 — Unit 14 and the chat side (pass 2)
- `d82c32c`: `units/unit-14.html` (ported), `source-artifacts/matthew_14_translation.html` (itinerary sups as ranges), `book.json` `meta_keys: ["descriptor"]`, 7 promoted threads in `data/threads.json`/`roots.json` (88 total), 18 `add`s in `retrofit/retrofit-tags.json`, boxed units 3, 4, 7, 9-12 re-tagged (tags and `data-w` only). `9646e98`: core 0.15.2.
- Chat side: `instructions.md` -> `CHAT_SIDE_INSTRUCTIONS.md` (~620 words), `resources.md` (new; `sync.skip` dropped), `matthew-literary-unit-map.md` (from style reference §7), style reference edits, CLAUDE.md (policy, retrofit recipe), `project-side/README.md`, `book.json` `paths` removed (default name), `template` base set.

## 2026-10-03 — Synoptic ✧ panels collapse again
- `.unit .synoptic { display: block }` beat the `hidden` attribute the chip toggles, so every synoptic panel sat open. Fixed in bible-core `core.css` (`.aside-box[hidden], .verse-note[hidden] { display: none }`), released as core 0.15.4 and vendored here.

## 2026-10-03 — Constable's matthew.pdf removed from the project
- `resources.md` and `matthew_reference_links.md` now say Constable is web-only (StudyLight chapter pages); the stale pointer to `instructions.md` "Files" and "three .pdf files" in the links header is replaced. Bible Project teacher notes are the only uploaded PDFs left. `CHAT_SIDE_INSTRUCTIONS.md` unchanged (still names Constable as the baseline reading, which holds via the web).

## 2026-10-03 — Commentary access from the research project's link test
- `resources.md` "On the web" rewritten (tested 2026-10-03): fetch by URL pattern first (search-and-retry, then `curl`, as fallbacks); adds Barclay (`dsb`) and Ellicott (`ebc`) on StudyLight, Ryle and Edersheim on CCEL, the BibleProject guide. Ryle correction from testing: 14:1-21 and 22:34-46 aren't missing, they sit at the end of `xiv.iv` and `xxii.iii`. Montefiore left out (Lane). `matthew_reference_links.md` Commentaries is now a what-each-is-for list pointing to `resources.md`. Instruction field unchanged.

## 2026-10-03 — Constable back in the project; fetch-tool rule corrected
- `resources.md`: Constable's Notes (2026 edition, `/mnt/project/matthew.pdf`, plain text, CRLF) moved from "On the web" to "In the project" with the grep/sed reading recipe; the StudyLight Constable paragraph is gone. The "On the web" tool rule now says the fetch tool opens only searched/linked/Lane-given URLs, `curl` doesn't work, StudyLight blocks intermittently; heading says the patterns were checked from Claude Code, not the chat project. Ellicott gets a BibleHub alternative (checked); Ryle's plain-text grep line removed; BibleProject guide marked as in the instruction field.
- `matthew_reference_links.md`: two stale "no longer uploaded" lines fixed; Constable entry keeps the soniclight upstream link.
- `CHAT_SIDE_INSTRUCTIONS.md`: BibleProject guide URL added (re-paste needed).
- `tools/constable_index.py` (new): outline heading -> body line range from `constable/matthew.txt` (git-ignored) into `constable-index.md`; `--check` compares the source sha1. Tested on a pdftotext extraction, then run in the research project on the real file: `constable-index.md` (106 sections, none unlocated; 15:1-20 → 13311-13524), added to `sync.extra`, pointed at from `resources.md`.

- 2026-10-03: unit 15 ported; `send-away` thread promoted (roots.json, threads.json, retrofit-tags.json adds in units 1, 5, 14); asynetos added to `understand`; plērēs at 15:37 tagged fulfill.
- 2026-10-07: core 0.16.0 vendored: interlinear rework (verse-number toggle, mode pill, original-script line from `data/script/`, cross-highlight, settings switches). Old stored mode "open" migrates to Notes + the open-notes switch.
- 2026-10-25: core 0.17.0 vendored (aside.story component, labelled chips, story canon harvest, noun sweep on leads sheets, reordered workflow passes, no synoptic cap). `story` enabled in book.json. Style reference: §1a "What belongs where" table + 2026-10-25 ruling (endnote-marker point carried forward open), §3 `aside.story` section, synoptic norm, §4 story checks. `CHAT_SIDE_INSTRUCTIONS.md` rewritten for the new passes (re-paste). `theme.css`: `--story-does-label: "In Matthew"`.

## 2026-10-25 — Unit 15 rebuilt, renderings revised
- Forced re-port of unit 15; retrofit `data-w` for the split send-away spans (15:32, 15:39); Rahab story ref now "Josh 2:1–21; 6:22–25".
- Renderings (Lane): paradosis → handing-down, kakologeō → speaks ill of, akyroō → stripped of authority, matēn → to no purpose, sebomai → show devotion to, koinoō → defile (gloss says "literally make common"). Local roots renamed `handing-down`, `defile`; `guide` recoloured #0090c8 (was too close to `blind`). Choices in `translation-choices.md`.

## 2026-10-25 — Unit 14 rebuilt, `king` promoted
- Forced re-port of unit 14 from the revised source; Pharaoh's-birthday box shipped as a plain story box (no `royal-birthday-feast` id); 14:12 burial echo kept; eulogeō "spoke the blessing" ruled.
- `king` (basileus) promoted book-wide (#788848); retrofit adds in units 1, 2, 5, 10, 11 (tags only); `fulfill` payoff at 14:20. Build, audit (0 gaps), test green.

## 2026-10-28 — Unit 16 ported, `anointed` and `blessed` promoted
- Ported unit 16; `anointed` (christos, #c85078) and `blessed` (makarios, #a00020) promoted book-wide; 17 retrofit `add` entries (units 1, 2, 5, 11, 13; tags only). Unit-16 payoffs added to sign, seek, evil, generation, bread, learn, understand, immerse, son-of-man, father, kingdom; son-of-man 16:13 moved off unit 17. Build, audit (0 gaps), test green.

## 2026-10-28 — Core 0.18.0
- `core_sync` + `migrate` to 0.18.0; new synced `canon-handoff-template.md`; instruction field two-chat note; style reference: `checks`, `threads.promote`, §3a rewrite, checklist items for questions/checks/promote. Matthew consistency pass: CHAT_SIDE_INSTRUCTIONS, style reference, project-side/README, CLAUDE.md, resources.md updated for the two-chat flow.

## 2026-10-28 — Core 0.19.0
- Vendored 0.19.0: `python -m biblecore lxx` (verse lemmas, `--expect`, `--checks N`; `!lemma` = absent), `audit` ends with paste-ready retrofit `add` JSON, `port --answers FILE`, `biblecore test` notes CRLF policy files. `data/roots.json` and `retrofit/retrofit-tags.json` rewritten LF (the new check flagged them; no content change).

## 2026-10-29 — Open calls asked before drafting (unit 17 gap)
- Unit 17's handoff said "Questions for Lane: none" while listing six provisional wording calls; the build chat settled them and overrode two `translation-choices.md` rulings (Satan → Adversary, trustless → not-trusting) unasked.
- bible-core: `workflow.md` pass 4 now asks every open call (handoff calls, provisional renderings, ruling conflicts, uncovered lexemes) by popup before drafting, "none" never a reason to skip; pass 3 scans Verse by verse for provisional/check/match and counts. `handoff-template.md`: one "Calls for Lane (N)" section, the only place provisional wording may appear. New `python -m biblecore handoff-check FILE` (warn-only lint) + test.
- Matthew: CHAT_SIDE_INSTRUCTIONS build-chat sentence (re-paste needed), style reference §3a and checklist. Vendoring pending Lane's OK on the diffs.

## 2026-10-29 — Unit 17 re-port and thread delta
- `port 17 --force` from the updated source artifact; story box 17:1 par-ref "Exod 24; 34" -> "Exod 24:15–18; 34:29–35" (validator needs verses).
- Applied 20 unit-17 payoffs to `data/threads.json` (learn, skandalon, follow, save, lose, father, kingdom, light, well-pleased, eye, understand, immerse, mercy, generation, little-faith, grieve, house, king, sea, throw). No promotions, none closed.

## 2026-10-30 — Instruction trim
- Rewrote CHAT_SIDE_INSTRUCTIONS (lens + chat routing), style reference (core numbering, §8 example, markup left to components-reference, judgment-only checklist), CLAUDE.md (recipe to docs/retrofit.md, Constable steps to the tool docstring), translation-choices (log and fix history out, 23 thread rows and unit 15-16 rulings in), resources (merged reference links; dropped from book.json sync). Unit map: sections 3-4 cut, emmanuel tag removed.
- Archived to archive/docs-2026-10-30/: PLAN.md, matthew_reference_links.md, intertext-build-prompt.md, intertext-redesign-handoff.md, chat-side-findings-unit-16.md, Project INstructions.txt, interlinear-prompt.md.
- 2026-10-30: core 0.22.1 vendored (warn-only `docs` size budget in `biblecore test`); `book.json` sets style_reference to 18 KB.
## 2026-10-30 — Unit 18 port
- Added units/unit-18.html; promoted `debt`, `gain`, `mikros` in data/roots.json + threads.json (colours from `colour`); retrofit adds for mikros (10:42, 11:11, 13:32) and gain (16:26) in retrofit-tags.json; opens/tags in boxed units 6, 10, 11, 13 (tags only) and unit 17.
- Source artifact edited by hand: root `kerdainō` → `kerdaino`; promote[] moved into payoffs[] after promoting by hand (retro[] needs tracked threads, promote[] rejects them); research chat's `skandalon` retro at 17:27 dropped (already tagged, produced a nested span).

## 2026-11-04 — Core 0.25.0 and consistency fixes
- Core 0.23.2 -> 0.24.0 (precedence ladder, single rules, Decisions section, warn-only logs check) -> 0.25.0 (paste tracking removed) vendored; `migrate` refreshed units 14-18 meta.
- CHAT_SIDE_INSTRUCTIONS: precedence ladder replaces "wins over it"; core-workflow.md in the build list; "handoff lists none" = one line then draft; box list defined; cap wording "roughly three to six, no floor, no cap"; ch. 23 debate note.
- Style ref: same cap wording; says the Greek letters in the scheme line are the only script exception. translation-choices and project-side/README: "do not copy native script" for Matthew-words.tsv and MatthewSBLGNT.txt.

## 2026-11-05 — core 0.27.0
- Three-chat loop (research, verse, build) in the field, from unit 19. Unit packs only from 19, not 14-18 (already ported). `lxx --checks` is the Greek counterpart to Numbers' Hebrew checks runner; no Greek runner built.
- Template merge was by hand: Matthew's files had diverged too far for a 3-way merge (conflicts in all six). `unit-pack` works on Greek; tested on 19, output deleted so it's generated fresh at the unit's start.
- Field is 5.2 KB (budget 5), core-workflow.md 12 KB (budget 9, shared with the other books).

## 2026-11-11 — Lean instructions (core 0.30.0)
- Layout: `CLAUDE.md` imports `biblecore/BOOK_CLAUDE.md`; `fragment-contract.md` is the shared contract and the style reference holds only this book's differences (it wins); each chat fetches one `card-*.md`. The pre-lean full style reference, CLAUDE.md and project-side README are in git history (the commit before this one).
- The style reference already governed only units 14 on, so all of it moved; units 1-13 are untouched. Matthew keeps its own worked example (masthead `greek-title`, `descriptor`) and its `translit` rule (same-stem forms joined by `·`), which differs from the shared contract.
- Core 0.30.1: doc budgets match the files' sizes; over budget means cut or move something, and raising one is Lane's call (`biblecore/BOOK_CLAUDE.md`, "Keeping instruction files lean").

## 2026-11-19 — Unit 19 port (core 0.36.1)
- Source artifact's `threads.promote[].entry` had `unit` as `"unit-05"` and `opens` without `ref`; `meta.py` wants int `unit`, and `opens` either `{unit, ref, note?}` or note-only. Fixed in the source (note-only `opens`; the code computes unit/ref). `fragment-contract.md` still says `{unit, note?}`: a core doc gap worth telling bible-core.
- Promoting `command`, `life`, `whole` collided with older local roots of the same name (unit 14 keleuō, unit 17 psychē, unit 5 holos). Local roots can't shadow a thread, so renamed to `order`, `psyche`, `holos` in `data/units.json` (refresh regenerates fragment meta from there) and the spans; unit 5 touched in tags and meta only.
- Lane ruled `deuro` joins `come-here` (LSJ pairing unchecked). The `Gen 2:24` check expected `proskollaomai`; the LXX lemma is `proskollaō`, claim holds. NT refs in checks[] can't run through `lxx` (LXX books only).

## 2026-11-24: v2, everything in Claude Code
- Why: one unit cost Lane ~20 minutes across three Claude.ai chats (listening, go-aheads, box veto, copying files). Now Lane only answers calls; strong boxes ship on Claude's judgment, tentative ones go to Lane.
- Commentaries are cut per unit ahead of time (`tools/split_sources.py`) so no session re-finds sections. Constable's chiasm rows ("D ... vv. 24-33") look like section headings; the splitter skips lines with "vv.".
- Chat cards were deleted from the vendored files; a future `core_sync` will bring them back until the loop is lifted into core.
- Handoff keeps core's section names so `handoff-check` still lints it.
- No agent reads more than ~100 KB: commentaries are cut into <=80 KB parts, each digested by its own agent; scene agents read digests, not commentaries; the unit session only coordinates. Aim: no agent ever compacts.
- France: the NICNT (2007) replaced the Tyndale (1985) scan. Its endnotes sit at the back of the e-book, numbered and full of native Greek; left out.
- Tried, then reverted the same day: ~30 small agents per unit (digest per commentary chunk, research/write/check/build per scene) to keep every context under ~100 KB. With a 1M context it bought nothing: the heaviest unit's sources are ~240k tokens, and each hand-off lost context plus paid a start-up cost. Now one session per unit + one fact-checker (separate on purpose, for fresh eyes).
- Build split from study: page rules (~35 KB) and port noise only in the `builder` agent, which starts fresh after Lane's answers. Research and prose stay in one session; splitting there would lose what was read.
- 2026-12-23 (unit 25): `corpus/lxx/word.tf` went missing (gitignored), so every `biblecore lxx` call failed. Restored by copying it from `../Leviticus v2/corpus/lxx/` (same dataset, other .tf sizes identical). Check it first if LXX lookups break.
- 2026-12-23 (unit 25): the retrofit `add` op nests a second span when the same word appears twice in one verse (9:15, 5:19). Use a `text` op for such verses.
- 2026-12-23 (unit 25): Tobit is unknown to the core's reference parser; a box citing only Tobit fails, so the Tobit box carries an Isa 58:7 ref too. Kyrios in verse text stays "Master" (translation-choices rules out "Lord"), even where a call says "Lord".
- 2026-12-28 (unit 26): audit shows 1 gap, `mikros` at 26:39. The thread note says the adverb there stays untagged, and audit has no waiver, so either tag it or teach core an exception.
- 2026-12-28 (unit 26): the LXX corpus files the adverb `autou` ("here", Gen 22:5) under `autos`, so a check can't expect `autou`; check the verb instead.
- 2026-12-30 (unit 27): `data/threads.json` still had rows under the old chapter-per-unit numbering; they leaked onto the page and made `apply-delta` skip new rows ("already has a payoff"). Chapter 27 rows are now unit 28, chapter 28 rows unit 29.
- 2026-12-30 (unit 27): unit 27's source still carries the `disown` entry in `promote[]`; move it to `payoffs` before any re-port ("already a thread").

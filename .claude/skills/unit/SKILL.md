---
name: unit
description: Do one Matthew unit: read it, find its connections, write Lane's short reading, check it, show Lane the finds, then hand the build to the builder agent. Use for "do unit N", "/unit N", or from the finish conductor. Resumes where the unit stands.
---

# Unit N

A unit gives Lane: the translation, the best two or three finds, their threads, and a short note only where a reader would go wrong without it. Short enough to take in at one sitting.

NN = zero-pad. Files in `work/NN/`. Resume at the first missing one: `python tools/unit_status.py N`. Library and research sit outside this repo, in `C:/Users/enalh/Work/Projects/Bible/` (below: BIBLE).

## 1. Read the passage

Read `BIBLE/patterns/how-to-read.md`, and `lens.md` in this repo. Then the Greek, and nothing else yet: `python tools/kit.py greek <range> --text` (drop `--text` for the word forms). Write your own connections at the top of `work/NN/notes.md`, before opening anything below.

## 2. Test and extend

- Library: `py BIBLE/patterns/tools/find.py <passage>`, then the words, people and places you marked. Same folder: `verse.py`, `together.py`.
- Research page: `BIBLE/research/` holds the commentaries, already condensed. Open one (`kit.py range <verses> --source <name>`) only for a verse the page leaves unclear. No page for this passage → tell Lane first; don't read them all here.
- `python -m biblecore unit-pack N --out work/NN/pack.md`: settled wording, ids, threads. Copy, never recall. Read down to `## Leads`; the word sweeps below it only if you are short of finds.
- Read each older scene you mean to use: the story in English (`kit.py bible <BOOK> <range>`), its wording with `verse.py` (`--phrase` finds an exact Greek phrase anywhere). Same for Mark's and Luke's telling, where Matthew's change may matter.

`notes.md`, one row a link, dropped ones too: verse, target, shared words, what changes, how sure (solid / possible / thin), whose (ours / library / commentary), use (find / line / drop).

## 3. Write `briefing.md`

700-1,000 words, made to be heard: flowing, no bullets, bold, references or verse numbers.

1. Where we are in the book, and the famous background, in a few lines.
2. The two or three finds, each told as the guide says.
3. What the threads do here.
4. Short notes, only for a likely misreading, a real split between readers, or something a find depends on. None is fine.

## 4. Check

`fact-checker` agent, unit N. Wait for it, and see that `work/NN/factcheck.md` exists.

## 5. Show Lane

`calls.md`: `## Calls for Lane (N)`, `## Decided without Lane` (one line each, new threads to promote included), `## Answers` (empty).

Decide all you can. Popups, four at most each: the finds first, story then connection (loved it / good, not special / obvious / a stretch), then the few wording choices that are truly Lane's, recommended first. Lane away → `PushNotification`, end turn.

A stretch is dropped, and "good" or "obvious" shrinks to a line. Fix `briefing.md` to match.

## 6. Build and keep

Unit N-1 not shipped → say so, end turn. Else `builder` agent, unit N; relay its result. Read the page's boxes and notes once: anything that says more than `factcheck.md` passed gets cut back. Then put the finds and Lane's answers in the library as scenes (`BIBLE/patterns/README.md`, "Adding a find"), and run `find.py check`.

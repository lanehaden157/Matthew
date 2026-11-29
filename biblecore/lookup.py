"""Read any verse of the Bible in its original language, one word at a time.

    python -m biblecore hebrew Num 5:26                 # Hebrew OT, any book
    python -m biblecore hebrew Exod 30:35 --find qeto    # only verses with that lemma
    python -m biblecore hebrew --find 7133a              # every verse in the Hebrew Bible
    python -m biblecore hebrew Lev --find 7133a          # ... in one book
    python -m biblecore greek 1Cor 5:6-8                 # Greek NT, any book
    python -m biblecore greek --find zumē                # every NT verse with a lemma

A studio book runs the same through `python tools/kit.py hebrew|greek ...`.
The Greek of the LXX is `python -m biblecore lxx BOOK C:V --words`.

Per verse: the verse's WEB English (when sources/text/web-bible.txt is
there), then one entry per word: `transliteration [lemma id gloss; parsing]`,
the shape of `kit.py words`. Transliteration only, no native script. Lemma
ids are the book data's: Strong's number plus a letter for Hebrew
(`7133a`), the transliterated lemma plus a digit for Greek (`tis2`).

Numbering. A passage is given in English numbering (what the study cites).
Where the Hebrew Bible numbers a verse differently (morphhb's VerseMap.xml:
Num 16:36 is Heb 17:1) the header says so. Hebrew words come from morphhb
(`paths.wlc`, npm), Greek NT words from MorphGNT's SBLGNT (`paths.morphgnt`,
`fetch`), glosses from Strong's (Hebrew) and the MorphGNT lexicon (Greek).

--find LEMMA: a lemma id (`7133a`; `7133` matches every letter variant;
`tis` matches `tis2`), a lemma's transliteration (`qorban`), or a word's own
transliteration. With a passage, only its verses containing the lemma print,
the matching words marked `*`; without one, the verses of the book (or the
whole Bible) are listed, one line each, `--cap` of them.
"""
import argparse
import os
import re
import sys
import types
import unicodedata
import xml.etree.ElementTree as ET

# OSIS id -> (name, WEB file code, other spellings, testament)
BOOKS = [
    ("Gen", "Genesis", "GEN", ["gn"], "ot"), ("Exod", "Exodus", "EXO", ["ex", "exo"], "ot"),
    ("Lev", "Leviticus", "LEV", ["lv"], "ot"), ("Num", "Numbers", "NUM", ["nm", "nu"], "ot"),
    ("Deut", "Deuteronomy", "DEU", ["dt"], "ot"), ("Josh", "Joshua", "JOS", [], "ot"),
    ("Judg", "Judges", "JDG", ["jg"], "ot"), ("Ruth", "Ruth", "RUT", [], "ot"),
    ("1Sam", "1 Samuel", "1SA", ["1sm"], "ot"), ("2Sam", "2 Samuel", "2SA", ["2sm"], "ot"),
    ("1Kgs", "1 Kings", "1KI", ["1kg"], "ot"), ("2Kgs", "2 Kings", "2KI", ["2kg"], "ot"),
    ("1Chr", "1 Chronicles", "1CH", [], "ot"), ("2Chr", "2 Chronicles", "2CH", [], "ot"),
    ("Ezra", "Ezra", "EZR", [], "ot"), ("Neh", "Nehemiah", "NEH", [], "ot"),
    ("Esth", "Esther", "EST", [], "ot"), ("Job", "Job", "JOB", [], "ot"),
    ("Ps", "Psalms", "PSA", ["psalm", "pss"], "ot"), ("Prov", "Proverbs", "PRO", ["pr"], "ot"),
    ("Eccl", "Ecclesiastes", "ECC", ["qoh", "qoheleth"], "ot"),
    ("Song", "Song of Songs", "SOL", ["songofsolomon", "cant", "sos"], "ot"),
    ("Isa", "Isaiah", "ISA", ["is"], "ot"), ("Jer", "Jeremiah", "JER", [], "ot"),
    ("Lam", "Lamentations", "LAM", [], "ot"), ("Ezek", "Ezekiel", "EZE", ["ezk"], "ot"),
    ("Dan", "Daniel", "DAN", ["dn"], "ot"), ("Hos", "Hosea", "HOS", [], "ot"),
    ("Joel", "Joel", "JOE", ["jl"], "ot"), ("Amos", "Amos", "AMO", ["am"], "ot"),
    ("Obad", "Obadiah", "OBA", ["ob"], "ot"), ("Jonah", "Jonah", "JON", [], "ot"),
    ("Mic", "Micah", "MIC", [], "ot"), ("Nah", "Nahum", "NAH", [], "ot"),
    ("Hab", "Habakkuk", "HAB", [], "ot"), ("Zeph", "Zephaniah", "ZEP", [], "ot"),
    ("Hag", "Haggai", "HAG", [], "ot"), ("Zech", "Zechariah", "ZEC", [], "ot"),
    ("Mal", "Malachi", "MAL", [], "ot"),
    ("Matt", "Matthew", "MAT", ["mt"], "nt"), ("Mark", "Mark", "MAR", ["mk"], "nt"),
    ("Luke", "Luke", "LUK", ["lk"], "nt"), ("John", "John", "JOH", ["jn"], "nt"),
    ("Acts", "Acts", "ACT", [], "nt"), ("Rom", "Romans", "ROM", [], "nt"),
    ("1Cor", "1 Corinthians", "1CO", [], "nt"), ("2Cor", "2 Corinthians", "2CO", [], "nt"),
    ("Gal", "Galatians", "GAL", [], "nt"), ("Eph", "Ephesians", "EPH", [], "nt"),
    ("Phil", "Philippians", "PHI", ["php"], "nt"), ("Col", "Colossians", "COL", [], "nt"),
    ("1Thess", "1 Thessalonians", "1TH", ["1thes"], "nt"),
    ("2Thess", "2 Thessalonians", "2TH", ["2thes"], "nt"),
    ("1Tim", "1 Timothy", "1TI", [], "nt"), ("2Tim", "2 Timothy", "2TI", [], "nt"),
    ("Titus", "Titus", "TIT", [], "nt"), ("Phlm", "Philemon", "PHM", ["phm"], "nt"),
    ("Heb", "Hebrews", "HEB", [], "nt"), ("Jas", "James", "JAM", ["jam"], "nt"),
    ("1Pet", "1 Peter", "1PE", [], "nt"), ("2Pet", "2 Peter", "2PE", [], "nt"),
    ("1John", "1 John", "1JO", ["1jn"], "nt"), ("2John", "2 John", "2JO", ["2jn"], "nt"),
    ("3John", "3 John", "3JO", ["3jn"], "nt"), ("Jude", "Jude", "JUD", [], "nt"),
    ("Rev", "Revelation", "REV", ["rv"], "nt"),
]
INFO = {o: (name, web, test) for o, name, web, _alts, test in BOOKS}
VERSE_MAX = 999
CAP_DEFAULT = 40


def _norm(s):
    return re.sub(r"[\s.]", "", s).lower()


def _spellings():
    table = {}
    for osis, name, web, alts, _t in BOOKS:
        for s in (osis, name, web, *alts):
            table.setdefault(_norm(s), osis)
    return table


def resolve_book(name, testament=None):
    """The OSIS id for a spelling ('Num', 'NUM', 'Numbers', '1 Cor'), or
    None. A unique prefix of three letters or more also works."""
    want = _norm(name)
    table = {k: o for k, o in _spellings().items()
             if testament in (None, INFO[o][2])}
    if want in table:
        return table[want]
    hits = {o for k, o in table.items() if len(want) >= 3 and k.startswith(want)}
    return hits.pop() if len(hits) == 1 else None


def parse_range(text):
    """'5:26' | '5:26-28' | '5:26-6:3' | '5' | '5-6' | '' -> ((c, v), (c, v));
    '' is the whole book. ValueError otherwise."""
    t = text.strip().replace("–", "-").replace("—", "-")
    if not t:
        return (1, 1), (999, VERSE_MAX)
    m = re.fullmatch(r"(\d+)(?::(\d+))?(?:\s*-\s*(?:(\d+):)?(\d+))?", t)
    if not m:
        raise ValueError(f"not a passage: {text!r} (like 5:26, 5:26-28, 5:26-6:3 or 5)")
    c1, v1, c2, v2 = m.groups()
    c1 = int(c1)
    if v1 is None:                              # a chapter, or chapters
        return (c1, 1), (int(v2) if v2 else c1, VERSE_MAX)
    lo = (c1, int(v1))
    if v2 is None:
        return lo, lo
    return lo, (int(c2) if c2 else c1, int(v2))


def split_ref(words):
    """['1', 'Cor', '5:6-8'] / ['Num', '5:26'] / ['Lev'] -> (osis, lo, hi)."""
    text = " ".join(words).strip()
    m = re.fullmatch(r"((?:[1-3]\s?)?[A-Za-z][A-Za-z. ]*?)\s*(\d[\d:\s\-–—]*)?", text)
    if not m:
        raise ValueError(f"not a passage: {text!r}")
    osis = resolve_book(m.group(1))
    if osis is None:
        raise ValueError(f"unknown book {m.group(1).strip()!r}")
    lo, hi = parse_range(m.group(2) or "")
    return osis, lo, hi


def fold(s):
    """Lower case without accents, macrons, hyphens and apostrophes."""
    s = unicodedata.normalize("NFD", (s or "").lower())
    return re.sub(r"[^a-z0-9]", "", "".join(c for c in s if not unicodedata.combining(c)))


def skeleton(s):
    """fold() with doubled letters collapsed (checks.py's matching rule)."""
    return re.sub(r"(.)\1+", r"\1", fold(s))


# ------------------------------------------------------------------ English

_web = {}


def web_english(root, osis, c, v):
    """The WEB verse from <root>/sources/text/web-bible.txt, or ''."""
    path = os.path.join(root, "sources", "text", "web-bible.txt")
    if path not in _web:
        table = {}
        if os.path.exists(path):
            with open(path, encoding="utf-8") as fh:
                for line in fh:
                    m = re.match(r"(\w{3}) (\d+):(\d+) (.*)", line.rstrip("\n"))
                    if m:
                        table[(m.group(1), int(m.group(2)), int(m.group(3)))] = m.group(4)
        _web[path] = table
    return _web[path].get((INFO[osis][1], c, v), "")


# ------------------------------------------------------------------ Hebrew

_heb = {}
_glosses = {}


def hebrew_book(wlc, osis):
    """[(ch, v, source (ch, v), [word dict])] in the English numbering, from
    morphhb; a displayed verse built from two source verses comes back once,
    with the first source verse."""
    key = (wlc, osis)
    if key in _heb:
        return _heb[key]
    from biblecore import versify
    from biblecore.corpus import oshb
    src = os.path.join(wlc, f"{osis}.xml")
    if not os.path.exists(src):
        sys.exit(f"morphhb not found at {src} -- run `npm ci` (package.json pins it) "
                 f"or set paths.wlc in book.json")
    root = ET.parse(src).getroot()
    div = root.find(f".//o:div[@osisID='{osis}']", oshb.NS)
    rows = []
    for chap in div.findall("o:chapter", oshb.NS):
        for verse in chap.findall("o:verse", oshb.NS):
            oshb._walk_verse(verse, verse.get("osisID"), rows, [])
    raw = [dict(zip(("word_id", "ref", "surface", "lemma", "morph"), r)) for r in rows]
    shown = oshb._display_rows(raw, versify.load(wlc).get(osis, {}))
    out, index = [], {}
    for w in shown:
        k = (w["ch"], w["v"])
        if k not in index:
            index[k] = len(out)
            out.append((w["ch"], w["v"], tuple(int(x) for x in w["ref"].split(".")[1:]), []))
        out[index[k]][3].append(w)
    _heb[key] = out
    return out


def hebrew_glosses(lexicon):
    if lexicon not in _glosses:
        from biblecore import leads
        from biblecore.emit import _lexicon_forms
        _glosses[lexicon] = (leads.load_glosses(lexicon), _lexicon_forms(lexicon))
    return _glosses[lexicon]


def hebrew_word(w, glosses):
    """{t, l, g, m, surface} for one OSHB word row."""
    from biblecore.emit import main_lemma
    from biblecore.lang import hebrew, hebrew_morph
    lid = main_lemma(w["lemma"])
    bare = re.match(r"\d+", lid).group() if re.match(r"\d+", lid) else ""
    gloss = glosses.get(bare, "")
    return {"t": hebrew.transliterate_word(w["surface"], w["lemma"], w["morph"]),
            "l": lid, "g": gloss.split(";")[0].strip(),
            "m": hebrew_morph.describe(w["morph"])}


def hebrew_matcher(query, forms):
    """(test on a word row's lemma id, surface test) for --find QUERY: the
    lemma ids it names (id, bare Strong's number, or a lemma's
    transliteration), else any word whose own transliteration matches."""
    from biblecore.lang import hebrew
    q = query.strip()
    idm = re.fullmatch(r"[Hh]?(\d+)([a-z]?)", q)
    sk = skeleton(q)
    if idm:
        num, letter = idm.groups()
        return (lambda lid: lid == num + letter if letter
                else lid.rstrip("abcdefghijklmnopqrstuvwxyz") == num), None
    bares = {n for n, f in forms.items()
             if skeleton(hebrew.transliterate_word(f, n, None)) == sk}
    if bares:
        return (lambda lid: re.sub(r"[a-z]+$", "", lid) in bares), None
    return None, (lambda t: skeleton(t) == sk or any(skeleton(p) == sk for p in re.split(r"[-\s]", t)))


def hebrew_hits(words, glosses, test):
    """The word rows of one verse that --find matches, and all its rows."""
    lid_test, surface_test = test
    rows = [hebrew_word(w, glosses) for w in words] if surface_test else None
    got = []
    for i, w in enumerate(words):
        if lid_test:
            from biblecore.emit import main_lemma
            if lid_test(main_lemma(w["lemma"])):
                got.append(i)
        elif surface_test(rows[i]["t"]):
            got.append(i)
    return got


# ------------------------------------------------------------------- Greek

_nt_ids = {}
_nt_books = {}


def _shim(folder):
    return types.SimpleNamespace(path=lambda _key: folder)


def nt_ids(folder):
    if folder not in _nt_ids:
        from biblecore.corpus import morphgnt
        _nt_ids[folder] = morphgnt.lemma_ids(_shim(folder))
    return _nt_ids[folder]


def nt_book(folder, osis):
    """[(ch, v, [word dict])] for one NT book of MorphGNT."""
    key = (folder, osis)
    if key in _nt_books:
        return _nt_books[key]
    from biblecore.corpus import morphgnt
    from biblecore.lang import greek, greek_morph
    stem = dict(morphgnt.FILES).get(osis)
    path = os.path.join(folder, f"{stem}-morphgnt.txt") if stem else ""
    if not stem or not os.path.exists(path):
        sys.exit(f"MorphGNT not found at {path or folder} -- run `python -m biblecore fetch`")
    ids = nt_ids(folder)
    out, index = [], {}
    for _bk, c, v, pos, parse, _t, word, _norm_, lemma in morphgnt._rows(path):
        k = (int(c), int(v))
        if k not in index:
            index[k] = len(out)
            out.append((k[0], k[1], []))
        out[index[k]][2].append({"t": greek.transliterate(word), "l": ids[lemma], "lemma": lemma,
                                 "m": greek_morph.describe(f"{pos}:{parse}")})
    _nt_books[key] = out
    return out


def greek_glosses(path):
    """{lemma id: first gloss} from the MorphGNT lexicon; {} when absent."""
    from biblecore.lang import greek_lexicon
    if not path or not os.path.exists(path):
        core = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                            "corpus", "lexicon", "lexemes.yaml")
        path = core if os.path.exists(core) else None
    # NFC keys: the LXX's lemmas use oxia (U+1F77), the lexicon tonos (U+03AF)
    return ({unicodedata.normalize("NFC", k): g for k, g in greek_lexicon.load_glosses(path).items()}
            if path else {})


def greek_matcher(query):
    q = query.strip()
    qf = fold(q)
    qnfc = unicodedata.normalize("NFC", q)
    bare = qf.rstrip("0123456789")
    exact = bool(re.search(r"\d$", fold(q))) and not q.isdigit()

    def match(word):
        lid = fold(word["l"])
        if lid == qf or (not exact and lid.rstrip("0123456789") == bare):
            return True
        if unicodedata.normalize("NFC", word.get("lemma", "")) == qnfc:
            return True
        return any(fold(p) == qf for p in re.split(r"[-\s]", word["t"]))
    return match


# ------------------------------------------------------------------ output

def entry(word, glosses, star=False):
    g = (glosses.get(unicodedata.normalize("NFC", word["lemma"]), "") if "lemma" in word
         else word.get("g", ""))
    g = g.split(";")[0].strip() if g else ""
    return f"{'*' if star else ''}{word['t']} [{word['l']}{' ' + g if g else ''}; {word['m']}]"


def span(lo, hi):
    """'5:26', '5:6-8', '5:6-6:3', '5' (a chapter), 'whole book'."""
    if lo == (1, 1) and hi == (999, VERSE_MAX):
        return "whole book"
    if hi[1] == VERSE_MAX:
        return f"{lo[0]}" + (f"-{hi[0]}" if hi[0] != lo[0] else "")
    if hi == lo:
        return f"{lo[0]}:{lo[1]}"
    return f"{lo[0]}:{lo[1]}-{hi[1] if hi[0] == lo[0] else f'{hi[0]}:{hi[1]}'}"


def label(osis):
    return INFO[osis][0]


def _trim(s, n=100):
    return s if len(s) <= n else s[:n - 1].rstrip() + "…"


def read_hebrew(b, osis, lo, hi, find=None, out=print):
    from biblecore import versify  # noqa: F401  (documented numbering source)
    glosses, forms = hebrew_glosses(b.path("lexicon"))
    test = hebrew_matcher(find, forms) if find else None
    shown = 0
    for c, v, src, words in hebrew_book(b.path("wlc"), osis):
        if not lo <= (c, v) <= hi:
            continue
        hit = set(hebrew_hits(words, glosses, test)) if test else set()
        if test and not hit:
            continue
        rows = [hebrew_word(w, glosses) for w in words]
        shown += 1
        eng = web_english(b.root, osis, c, v)
        out(f"\n{label(osis)} {c}:{v}{'  ' + eng if eng else ''}")
        if src != (c, v):
            out(f"   (Hebrew numbering {src[0]}:{src[1]})")
        out("   " + " | ".join(entry(r, {}, i in hit) for i, r in enumerate(rows)))
    if not shown:
        out(f"\nnothing: {label(osis)} {lo[0]}:{lo[1]}"
            + (f" has no verse with {find!r}" if find else " is not a verse of the Hebrew Bible"))
    return shown


def read_greek(b, osis, lo, hi, find=None, out=print):
    folder = b.path("morphgnt")
    glosses = greek_glosses(b.path("greek_lexicon"))
    match = greek_matcher(find) if find else None
    shown = 0
    for c, v, words in nt_book(folder, osis):
        if not lo <= (c, v) <= hi:
            continue
        if match and not any(match(w) for w in words):
            continue
        shown += 1
        eng = web_english(b.root, osis, c, v)
        out(f"\n{label(osis)} {c}:{v}{'  ' + eng if eng else ''}")
        out("   " + " | ".join(entry(w, glosses, bool(match and match(w))) for w in words))
    if not shown:
        out(f"\nnothing: {label(osis)} {lo[0]}:{lo[1]}"
            + (f" has no verse with {find!r}" if find else " is not a verse of the NT"))
    return shown


def list_hits(b, kind, osises, find, cap, out=print):
    """One line per verse, across books: the matched word's entry."""
    hits, per_book = [], {}
    if kind == "hebrew":
        glosses, forms = hebrew_glosses(b.path("lexicon"))
        test = hebrew_matcher(find, forms)
        for osis in osises:
            for c, v, _src, words in hebrew_book(b.path("wlc"), osis):
                idx = hebrew_hits(words, glosses, test)
                if idx:
                    got = [hebrew_word(words[i], glosses) for i in idx]
                    hits.append((osis, c, v, got, {}))
                    per_book[osis] = per_book.get(osis, 0) + 1
    else:
        glosses = greek_glosses(b.path("greek_lexicon"))
        match = greek_matcher(find)
        for osis in osises:
            for c, v, words in nt_book(b.path("morphgnt"), osis):
                got = [w for w in words if match(w)]
                if got:
                    hits.append((osis, c, v, got, glosses))
                    per_book[osis] = per_book.get(osis, 0) + 1
    out(f"{len(hits)} verses with {find!r}: "
        + ", ".join(f"{label(o)} {n}" for o, n in per_book.items()) if hits
        else f"no verse with {find!r}")
    for osis, c, v, got, gl in hits[:cap]:
        eng = web_english(b.root, osis, c, v)
        out(f"  {label(osis)} {c}:{v}  " + ", ".join(entry(w, gl) for w in got)
            + (f"  — {_trim(eng)}" if eng else ""))
    if len(hits) > cap:
        out(f"  ... {len(hits) - cap} more (--cap N, or name a book or passage)")
    return len(hits)


def nt_keys(b, osis, lo, hi):
    """The lemma ids of an NT passage, for a unit's checks[]."""
    return [w["l"] for c, v, words in nt_book(b.path("morphgnt"), osis)
            if lo <= (c, v) <= hi for w in words]


# --------------------------------------------------------------------- CLI

def main(kind, argv=None):
    ap = argparse.ArgumentParser(
        prog=f"biblecore {kind}", description=__doc__.split("\n\n")[0],
        epilog="Passage: BOOK C:V[-V|-C:V], a book alone, or a chapter (Num 5).")
    ap.add_argument("ref", nargs="*", help="Book C:V[-C:V]")
    ap.add_argument("--find", "--lemma", metavar="LEMMA", help="only verses with this lemma")
    ap.add_argument("--cap", type=int, default=CAP_DEFAULT,
                    help="most verses a whole-book or whole-Bible list prints")
    a = ap.parse_args(argv)
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    from biblecore.book import book
    b = book()
    want = "ot" if kind == "hebrew" else "nt"
    if not a.ref and not a.find:
        ap.error("give a passage (Num 5:26) or --find LEMMA")
    try:
        if a.ref:
            osis, lo, hi = split_ref(a.ref)
            if INFO[osis][2] != want:
                sys.exit(f"{label(osis)} is in the {'Old' if want == 'nt' else 'New'} Testament: "
                         f"use `{'hebrew' if want == 'nt' else 'greek'}` (LXX: `lxx {label(osis)} C:V --words`)")
    except ValueError as exc:
        sys.exit(str(exc))
    if a.ref:
        print(f"# {label(osis)} {span(lo, hi)}, English numbering"
              + (" (Hebrew numbering noted where it differs)" if kind == "hebrew" else "")
              + ". Transliteration only; [lemma id gloss; parsing].")
        whole = lo == (1, 1) and hi == (999, VERSE_MAX)
        if a.find and whole:
            return 0 if list_hits(b, kind, [osis], a.find, a.cap) else 1
        fn = read_hebrew if kind == "hebrew" else read_greek
        return 0 if fn(b, osis, lo, hi, a.find) else 1
    books = [o for o, *_ in BOOKS if INFO[o][2] == want]
    return 0 if list_hits(b, kind, books, a.find, a.cap) else 1


def hebrew_main(argv=None):
    return main("hebrew", argv)


def greek_main(argv=None):
    return main("greek", argv)


if __name__ == "__main__":
    sys.exit(hebrew_main())

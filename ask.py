#!/usr/bin/env python3
"""Ask the Open AGI talks a question and get the moment someone answered it.

    python3 ask.py "how do you stop an agent from draining a wallet"
    python3 ask.py "prediction markets" --speaker vitalik
    python3 ask.py --read=BO31YoJyZS0:50
    python3 ask.py --list speakers

Python 3.8+, no packages to install, works offline.
"""
import argparse
import collections
import json
import math
import re
import sys
import textwrap
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parent
STOP = set("""a about all am an and any are as at be been being but by can could did do does doing dont for from get
give got had has have having he her him his how i if in into is it its just like may me might more most my no not of on or
our out over people person please said say says she should so some speaker speakers talk talked talking talks tell than that
the their them then there these they think this those to up us use used using very was we were what when where which who
whom why will with would you your anyone someone something thing things""".split())


def fold(text):
    text = unicodedata.normalize("NFKD", text.lower().replace("'", "").replace("’", ""))
    return unicodedata.normalize("NFC", "".join(c for c in text if not unicodedata.combining(c)))


def words(text):
    out = []
    for w in re.findall(r"[^\W_]+", fold(text)):
        if re.search(r"[\u3400-\u9fff]", w) and len(w) > 2:  # Chinese has no spaces, so index pairs
            out += [w[i:i + 2] for i in range(len(w) - 1)]
        else:
            out.append(w)
    return out


def stem(w):
    for end in ("ization", "isation", "ations", "ation", "ities", "ity", "izing", "ized", "ize", "ics", "ing", "ies", "ers", "er",
                "ed", "es", "ly", "s", "e", "y"):
        if w.endswith(end) and len(w) - len(end) >= 4:
            return w[:-len(end)]
    return w[:-1] if len(w) > 3 and w.endswith("s") and not w.endswith("ss") else w


def terms(text):
    return [stem(w) for w in words(text) if w not in STOP]


def clock(t):
    return f"{t // 3600}:{t % 3600 // 60:02}:{t % 60:02}" if t >= 3600 else f"{t // 60}:{t % 60:02}"


def url(p):
    t = max(0, p["t"] - 3) if p.get("about") else p["t"]  # start a little early when the time is estimated
    return f"https://www.youtube.com/watch?v={p['v']}" + (f"&t={t}s" if t else "")


def solo(talk):
    """The speaker's name when only one person is listed, otherwise None."""
    return talk["people"][0]["name"] if len(talk["people"]) == 1 and not talk["others"] and not talk["stream"] else None


def rows(name):
    with open(ROOT / "data" / name, encoding="utf-8") as f:
        return [json.loads(line) for line in f]


class Archive:
    def __init__(self):
        self.talks = {t["id"]: t for t in rows("talks.jsonl")}
        self.passages = rows("passages.jsonl")
        self.speakers = rows("speakers.jsonl")
        self.topics = rows("topics.jsonl")
        self.glossary = json.loads((ROOT / "curated/glossary.json").read_text(encoding="utf-8"))

    def find_speaker(self, name):
        """Match a full name, or part of one if only one person fits."""
        want = fold(name).strip()
        exact = [s for s in self.speakers if fold(s["name"]) == want]
        return exact or [s for s in self.speakers if set(words(want)) and set(words(want)) <= set(words(s["name"]))]

    def named_in(self, query):
        """A speaker whose full name, or unmistakable single name, is in the question."""
        text = f" {' '.join(words(query))} "
        for s in self.speakers:
            parts = words(s["name"])
            if len(parts) > 1 and f" {' '.join(parts)} " in text:
                return s
        for w in re.findall(r"[^\W\d_]+", query)[1:]:
            if w[0].isupper() and len(w) >= 5:
                found = self.find_speaker(w)
                if len(found) == 1 and self.rare(w):
                    return found[0]
        return None

    def rare(self, word):
        pattern = re.compile(rf"\b{re.escape(word)}\b", re.I)
        return sum(bool(pattern.search(p["x"])) for p in self.passages) < 40

    def search(self, query, limit=5, videos=None, topic=None, copies=False, per_talk=2):
        """Rank passages with BM25. Returns [(coverage, passage)]."""
        wanted = {w: 2.0 if w.isdigit() else 1.0 for w in terms(query)}  # a year or number is usually the point
        if not wanted:
            return []
        asked = len(wanted)
        text = f" {' '.join(words(query))} "
        groups = {w: {w} for w in wanted}
        for _, _, aliases in self.glossary:  # "TEE" also finds "trusted execution environment"
            forms = [words(a) for a in aliases]
            hit = next((f for f in forms if f" {' '.join(f)} " in text), None)
            if hit:
                for form in forms:
                    if len(form) == 1:
                        wanted.setdefault(stem(form[0]), .8)
                        for h in hit:
                            groups.get(stem(h), set()).add(stem(form[0]))
        docs, df, total = [], collections.Counter(), 0
        for p in self.passages:
            if p.get("copy") and not copies:
                continue
            tf = collections.Counter(stem(w) for w in words(p["x"]))
            n = sum(tf.values())
            total += n
            df.update(w for w in wanted if w in tf)
            if (videos is None or p["v"] in videos) and (topic is None or topic in p.get("k", [])):
                docs.append((p, tf, n))
        count = max(1, len(self.passages))
        average = total / count or 1
        phrase = " ".join(words(query))
        scored = []
        for p, tf, n in docs:
            score = 0
            for w, weight in wanted.items():
                if tf[w]:
                    idf = math.log(1 + (count - df[w] + .5) / (df[w] + .5))
                    score += weight * idf * tf[w] * 2.2 / (tf[w] + 1.2 * (.4 + .6 * n / average))
            if not score:
                continue
            cover = sum(any(tf[x] for x in g) for g in groups.values()) / asked
            title = set(terms(self.talks[p["v"]]["title"]))
            score *= (.25 + cover) * (1 + .25 * len(title & set(groups)) / asked)
            if asked > 1 and phrase in " ".join(words(p["x"])):
                score *= 1.5
            scored.append((score, cover, p))
        scored.sort(key=lambda s: -s[0])
        out, used = [], collections.Counter()
        for _, cover, p in scored:
            if used[p["v"]] < per_talk:
                used[p["v"]] += 1
                out.append((cover, p))
                if len(out) == limit:
                    break
        return out

    def around(self, pid, before=2, after=3):
        i = next((i for i, p in enumerate(self.passages) if p["id"] == pid), None)
        if i is None:
            return []
        video = self.passages[i]["v"]
        return [p for p in self.passages[max(0, i - before):i + after + 1] if p["v"] == video]

    def record(self, p):
        t = self.talks[p["v"]]
        return {"id": p["id"], "text": p["x"], "who": t["who"], "speaker": solo(t), "talk": t["title"], "event": t["event"],
                "published": t["published"], "time": clock(p["t"]), "time_is_estimate": bool(p.get("about")),
                "url": url(p), "page": t["page"]}


def show(r, width=88):
    print(textwrap.fill(f"“{r['text']}”", width, initial_indent="  ", subsequent_indent="  "))
    print(f"  {r['who']}\n  {r['talk']}, {'around ' if r['time_is_estimate'] else ''}{r['time']} · {r['event']}\n  {r['url']}")
    print(f"  Read more: python3 ask.py --read={r['id']}\n")


def main(argv=None):
    ap = argparse.ArgumentParser(description="Ask the Open AGI talks a question.", epilog="Example: python3 ask.py \"who pays for open source AI\"")
    ap.add_argument("question", nargs="*")
    ap.add_argument("-n", type=int, default=5, metavar="N", help="how many answers (default 5)")
    ap.add_argument("--speaker", metavar="NAME", help="only talks this person took part in")
    ap.add_argument("--topic", help="only passages on this topic")
    ap.add_argument("--year", type=int, help="only videos published in this year")
    ap.add_argument("--copies", action="store_true", help="also search the full-day streams' copies of talks")
    ap.add_argument("--read", metavar="ID", help="read what came before and after a result")
    ap.add_argument("--list", choices=["speakers", "topics", "talks"], help="list what is in the archive")
    ap.add_argument("--json", action="store_true", help="print JSON, for scripts and agents")
    a = ap.parse_args(argv)
    if a.n < 1:
        ap.error("-n must be 1 or more")
    archive = Archive()

    if a.list:
        if a.json:
            print(json.dumps({"speakers": archive.speakers, "topics": archive.topics,
                              "talks": list(archive.talks.values())}[a.list], ensure_ascii=False, indent=1))
        elif a.list == "talks":
            for t in archive.talks.values():
                print(f"{t['published']}  {t['title']}")
        else:
            for x in getattr(archive, a.list):
                print(x["name"] + (f" ({', '.join(x['orgs'])})" if x.get("orgs") else ""))
        return 0

    if a.read:
        found = archive.around(a.read)
        if not found:
            print(f"No passage called {a.read}. Copy the ID from a search result.", file=sys.stderr)
            return 1
        if a.json:
            print(json.dumps([archive.record(p) for p in found], ensure_ascii=False, indent=1))
            return 0
        t = archive.talks[found[0]["v"]]
        print(f"{t['title']}\n{t['who']}\n")
        for p in found:
            print(textwrap.fill(p["x"], 88, initial_indent=f"{'>' if p['id'] == a.read else ' '} {clock(p['t'])}  ", subsequent_indent="    "))
        print(f"\n{url(found[0])}")
        return 0

    question = " ".join(a.question).strip()
    if not question:
        ap.print_help()
        return 2
    videos, topic = None, None
    person = None
    if a.speaker:
        found = archive.find_speaker(a.speaker)
        if len(found) != 1:
            print(f"{'Several speakers match' if found else 'No speaker called'} {a.speaker!r}"
                  + (": " + ", ".join(s["name"] for s in found) if found else ". Try --list speakers."), file=sys.stderr)
            return 1
        person = found[0]
    else:
        person = archive.named_in(question)
        if person:
            question = " ".join(w for w in re.findall(r"\S+", question) if not set(words(w)) & set(words(person["name"]))) or question
            print(f"Searching talks with {person['name']}.\n", file=sys.stderr)
    if person:
        videos = set(person["talks"])
    if a.year:
        year = {v for v, t in archive.talks.items() if t["published"].startswith(str(a.year))}
        videos = year if videos is None else videos & year
    if a.topic:
        found = [i for i, t in enumerate(archive.topics) if fold(a.topic) in fold(t["name"])]
        if not found:
            print(f"No topic called {a.topic!r}. Try --list topics.", file=sys.stderr)
            return 1
        topic = found[0]

    hits = archive.search(question, a.n, videos, topic, a.copies, per_talk=a.n if videos and len(videos) < 4 else 2)
    if a.json:
        print(json.dumps([{**archive.record(p), "words_matched": round(c, 2)} for c, p in hits], ensure_ascii=False, indent=1))
        return 0 if hits else 1
    if not hits:
        print("Nobody in the archive covers that. Try other words, or --list topics.")
        return 1
    if hits[0][0] <= .5:
        print("Only loose matches. Try fewer or different words.\n")
    print()
    for _, p in hits:
        show(archive.record(p))
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except BrokenPipeError:
        sys.exit(0)

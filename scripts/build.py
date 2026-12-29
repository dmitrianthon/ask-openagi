#!/usr/bin/env python3
"""Rebuild data/, wiki/ and the glossary in README.md from transcripts/ and curated/.

    python3 scripts/build.py

Standard library only.
"""
import collections
import json
import re
import shutil
import sys
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CHUNK = 80          # words per passage, about 30 seconds of speech
STREAM = 7200       # videos longer than two hours are full-day streams
SHORT = 180         # clips under three minutes are often cut from longer videos

EVENTS = [  # first match wins: published from, published to, title pattern, event
    ("2024-02", "2024-05", "", "Decentralized AGI Summit, ETHDenver 2024"),
    ("2024-09-11", "2024-09-12", "", "Open AGI Symposium, Columbia University 2024"),
    ("2024-09-27", "2024-09-28", "TEEs Enforce", "Open AGI Symposium, Columbia University 2024"),
    ("2024-07", "2024-11", "", "Open AGI Summit, Brussels 2024"),
    ("2024-11", "2025-01", "", "Open AGI Summit, Devcon Bangkok 2024"),
    ("2025-02", "2025-05", "", "Open AGI Summit, ETHDenver 2025"),
    ("2025-06", "2025-08", "", "Open AGI Summit, EthCC 2025"),
    ("2025-08", "2025-09", "", "Open AGI Symposium, UC Berkeley 2025"),
    ("2025-11", "2025-12", "", "Open AGI Summit, Devconnect 2025"),
    ("2026-02", "2026-04", "Sentient Salon", "Sentient Salon, Hong Kong 2026"),
    ("2026-03", "2026-04", "Open AGI Summit|Smart Accounts|Trust is the New|Jeopardy|Salman", "Open AGI Summit, ETHDenver 2026"),
    ("2026-03", "2026-12", "Arena|OfficeQA|Builders of Open|SF|San Francisco", "Sentient Arena 2026"),
]


def slug(text):
    text = unicodedata.normalize("NFKD", text)
    text = "".join(c for c in text if not unicodedata.combining(c)).lower()
    return re.sub(r"[\W_]+", "-", unicodedata.normalize("NFC", text)).strip("-")


def words(text):
    return re.findall(r"[^\W_]+", text.lower().replace("'", "").replace("’", ""))


def clock(t):
    return f"{t // 3600}:{t % 3600 // 60:02}:{t % 60:02}" if t >= 3600 else f"{t // 60}:{t % 60:02}"


def link(video, t=0):
    return f"https://www.youtube.com/watch?v={video}" + (f"&t={int(t)}s" if t else "")


def cell(text):
    """Make text safe inside a Markdown table or link label."""
    return text.replace("|", "\\|").replace("[", "\\[").replace("]", "\\]").replace("<", "&lt;")


def load(name):
    return json.loads((ROOT / "curated" / name).read_text(encoding="utf-8"))


def fixer(rules):
    rules = [(re.compile(rf"(?<!\w){re.escape(a)}(?!\w)", re.I), b) for a, b in rules.items()]

    def fix(text):
        for pattern, good in rules:
            text = pattern.sub(good, text)
        return text
    return fix


def read_lineups(text):
    """Parse 'video|Name (Company); mod Name (Company) +others' lines."""
    out = {}
    for line in text.splitlines():
        if not line.strip() or line.startswith("#"):
            continue
        video, rest = line.split("|", 1)
        rest, _, extra = rest.partition(" +")
        people = []
        for part in rest.split(";"):
            m = re.match(r"^(mod )?(.+?)(?: \((.+)\))?$", part.strip())
            people.append({"name": m[2], "org": m[3] or "", "role": "moderator" if m[1] else "speaker"})
        out[video] = {"people": people, "others": extra.strip()}
    return out


def split_block(text, start, end):
    """Cut one caption block into short passages. Returns [(time, estimated, text)]."""
    tokens = text.split()
    out, i = [], 0
    while i < len(tokens):
        j = min(i + CHUNK, len(tokens))
        if len(tokens) - j < CHUNK // 3:
            j = len(tokens)
        else:
            for k in range(j, max(i + CHUNK // 2, j - 30), -1):
                if tokens[k - 1][-1] in ".?!":
                    j = k
                    break
        t = start + (end - start) * i / len(tokens)
        out.append((int(t), i > 0, " ".join(tokens[i:j])))
        i = j
    return out


def read_transcript(path, fix):
    raw = path.read_text(encoding="utf-8")
    head, _, body = raw.partition("--- Transcript")

    def field(key):
        m = re.search(rf"^{key}:\s*(.*)$", head, re.M)
        return m[1].strip() if m else ""
    h, m, s = (int(x) for x in field("Duration").split(":"))
    about = re.search(r"--- Description -*\n(.*)", head, re.S)
    about = " ".join(re.split(r"\n\s*\n", about[1].strip())[0].split()) if about else ""
    talk = {
        "id": re.search(r"v=([\w-]{11})", field("URL"))[1], "title": " ".join(field("Title").split()),
        "published": field("Published"), "seconds": h * 3600 + m * 60 + s,
        "about": about, "captions": field("Source"), "file": unicodedata.normalize("NFC", path.name),  # macOS and Linux store accents differently
    }
    blocks = [(int(a) * 3600 + int(b) * 60 + int(c), mark.strip(), " ".join(text.split()))
              for a, b, c, mark, text in re.findall(
                  r"^\[(\d\d):(\d\d):(\d\d)\]([^\n]*)\n(.*?)(?=^\[\d\d:\d\d:\d\d\]|\Z)", body, re.S | re.M)]
    passages = []
    for i, (t, mark, text) in enumerate(blocks):
        end = blocks[i + 1][0] if i + 1 < len(blocks) else max(talk["seconds"], t)
        end = min(end, t + len(text.split()))  # nobody speaks slower than a word a second
        for n, (at, estimated, chunk) in enumerate(split_block(fix(text), t, end)):
            passages.append({"v": talk["id"], "t": at, "about": estimated,
                             "x": ("» " if mark and n == 0 else "") + chunk})
    talk["words"] = sum(len(p["x"].split()) for p in passages)
    talk["event"] = next((e for a, b, pat, e in EVENTS
                          if a <= talk["published"] < b and re.search(pat, talk["title"])), "Open AGI channel")
    talk["stream"] = talk["seconds"] > STREAM and talk["words"] > 10000
    return talk, passages


def grams(text, n=4):
    w = words(text)
    return {tuple(w[i:i + n]) for i in range(len(w) - n + 1)}


def best_match(counts):
    """The most common key and its count. Ties go to the first ID, so every build gives the same result."""
    return min(counts.items(), key=lambda kv: (-kv[1], kv[0]), default=(None, 0))


def link_copies(talks, by_talk):
    """Find speech that appears twice: talks inside full-day streams, and shorts cut from long videos."""
    index = collections.defaultdict(set)
    clips = [t for t in talks if not t["stream"] and t["words"] >= 40]
    for t in clips:
        for p in by_talk[t["id"]]:
            for g in grams(p["x"]):
                index[g].add(t["id"])
    for t in talks:
        ps = by_talk[t["id"]]
        if t["stream"]:
            for p in ps:
                g = grams(p["x"])
                c = collections.Counter(v for x in g for v in index.get(x, ()))
                source, shared = best_match(c)
                if shared >= max(4, .25 * len(g)):
                    p["copy"] = source
            for a, b, c in zip(ps, ps[1:], ps[2:]):  # fill single gaps
                if "copy" not in b and a.get("copy") and a.get("copy") == c.get("copy"):
                    b["copy"] = a["copy"]
        elif t["seconds"] <= SHORT and t["words"] >= 20:
            g = set().union(*(grams(p["x"]) for p in ps))
            longer = {x["id"] for x in clips if x["seconds"] > 2 * t["seconds"] and x["seconds"] > SHORT}
            c = collections.Counter(v for x in g for v in index.get(x, ()) if v in longer)
            source, shared = best_match(c)
            if source and shared >= .4 * len(g):
                t["from"] = source
                for p in ps:
                    p["copy"] = t["from"]


def who(talk):
    """How to credit a line from this talk without guessing."""
    names = [p["name"] for p in talk["people"]]
    if talk["stream"]:
        return "Full-day stream, speaker not identified"
    if not names:
        return "Speaker not identified"
    if len(names) == 1 and not talk["others"]:
        return names[0]
    if talk["others"] == "interviewer":
        return f"Interview with {names[0]}"
    label = "Panel" if len(names) > 2 or talk["others"] else "Conversation"
    return f"{label}: {', '.join(names)}{' and others' if talk['others'] else ''}. Speaker not identified"


def replace_between(text, name, new):
    pattern = re.compile(rf"(<!-- {name} -->).*?(<!-- /{name} -->)", re.S)
    if not pattern.search(text):
        raise SystemExit(f"error: README.md is missing the {name} markers")
    return pattern.sub(lambda m: f"{m[1]}\n{new.strip()}\n{m[2]}", text)


def main():
    fix = fixer(load("fixes.json"))
    lineups = read_lineups((ROOT / "curated/lineups.txt").read_text(encoding="utf-8"))
    talks, by_talk = [], {}
    for path in sorted((ROOT / "transcripts").glob("*.txt"), key=lambda p: unicodedata.normalize("NFC", p.name)):
        talk, passages = read_transcript(path, fix)
        talk.update(lineups.get(talk["id"], {"people": [], "others": ""}))
        talks.append(talk)
        by_talk[talk["id"]] = passages
    T = {t["id"]: t for t in talks}
    unknown = set(lineups) - set(T)
    if unknown:
        raise SystemExit(f"error: lineups.txt names videos with no transcript: {sorted(unknown)}")
    link_copies(talks, by_talk)

    def original(v, t):
        """If this moment of a full-day stream also exists as its own video, point there instead."""
        if not T[v]["stream"]:
            return v, t
        near = min(by_talk[v], key=lambda p: abs(p["t"] - t))
        if "copy" not in near:
            return v, t
        g = grams(near["x"])
        best = max(by_talk[near["copy"]], key=lambda p: len(g & grams(p["x"])))
        return (best["v"], best["t"]) if len(g & grams(best["x"])) >= 4 else (v, t)
    for t in talks:
        if t.get("from") and not t["people"] and T[t["from"]]["people"]:
            t["people"], t["others"] = T[t["from"]]["people"], T[t["from"]]["others"]
        t["who"] = who(t)
        t["page"] = f"wiki/talks/{slug(t['published'] + ' ' + t['title'])[:80].strip('-')}-{t['id'].lower()}.md"

    topics = [{"name": n, "about": a, "re": re.compile(rf"(?<!\w)(?:{p})(?!\w)", re.I), "page": f"wiki/topics/{slug(n)}.md"}
              for n, a, p in load("topics.json")]
    passages = []
    for t in talks:
        for i, p in enumerate(by_talk[t["id"]]):
            p["id"] = f"{t['id']}:{i}"
            p["k"] = [k for k, topic in enumerate(topics) if topic["re"].search(p["x"])]
            passages.append(p)
    unique = [p for p in passages if "copy" not in p]

    # Highlights: one entry per line, linked to the clip when a stream and a clip both have it.
    highlights = [json.loads(x) for x in (ROOT / "curated/highlights.jsonl").read_text(encoding="utf-8").splitlines()]
    for h in highlights:
        h["v"], h["t"] = original(h["v"], h["t"])
        h["k"] = [k for k, topic in enumerate(topics) if topic["re"].search(h["q"])]

    people = {}
    for t in talks:
        if t.get("from"):
            continue
        for p in t["people"]:
            e = people.setdefault(p["name"], {"name": p["name"], "orgs": [], "talks": []})
            if p["org"] and p["org"] not in e["orgs"]:
                e["orgs"].append(p["org"])
            e["talks"].append((t, p["role"]))
    for e in people.values():
        e["page"] = f"wiki/speakers/{slug(e['name'])}.md"

    def quotes(items, limit=None, base="../../"):
        out = []
        for h in items[:limit]:
            t = T[h["v"]]
            note = " *Contains a claim to check.*" if h.get("check") else ""
            out.append(f"> {cell(h['q'])}\n>\n> {cell(t['who'])}. [{cell(t['title'])}]({base}{t['page']}), "
                       f"[{clock(h['t'])}]({link(h['v'], h['t'])}){note}\n")
        return "\n".join(out)

    # Wiki pages
    wiki = ROOT / "wiki"
    shutil.rmtree(wiki, ignore_errors=True)
    for d in ("talks", "speakers", "topics"):
        (wiki / d).mkdir(parents=True)

    def write(page, text):
        (ROOT / page).write_text(text.rstrip() + "\n", encoding="utf-8")

    for t in talks:
        ps = by_talk[t["id"]]
        lines = [f"# {cell(t['title'])}", "", f"[Watch on YouTube]({link(t['id'])}) · {t['event']} · "
                 f"published {t['published']} · {clock(t['seconds'])}", ""]
        if t["people"]:
            for p in t["people"]:
                name = f"[{p['name']}](../speakers/{slug(p['name'])}.md)" if p["name"] in people else p["name"]
                lines.append(f"- {name}" + (f", {p['org']}" if p["org"] else "") + (" (moderator)" if p["role"] == "moderator" else ""))
            if t["others"]:
                lines.append("- Others not named in the video description")
            lines.append("")
        if t["about"]:
            lines += [cell(t["about"]), ""]
        if t.get("from"):
            lines += [f"This is a short cut from [{cell(T[t['from']]['title'])}]({Path(T[t['from']]['page']).name}).", ""]
        mine = [h for h in highlights if h["v"] == t["id"] and not h.get("swearing")]
        if mine:
            lines += ["## Highlights", "", "Lightly cleaned up from the captions.", "", quotes(mine, 12), ""]
        if t["stream"]:
            seen = []
            for p in ps:
                if p.get("copy") and p["copy"] not in [c for c, _ in seen]:
                    seen.append((p["copy"], p["t"]))
            seen = [(c, at) for c, at in seen if sum(p.get("copy") == c for p in ps) >= 4 or T[c]["words"] < 400]
            lines += ["## Talks in this stream", "", "| Starts around | Talk |", "|---|---|"]
            lines += [f"| [{clock(at)}]({link(t['id'], at)}) | [{cell(T[c]['title'])}]({Path(T[c]['page']).name}) |" for c, at in seen]
            lines += ["", "## Transcript of everything else", ""]
            ps = [p for p in ps if "copy" not in p]
        else:
            lines += ["## Transcript", "", "From captions, so names and terms can be wrong. **»** marks a new speaker where the captions show one.", ""]
        if not ps:
            lines.append("No speech in the captions.")
        for p in ps:
            lines += [f"[{'~' if p['about'] else ''}{clock(p['t'])}]({link(p['v'], p['t'])}) {cell(p['x'])}", ""]
        write(t["page"], "\n".join(lines))

    for k, topic in enumerate(topics):
        hits = collections.Counter(p["v"] for p in unique if k in p["k"])
        topic["moments"], topic["talks"] = sum(hits.values()), len(hits)
        best = sorted((h for h in highlights if k in h["k"] and not h.get("swearing")), key=lambda h: (bool(h.get("check")), -h["rank"]))
        spread, used = [], collections.Counter()
        for h in best:
            if used[h["v"]] < 2:
                spread.append(h)
                used[h["v"]] += 1
        lines = [f"# {topic['name']}", "", topic["about"], "", f"{topic['moments']:,} moments in {topic['talks']} videos.", "",
                 "## Where it comes up most", "", "| Talk | Event | Moments |", "|---|---|---|"]
        lines += [f"| [{cell(T[v]['title'])}](../talks/{Path(T[v]['page']).name}) | {T[v]['event']} | {n} |" for v, n in hits.most_common(20)]
        if spread:
            lines += ["", "## What people said", "", "Lightly cleaned up from the captions.", "", quotes(spread, 25)]
        write(topic["page"], "\n".join(lines))

    for e in people.values():
        lines = [f"# {e['name']}", "", " · ".join(e["orgs"]), "", "Companies are as listed at each event, so they may be out of date.", "",
                 "| Talk | Event | Role |", "|---|---|---|"]
        lines += [f"| [{cell(t['title'])}](../talks/{Path(t['page']).name}) | {t['event']} | {r} |" for t, r in e["talks"]]
        mine = [h for h in highlights if T[h["v"]]["who"] == e["name"] and not h.get("swearing")]
        if mine:
            lines += ["", "## Lines from solo talks", "",
                      "Lightly cleaned up. A host or audience member may be speaking in introductions and Q&A.", "", quotes(mine, 20)]
        write(e["page"], "\n".join(lines))

    lines = ["# Predictions", "", "Predictions from the talks that came with a date, soonest first. Wording is ours, so open the link to hear the original.", "",
             "Nobody has marked these right or wrong yet. To score one, open a pull request on `curated/predictions.json` with your evidence.", "",
             "| Due by | Prediction | Who | Said | Listen |", "|---|---|---|---|---|"]
    for v, t, text, said, due, note in sorted(load("predictions.json"), key=lambda p: p[4]):
        if min(abs(p["t"] - t) for p in by_talk[v]) > 60:
            raise SystemExit(f"error: no speech near {v} at {t}s")
        v, t = original(v, t)
        lines.append(f"| {due} | {cell(text)}{' (' + note + ')' if note else ''} | {cell(T[v]['who'])} | {said} | "
                     f"[{clock(t)}]({link(v, t)}) |")
    write("wiki/predictions.md", "\n".join(lines))

    lines = ["# All videos", "", "| Date | Video | Event | Length |", "|---|---|---|---|"]
    lines += [f"| {t['published']} | [{cell(t['title'])}](talks/{Path(t['page']).name}) | {t['event']} | {clock(t['seconds'])} |"
              for t in sorted(talks, key=lambda t: t["published"], reverse=True)]
    write("wiki/videos.md", "\n".join(lines))

    # Data files for ask.py
    data = ROOT / "data"
    data.mkdir(exist_ok=True)

    def dump(name, rows):
        (data / name).write_text("".join(json.dumps(r, ensure_ascii=False, separators=(",", ":")) + "\n" for r in rows), encoding="utf-8")
    dump("talks.jsonl", talks)
    dump("passages.jsonl", [{k: v for k, v in p.items() if v or k in ("t",)} for p in passages])
    dump("speakers.jsonl", [{"name": e["name"], "orgs": e["orgs"], "talks": [t["id"] for t, _ in e["talks"]], "page": e["page"]}
                            for e in sorted(people.values(), key=lambda e: slug(e["name"]))])
    dump("topics.jsonl", [{k: t[k] for k in ("name", "about", "page", "moments", "talks")} for t in topics])

    # README sections
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    table = ["| Topic | What it covers | Moments |", "|---|---|---|"]
    table += [f"| [{t['name']}]({t['page']}) | {t['about']} | {t['moments']:,} |" for t in topics]
    readme = replace_between(readme, "topics", "\n".join(table))

    table = ["| Term | Meaning | Videos |", "|---|---|---|"]
    corpus = collections.defaultdict(list)
    for p in passages:
        if "copy" in p and T[p["v"]]["stream"]:
            continue  # already counted in its own video
        corpus[p["v"]].append(" ".join(words(p["x"])))
    corpus = {v: f" {' '.join(x)} " for v, x in corpus.items()}
    titles = {t["id"]: f" {' '.join(words(t['title']))} " for t in talks}
    for term, meaning, aliases in load("glossary.json"):
        forms = [f" {' '.join(words(a))} " for a in aliases]
        n = sum(any(f in x or f in titles[v] for f in forms) for v, x in corpus.items())
        if not n:
            print(f"warning: glossary term never spoken: {term}", file=sys.stderr)
            continue
        table.append(f"| **{term}** | {meaning} | {n} |")
    readme = replace_between(readme, "terms", "\n".join(table))

    letters = collections.defaultdict(list)
    for e in sorted(people.values(), key=lambda e: slug(e["name"])):
        first = slug(e["name"])[0].upper()
        letters[first if first.isascii() else "Other"].append(
            f"[{e['name']}]({e['page']})" + (f" ({', '.join(e['orgs'])})" if e["orgs"] else ""))
    table = ["| | |", "|---|---|"] + [f"| **{a}** | {' · '.join(x)} |" for a, x in letters.items()]
    readme = replace_between(readme, "speakers", "\n".join(table))
    hours = sum(t["seconds"] for t in talks) / 3600
    readme = replace_between(readme, "stats", f"**{len(talks)} videos · {hours:.0f} hours · {len(people)} named speakers · "
                             f"{len({t['event'] for t in talks} - {'Open AGI channel', 'Sentient Arena 2026'})} events · 2024 to 2026**")
    (ROOT / "README.md").write_text(readme, encoding="utf-8")
    print(f"{len(talks)} videos, {len(passages)} passages ({len(passages) - len(unique)} are copies), "
          f"{len(people)} speakers, {len(topics)} topics")


if __name__ == "__main__":
    main()

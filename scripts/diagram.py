#!/usr/bin/env python3
"""Draw docs/workflow.svg. Needs Lucide icons: python3 scripts/diagram.py path/to/lucide-static/icons"""
import html
import re
import sys
from pathlib import Path

ICONS = Path(sys.argv[1])
W, H = 2016, 1500
X0, PITCH, BW, BH = 125, 313, 248, 94
INK, GREY = "#111", "#d9d9d9"
o = []


def cx(c):
    return X0 + c * PITCH + BW / 2


def text(x, y, s, size=15, weight=400, fill="#444", anchor="start", family=""):
    o.append(f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" fill="{fill}" text-anchor="{anchor}"{family}>{html.escape(s)}</text>')


def icon(name, x, y, color, size=22):
    body = re.search(r"<svg[^>]*>(.*)</svg>", (ICONS / f"{name}.svg").read_text(), re.S)[1]
    o.append(f'<g transform="translate({x} {y}) scale({size / 24})" fill="none" stroke="{color}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">{body}</g>')


def box(c, y, kind, ic, title, a, b, tool=False):
    x = X0 + c * PITCH
    fill, ink, sub = {"you": (INK, "#fff", "#ddd"), "step": ("#fff", INK, "#444"), "file": (GREY, INK, "#333")}[kind]
    o.append(f'<rect x="{x}" y="{y}" width="{BW}" height="{BH}" rx="9" fill="{fill}" stroke="{INK}" stroke-width="2"/>')
    icon(ic, x + 18, y + 36, ink)
    text(x + 53, y + 33, title, 15.5, 700, ink, family=' font-family="DejaVu Sans Mono, monospace"' if kind == "file" else "")
    text(x + 53, y + 53, a, 14.5, 400, sub)
    text(x + 53, y + 72, b, 14.5, 400, sub)
    if tool:
        badge(x + BW - 5, y + 1)


def badge(x, y):
    o.append(f'<circle cx="{x}" cy="{y}" r="15" fill="{INK}" stroke="#fff" stroke-width="3"/>')
    icon("terminal", x - 7, y - 7, "#fff", 14)


def diamond(c, y, a, b=""):
    x, m = cx(c), y + BH / 2
    o.append(f'<path d="M{x - 102} {m}L{x} {m - 66}L{x + 102} {m}L{x} {m + 66}Z" fill="#fff" stroke="{INK}" stroke-width="2.6" stroke-linejoin="round"/>')
    if b:
        text(x, m - 4, a, 15.5, 700, INK, "middle")
        text(x, m + 16, b, 15.5, 700, INK, "middle")
    else:
        text(x, m + 6, a, 15.5, 700, INK, "middle")


def line(*pts, label=None):
    o.append(f'<path d="M{" L".join(f"{x} {y}" for x, y in pts)}" fill="none" stroke="{INK}" stroke-width="2" marker-end="url(#a)"/>')
    if label:
        text(label[1], label[2], label[0], 15, 700, INK, "middle")


def right(c, y, frm="box", to="box", label=None):
    m = y + BH / 2
    a = cx(c) + (102 if frm == "d" else BW / 2)
    b = cx(c + 1) - (102 if to == "d" else BW / 2) - 2
    line((a, m), (b, m), label=label and (label, (a + b) / 2, m - 10))


def panel(y, title):
    o.append(f'<rect x="45" y="{y}" width="1926" height="334" rx="16" fill="none" stroke="#ddd" stroke-width="2"/>')
    text(125, y + 26, title, 14, 700)


text(W / 2, 98, "Ask OpenAGI workflow", 52, 800, INK, "middle", ' letter-spacing="-1.5"')
text(W / 2, 140, "How you or your AI agent get from a question to a quote with proof", 21, 400, "#444", "middle")

# 1
panel(182, "1 ASK")
t, b = 227, 391
box(0, t, "you", "download", "Get the repo", "Clone it once. No API", "key, nothing to install")
line((cx(0), t + BH), (cx(0), b - 2))
box(0, b, "you", "message-square", "Ask in plain words", "“What did they say about", "agents with wallets?”")
right(0, b, to="d")
diamond(1, b, "Who runs", "the search?")
line((cx(1), b - 19), (cx(1), t + BH + 2), label=("You", cx(1) + 26, t + BH + 38))
box(1, t, "you", "terminal", "Use the terminal", "Type python3 ask.py", "and your question")
right(1, b, frm="d", label="Agent")
box(2, b, "step", "bot", "Open the skill", "In Claude Code, Cursor", "or Codex")
right(2, b)
box(3, b, "file", "file-text", "SKILL.md", "How to search, read", "and cite")
right(3, b)
box(4, b, "step", "search", "Pick search words", "Short phrases a speaker", "would have said")
right(4, b)
box(5, b, "step", "list-tree", "Narrow it down", "By speaker, topic", "or year")
line((cx(1) + BW / 2, t + BH / 2), (cx(5), t + BH / 2), (cx(5), b - 2))

# 2
panel(564, "2 FIND THE MOMENT")
line((cx(5), b + BH), (cx(5), 540), (93, 540), (93, 773 + BH / 2), (X0 - 2, 773 + BH / 2))
t, b = 609, 773
box(0, b, "step", "search", "Run the search", "Ranks every passage", "in about a second", tool=True)
right(0, b, to="d")
diamond(1, b, "Good match?")
line((cx(1), b - 19), (cx(1), t + BH + 2), label=("No", cx(1) + 24, t + BH + 38))
box(1, t, "step", "shuffle", "Try other words", "A synonym, a broader", "word or a topic page")
line((cx(1) - BW / 2, t + BH / 2), (cx(0), t + BH / 2), (cx(0), b - 2), label=("Search again", cx(0) + 58, t + BH / 2 - 14))
right(1, b, frm="d", label="Yes")
box(2, t, "file", "database", "passages.jsonl", "109 hours of talks in", "30-second pieces")
line((cx(2), t + BH), (cx(2), b - 2))
box(2, b, "step", "book-open", "Read around it", "What came before", "and after", tool=True)
right(2, b, to="d")
diamond(3, b, "One person", "on stage?")
line((cx(3), b - 19), (cx(3), t + BH + 2), label=("No", cx(3) + 24, t + BH + 38))
box(3, t, "step", "users", "List the panel", "Say the speaker isn’t", "identified. Never guess")
right(3, b, frm="d", label="Yes")
box(4, b, "step", "user", "Name the speaker", "Unless it sounds like a", "host or audience question")
right(4, b)
box(5, b, "step", "link", "Keep the link", "It opens the video at", "that moment")
line((cx(3) + BW / 2, t + BH / 2), (cx(5), t + BH / 2), (cx(5), b - 2))

# 3
panel(946, "3 ANSWER WITH PROOF")
line((cx(5), b + BH), (cx(5), 922), (93, 922), (93, 1155 + BH / 2), (X0 - 2, 1155 + BH / 2))
t, b = 991, 1155
box(0, b, "step", "quote", "Write the answer", "Short and plain, with", "the quotes behind it")
right(0, b)
box(1, b, "you", "video", "Play the moment", "Check the words and who", "said them before posting")
right(1, b, to="d")
diamond(2, b, "Is the", "quote right?")
line((cx(2), b - 19), (cx(2), t + BH + 2), label=("No", cx(2) + 24, t + BH + 38))
box(2, t, "you", "git-pull-request", "Fix the record", "Correct the words or", "add the speaker’s name")
line((cx(2) - BW / 2, t + BH / 2), (cx(0), t + BH / 2), (cx(0), b - 2), label=("Write it again", cx(0) + 60, t + BH / 2 - 14))
right(2, b, frm="d", label="Yes")
box(3, b, "step", "badge-check", "Add the credit", "Speaker or panel, talk,", "event and time")
right(3, b)
box(4, b, "step", "file-text", "Link the wiki page", "So readers can see", "the whole talk")
right(4, b)
x = X0 + 5 * PITCH
o.append(f'<rect x="{x}" y="{t}" width="{BW}" height="{b + BH - t}" rx="26" fill="#fff" stroke="{INK}" stroke-width="3"/>')
icon("circle-check", x + 18, t + 35, INK)
text(x + 53, t + 33, "Answer with proof", 15.5, 700, INK)
text(x + 53, t + 53, "Anyone can click and", 14.5)
text(x + 53, t + 72, "hear it for themselves", 14.5)
o.append(f'<rect x="{x + 17}" y="{t + 92}" width="{BW - 34}" height="146" rx="6" fill="#f4f4f4" stroke="#ccc"/>')
for i, (s, w) in enumerate([("Question", 700), ("Humanoids by 2030?", 400), ("Answer", 700), ("“thousands to millions”", 400), ("Benet and Stephenson,", 400), ("Devcon 2024, 18:40", 400)]):
    text(x + 30, t + 116 + i * 20 + (6 if i > 1 else 0), s, 13.8, w, "#222")
line((cx(5), b + BH), (cx(5), 1304), (67, 1304), (67, 391 + BH / 2), (X0 - 2, 391 + BH / 2))
text(X0, 1330, "Next question: start again", 15, 700, INK)

# Legend
o.append(f'<rect x="827" y="1366" width="1110" height="84" rx="9" fill="#fff" stroke="{INK}" stroke-width="2"/>')
text(850, 1414, "Legend", 19, 700, INK)
for x, w, s, fill, ink, rx, sw in [(937, 186, "You", INK, "#fff", 9, 2), (1137, 186, "Agent step", "#fff", INK, 9, 2),
                                   (1337, 186, "File it reads", GREY, INK, 9, 2), (1537, 186, "Where answers land", "#fff", INK, 20, 3)]:
    o.append(f'<rect x="{x}" y="1388" width="{w}" height="40" rx="{rx}" fill="{fill}" stroke="{INK}" stroke-width="{sw}"/>')
    text(x + w / 2, 1413, s, 14.5, 700, ink, "middle")
badge(1757, 1408)
text(1781, 1413, "Uses ask.py", 14.5, 700, INK)
text(X0, 1413, "ask-openagi", 15)

Path(__file__).resolve().parent.parent.joinpath("docs/workflow.svg").write_text(
    f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" font-family="Inter, Helvetica, Arial, sans-serif" role="img" aria-label="Ask OpenAGI workflow">'
    f'<defs><marker id="a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="9" markerHeight="9" markerUnits="userSpaceOnUse" orient="auto"><path d="M0 0L10 5L0 10Z" fill="{INK}"/></marker></defs>'
    f'<rect width="{W}" height="{H}" fill="#fff"/>{"".join(o)}</svg>\n', encoding="utf-8")

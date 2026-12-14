import datetime
import html
import json
import os
import urllib.parse
import urllib.request

USER = "rxsklife"
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "assets")
TOKEN = os.environ.get("GITHUB_TOKEN", "")

ICONS = {"star": ["M8 .25a.75.75 0 0 1 .673.418l1.882 3.815 4.21.612a.75.75 0 0 1 .416 1.279l-3.046 2.97.719 4.192a.751.751 0 0 1-1.088.791L8 12.347l-3.766 1.98a.75.75 0 0 1-1.088-.79l.72-4.194L.818 6.374a.75.75 0 0 1 .416-1.28l4.21-.611L7.327.668A.75.75 0 0 1 8 .25Zm0 2.445L6.615 5.5a.75.75 0 0 1-.564.41l-3.097.45 2.24 2.184a.75.75 0 0 1 .216.664l-.528 3.084 2.769-1.456a.75.75 0 0 1 .698 0l2.77 1.456-.53-3.084a.75.75 0 0 1 .216-.664l2.24-2.183-3.096-.45a.75.75 0 0 1-.564-.41L8 2.694Z"], "git-commit": ["M11.93 8.5a4.002 4.002 0 0 1-7.86 0H.75a.75.75 0 0 1 0-1.5h3.32a4.002 4.002 0 0 1 7.86 0h3.32a.75.75 0 0 1 0 1.5Zm-1.43-.75a2.5 2.5 0 1 0-5 0 2.5 2.5 0 0 0 5 0Z"], "git-pull-request": ["M1.5 3.25a2.25 2.25 0 1 1 3 2.122v5.256a2.251 2.251 0 1 1-1.5 0V5.372A2.25 2.25 0 0 1 1.5 3.25Zm5.677-.177L9.573.677A.25.25 0 0 1 10 .854V2.5h1A2.5 2.5 0 0 1 13.5 5v5.628a2.251 2.251 0 1 1-1.5 0V5a1 1 0 0 0-1-1h-1v1.646a.25.25 0 0 1-.427.177L7.177 3.427a.25.25 0 0 1 0-.354ZM3.75 2.5a.75.75 0 1 0 0 1.5.75.75 0 0 0 0-1.5Zm0 9.5a.75.75 0 1 0 0 1.5.75.75 0 0 0 0-1.5Zm8.25.75a.75.75 0 1 0 1.5 0 .75.75 0 0 0-1.5 0Z"], "issue-opened": ["M8 9.5a1.5 1.5 0 1 0 0-3 1.5 1.5 0 0 0 0 3Z", "M8 0a8 8 0 1 1 0 16A8 8 0 0 1 8 0ZM1.5 8a6.5 6.5 0 1 0 13 0 6.5 6.5 0 0 0-13 0Z"], "repo": ["M2 2.5A2.5 2.5 0 0 1 4.5 0h8.75a.75.75 0 0 1 .75.75v12.5a.75.75 0 0 1-.75.75h-2.5a.75.75 0 0 1 0-1.5h1.75v-2h-8a1 1 0 0 0-.714 1.7.75.75 0 1 1-1.072 1.05A2.495 2.495 0 0 1 2 11.5Zm10.5-1h-8a1 1 0 0 0-1 1v6.708A2.486 2.486 0 0 1 4.5 9h8ZM5 12.25a.25.25 0 0 1 .25-.25h3.5a.25.25 0 0 1 .25.25v3.25a.25.25 0 0 1-.4.2l-1.45-1.087a.249.249 0 0 0-.3 0L5.4 15.7a.25.25 0 0 1-.4-.2Z"], "flame": ["M9.533.753V.752c.217 2.385 1.463 3.626 2.653 4.81C13.37 6.74 14.498 7.863 14.498 10c0 3.5-3 6-6.5 6S1.5 13.512 1.5 10c0-1.298.536-2.56 1.425-3.286.376-.308.862 0 1.035.454C4.46 8.487 5.581 8.419 6 8c.282-.282.341-.811-.003-1.5C4.34 3.187 7.035.75 8.77.146c.39-.137.726.194.763.607ZM7.998 14.5c2.832 0 5-1.98 5-4.5 0-1.463-.68-2.19-1.879-3.383l-.036-.037c-1.013-1.008-2.3-2.29-2.834-4.434-.322.256-.63.579-.864.953-.432.696-.621 1.58-.046 2.73.473.947.67 2.284-.278 3.232-.61.61-1.545.84-2.403.633a2.79 2.79 0 0 1-1.436-.874A3.198 3.198 0 0 0 3 10c0 2.53 2.164 4.5 4.998 4.5Z"]}

BG = "#0b0b0c"
BORDER = "#2a2a2e"
BONE = "#e8e4da"
DIM = "#8f8b82"
FONT = "font-family=\"'IBM Plex Mono','SFMono-Regular',Consolas,'Liberation Mono',Menlo,monospace\""

LANG_COLORS = {
    "TypeScript": "#3178c6",
    "Python": "#f5d142",
    "Shell": "#39ff14",
    "JavaScript": "#f08c3a",
    "HTML": "#e34c26",
    "CSS": "#a371f7",
    "PHP": "#8892bf",
    "Go": "#00add8",
    "Rust": "#dea584",
    "Java": "#b07219",
}
FALLBACK = ["#2dd4bf", "#ec4899", "#f97316", "#84cc16", "#06b6d4"]

STREAK_STATES = [
    (30, "#f85149", "on fire"),
    (10, "#39ff14", "on a roll"),
    (1, "#f5c518", "warming up"),
    (0, "#58a6ff", "frozen"),
]


def get(url, accept="application/vnd.github+json"):
    headers = {"User-Agent": "profile-cards", "Accept": accept}
    if TOKEN and "api.github.com" in url:
        headers["Authorization"] = "Bearer " + TOKEN
    with urllib.request.urlopen(urllib.request.Request(url, headers=headers), timeout=30) as r:
        return json.load(r)


def search_count(kind, query):
    q = urllib.parse.quote(query)
    return get(f"https://api.github.com/search/{kind}?q={q}&per_page=1")["total_count"]


def fetch_stats():
    repos = get(f"https://api.github.com/users/{USER}/repos?per_page=100&type=owner")
    own = [r for r in repos if not r["fork"]]
    stars = sum(r["stargazers_count"] for r in own)
    langs = {}
    for r in own:
        for name, size in get(r["languages_url"]).items():
            langs[name] = langs.get(name, 0) + size
    return {
        "stars": stars,
        "commits": search_count("commits", f"author:{USER}"),
        "prs": search_count("issues", f"author:{USER} type:pr"),
        "issues": search_count("issues", f"author:{USER} type:issue"),
        "repos": len(own),
        "langs": langs,
    }


def fetch_days():
    data = get(f"https://github-contributions-api.jogruber.de/v4/{USER}?y=all")
    days = sorted(data["contributions"], key=lambda d: d["date"])
    return [(datetime.date.fromisoformat(d["date"]), d["count"]) for d in days]


def streaks(days, today):
    days = [d for d in days if d[0] <= today]
    longest = (0, None, None)
    run = 0
    start = None
    for date, count in days:
        if count > 0:
            if run == 0:
                start = date
            run += 1
            if run > longest[0]:
                longest = (run, start, date)
        else:
            run = 0
    current = (0, None, None)
    idx = len(days) - 1
    if idx >= 0 and days[idx][1] == 0:
        idx -= 1
    end = days[idx][0] if idx >= 0 else None
    n = 0
    while idx >= 0 and days[idx][1] > 0:
        n += 1
        start = days[idx][0]
        idx -= 1
    if n:
        current = (n, start, end)
    total = sum(c for _, c in days)
    first = next((d for d, c in days if c > 0), None)
    return current, longest, total, first


def fmt(n):
    return f"{n:,}"


def short(d):
    return d.strftime("%b %-d") if os.name != "nt" else d.strftime("%b %d").replace(" 0", " ")


def frame(w, h, body, title):
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{html.escape(title)}">\n'
        f"<style>text{{fill:{BONE}}}.d{{fill:{DIM}}}</style>\n"
        f'<rect x="0.75" y="0.75" width="{w - 1.5}" height="{h - 1.5}" rx="12" fill="{BG}" stroke="{BORDER}" stroke-width="1.5"/>\n'
        f"{body}</svg>\n"
    )


def icon(name, x, y, color, size=16):
    paths = "".join(f'<path d="{p}" fill-rule="evenodd"/>' for p in ICONS[name])
    return f'<g transform="translate({x},{y}) scale({size / 16})" fill="{color}">{paths}</g>'


def stats_card(s):
    rows = [
        ("star", "#f5c518", "Total stars", s["stars"]),
        ("git-commit", "#3fb950", "Total commits", s["commits"]),
        ("git-pull-request", "#a371f7", "Pull requests", s["prs"]),
        ("issue-opened", "#f85149", "Issues", s["issues"]),
        ("repo", "#58a6ff", "Public repos", s["repos"]),
    ]
    w, h = 396, 190
    body = f'<text x="24" y="36" {FONT} font-size="15" font-weight="700">{USER} stats</text>\n'
    for i, (ic, color, label, value) in enumerate(rows):
        y = 62 + i * 25
        body += icon(ic, 24, y - 12, color) + "\n"
        body += f'<text x="52" y="{y}" {FONT} font-size="13">{label}</text>\n'
        body += f'<text x="372" y="{y}" {FONT} font-size="13" font-weight="700" text-anchor="end">{fmt(value)}</text>\n'
    return frame(w, h, body, f"{USER} GitHub stats")


def lang_card(langs):
    total = sum(langs.values()) or 1
    ranked = sorted(langs.items(), key=lambda kv: -kv[1])[:5]
    spare = iter(FALLBACK)
    colored = []
    for name, size in ranked:
        colored.append((name, size, LANG_COLORS.get(name) or next(spare)))
    w, h = 396, 190
    body = f'<text x="24" y="36" {FONT} font-size="15" font-weight="700">most used languages</text>\n'
    body += '<clipPath id="bar"><rect x="24" y="52" width="348" height="10" rx="5"/></clipPath>\n'
    body += f'<rect x="24" y="52" width="348" height="10" rx="5" fill="{BORDER}"/>\n<g clip-path="url(#bar)">'
    x = 24.0
    for name, size, color in colored:
        seg = 348 * size / total
        body += f'<rect x="{x:.2f}" y="52" width="{max(seg - 1.5, 1):.2f}" height="10" fill="{color}"/>'
        x += seg
    body += "</g>\n"
    for i, (name, size, color) in enumerate(colored):
        y = 90 + i * 20
        pct = 100 * size / total
        body += f'<circle cx="31" cy="{y - 4}" r="5" fill="{color}"/>\n'
        body += f'<text x="46" y="{y}" {FONT} font-size="13">{html.escape(name)}</text>\n'
        body += f'<text x="372" y="{y}" {FONT} font-size="13" font-weight="700" text-anchor="end">{pct:.1f}%</text>\n'
    return frame(w, h, body, "Most used languages")


def snowflake(cx, cy, color):
    parts = ""
    for a in (0, 60, 120):
        parts += f'<line x1="{cx}" y1="{cy - 9}" x2="{cx}" y2="{cy + 9}" transform="rotate({a} {cx} {cy})"/>'
    return f'<g stroke="{color}" stroke-width="2" stroke-linecap="round">{parts}</g>'


def streak_card(days, today):
    current, longest, total, first = streaks(days, today)
    n = current[0]
    color, label = next((c, l) for t, c, l in STREAK_STATES if n >= t)
    w, h = 800, 170
    third = w / 3
    body = ""
    body += f'<line x1="{third}" y1="28" x2="{third}" y2="{h - 28}" stroke="{BORDER}"/>\n'
    body += f'<line x1="{2 * third}" y1="28" x2="{2 * third}" y2="{h - 28}" stroke="{BORDER}"/>\n'
    c1 = third / 2
    body += f'<text x="{c1}" y="78" {FONT} font-size="34" font-weight="700" text-anchor="middle">{fmt(total)}</text>\n'
    body += f'<text x="{c1}" y="104" {FONT} font-size="13" text-anchor="middle">total contributions</text>\n'
    if first:
        body += f'<text class="d" x="{c1}" y="126" {FONT} font-size="11" text-anchor="middle">{short(first)} {first.year} to present</text>\n'
    c2 = w / 2
    body += f'<circle cx="{c2}" cy="68" r="42" fill="none" stroke="{color}" stroke-width="5"/>\n'
    body += f'<text x="{c2}" y="78" {FONT} font-size="30" font-weight="700" text-anchor="middle">{n}</text>\n'
    if n == 0:
        body += snowflake(c2, 18, color)
    else:
        body += f'<g transform="translate({c2 - 10},{8}) scale(1.25)" fill="{color}"><path d="{ICONS["flame"][0]}" fill-rule="evenodd"/></g>'
    body += f'<text x="{c2}" y="136" {FONT} font-size="13" font-weight="700" text-anchor="middle" fill="{color}" style="fill:{color}">current streak: {label}</text>\n'
    if current[1]:
        body += f'<text class="d" x="{c2}" y="154" {FONT} font-size="11" text-anchor="middle">{short(current[1])} to {short(current[2])}</text>\n'
    else:
        body += f'<text class="d" x="{c2}" y="154" {FONT} font-size="11" text-anchor="middle">start one today</text>\n'
    c3 = 2 * third + third / 2
    body += f'<text x="{c3}" y="78" {FONT} font-size="34" font-weight="700" text-anchor="middle">{longest[0]}</text>\n'
    body += f'<text x="{c3}" y="104" {FONT} font-size="13" text-anchor="middle">longest streak</text>\n'
    if longest[1]:
        body += f'<text class="d" x="{c3}" y="126" {FONT} font-size="11" text-anchor="middle">{short(longest[1])} {longest[1].year} to {short(longest[2])} {longest[2].year}</text>\n'
    return frame(w, h, body, f"Contribution streak: {n} days, {label}")


def main():
    today = datetime.datetime.now(datetime.timezone.utc).date()
    s = fetch_stats()
    days = fetch_days()
    os.makedirs(OUT, exist_ok=True)
    for name, svg in (
        ("stats.svg", stats_card(s)),
        ("langs.svg", lang_card(s["langs"])),
        ("streak.svg", streak_card(days, today)),
    ):
        with open(os.path.join(OUT, name), "w", encoding="utf-8", newline="\n") as f:
            f.write(svg)
    cur = streaks(days, today)[0][0]
    print("stars", s["stars"], "commits", s["commits"], "prs", s["prs"], "issues", s["issues"], "repos", s["repos"], "streak", cur)


if __name__ == "__main__":
    main()

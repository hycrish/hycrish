#!/usr/bin/env python3
"""Draws every card of the profile in one theme. Standard library only.

  GH_TOKEN=... python3 scripts/build.py <login>   # live data (the workflow does this)
  python3 scripts/build.py --snapshot              # offline, from scripts/snapshot.json
  python3 scripts/build.py --frame-snake           # put the dark panel behind the snake

To change the look or the text, edit the SETTINGS block below.
"""
import base64, datetime, json, os, re, sys, urllib.request

# ---------------------------------------------------------------- SETTINGS
NAME = "CRISH"
HANDLE = "HYCRISH"
ROLE = ["DEVELOPER &", "SYSTEM DESIGNER"]
TOP_RIGHT = "PHd IN EVERYTHING"
TAGLINE = "Building cool stuff"
TICKER = ["Developer", "System Designer", "Python Tools", "Web Dev", "AI", "Building Cool Stuff"]
STACK = ["Python", "Node.js", "Web Dev", "C / C++", "JavaScript", "Git", "Flutter", "Firebase"]
ABOUT = [
    "Hi, I'm Crish.",
    "I'm a developer and system designer.",
    "Python tools expert.",
    "Into AI and cyber security.",
    "Building cool stuff, PhD in everything.",
]
BG, PANEL, LINE = "#0e0e0f", "#171718", "#2b2b2e"
INK, MUTE, ACC = "#f4f4ee", "#8d8d88", "#ff2d3d"
SHADES = [ACC, "#ff7a84", "#b3202c", "#f4f4ee", "#6e1620"]
# -------------------------------------------------------------------------

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def path(*p): return os.path.join(ROOT, *p)
def load(name):
    with open(path("scripts", name)) as f: return json.load(f)
FONT, ICONS = load("glyphs.json"), load("icons.json")
W = 880
MONO = "ui-monospace,SFMono-Regular,Menlo,Consolas,'Liberation Mono',monospace"

def esc(s): return (s or "").replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")

def big_width(text, size, track=0.0):
    g, k = FONT["glyphs"], size / FONT["upm"]
    return sum(g.get(c, g[" "])[0] * k + track for c in text) - (track if text else 0)

def big(text, x, y, size, fill=INK, track=0.0, stroke=None, anchor="start"):
    """Condensed headline as vector paths, so it looks the same on every device."""
    g, k = FONT["glyphs"], size / FONT["upm"]
    if anchor == "end": x -= big_width(text, size, track)
    paint = f'fill="none" stroke="{stroke}" stroke-width="{1.6/k:.0f}"' if stroke else f'fill="{fill}"'
    out = []
    for c in text:
        adv, d = g.get(c, g[" "])
        if d: out.append(f'<path transform="translate({x:.1f} {y}) scale({k:.5f} {-k:.5f})" d="{d}" {paint}/>')
        x += adv * k + track
    return "".join(out)

def mono(text, x, y, size=13, fill=INK, anchor="start", space=0, cls=""):
    extra = (f' letter-spacing="{space}"' if space else "") + (f' class="{cls}"' if cls else "")
    return f'<text x="{x}" y="{y}" font-size="{size}" fill="{fill}" text-anchor="{anchor}"{extra}>{esc(text)}</text>'

def up(i): return f'class="up" style="animation-delay:{i*0.08:.2f}s"'

def svg(h, label, body, css="", defs="", panel=True):
    # Motion plays once and stays visible. Only the ticker and the cursor keep moving.
    base = (f"text{{font-family:{MONO}}}"
            ".up{animation:up .6s cubic-bezier(.2,.7,.2,1) both}"
            "@keyframes up{from{opacity:0;transform:translateY(14px)}to{opacity:1;transform:translateY(0)}}"
            ".cur{animation:cur 1.1s steps(1,end) infinite}@keyframes cur{50%{opacity:0}}")
    still = "@media (prefers-reduced-motion:reduce){*{animation:none!important}}"
    bg = f'<rect width="{W}" height="{h}" rx="22" fill="{BG}"/>' if panel else ""
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{h}" viewBox="0 0 {W} {h}" role="img" aria-label="{esc(label)}">'
            f'<style>{base}{css}{still}</style><defs>{defs}</defs>{bg}{body}</svg>')

def heading(title, command, right=""):
    x = 40 + big_width(title, 34, 1) + 18
    return (f'<rect x="40" y="36" width="14" height="14" fill="{ACC}"/>'
            + big(title, 66, 56, 34, track=1)
            + mono("$ " + command, x + 30, 52, 13, MUTE)
            + (mono(right, W - 40, 52, 12, MUTE, "end") if right else "")
            + f'<rect x="40" y="72" width="{W-80}" height="1" fill="{LINE}"/>')

# ---------------------------------------------------------------- cards
def header():
    H, top = 520, 454
    with open(path("assets", "portrait.jpg"), "rb") as f:
        pic = base64.b64encode(f.read()).decode()
    defs = (f'<clipPath id="all"><rect width="{W}" height="{H}" rx="22"/></clipPath>'
            f'<linearGradient id="l" x1="0" x2="1"><stop offset="0" stop-color="{BG}"/><stop offset=".5" stop-color="{BG}" stop-opacity="0"/></linearGradient>'
            f'<linearGradient id="b" x1="0" y1="0" x2="0" y2="1"><stop offset=".65" stop-color="{BG}" stop-opacity="0"/><stop offset="1" stop-color="{BG}"/></linearGradient>')
    defs += f'<linearGradient id="t" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{BG}" stop-opacity=".8"/><stop offset="1" stop-color="{BG}" stop-opacity="0"/></linearGradient>'
    b = '<g clip-path="url(#all)">'
    b += f'<image x="370" y="{top-458}" width="510" height="458" preserveAspectRatio="xMidYMid slice" href="data:image/jpeg;base64,{pic}"/>'
    b += f'<rect x="369" y="-4" width="512" height="{top+4}" fill="url(#l)"/><rect x="369" y="0" width="512" height="{top}" fill="url(#b)"/>'
    b += f'<rect width="{W}" height="120" fill="url(#t)"/>'
    b += mono("@" + HANDLE, 40, 46, 12, INK, space=3) + mono("(PORTFOLIO)", W/2, 46, 12, MUTE, "middle", 3)
    b += mono(TOP_RIGHT, W - 40, 46, 12, INK, "end", 2)
    b += f'<rect x="40" y="62" width="{W-80}" height="1" fill="{INK}" opacity=".22"/>'
    b += f'<g {up(1)}><rect x="40" y="112" width="15" height="15" fill="{ACC}"/>' + big("HI, I'M", 65, 128, 23, track=3) + "</g>"
    nw = big_width(NAME, 136, 1)
    b += f'<g {up(3)}>' + big(NAME, 36, 262, 136, track=1) + f'<rect x="{36+nw+14:.0f}" y="245" width="17" height="17" fill="{ACC}"/></g>'
    for i, word in enumerate(ROLE):
        b += f'<g {up(5+i)}>' + big(word, 38, 327 + i * 56, 52, track=2, stroke=INK) + "</g>"
    # the cursor is part of the text, so it follows it whatever monospace font the device has
    b += f'<g {up(8)}><text x="40" y="424" font-size="13" fill="{MUTE}">&gt; {esc(TAGLINE)}<tspan class="cur" fill="{ACC}"> \u2588</tspan></text></g>'
    # ticker: two identical runs, slid left by exactly one run, so the loop has no seam
    words = [s.upper() for s in TICKER]
    run, x = "", 0
    for w in words:
        run += big(w, x, 0, 25, BG, 1)
        x += big_width(w, 25, 1) + 22
        run += f'<path transform="translate({x:.1f} -10)" d="M0-9L2.4-2.4 9 0 2.4 2.4 0 9-2.4 2.4-9 0-2.4-2.4Z" fill="{BG}"/>'
        x += 24
    copies = int(W // x) + 2
    b += f'<rect y="{top}" width="{W}" height="{H-top}" fill="{ACC}"/><g transform="translate(20 {top+43})"><g class="tick">'
    b += f'<g id="run">{run}</g>' + "".join(f'<use href="#run" x="{x*i:.1f}"/>' for i in range(1, copies))
    b += "</g></g></g>"
    css = f".tick{{animation:tick {x/55:.1f}s linear infinite}}@keyframes tick{{to{{transform:translateX(-{x:.1f}px)}}}}"
    return svg(H, f"Hi, I'm {NAME.title()}, developer and system designer", b, css, defs)

def about():
    H = 112 + len(ABOUT) * 36
    b = heading("ABOUT", "whoami")
    for i, text in enumerate(ABOUT):
        y = 112 + i * 36
        b += f'<g {up(i+1)}><rect x="42" y="{y-10}" width="9" height="9" fill="{ACC}"/>'
        b += mono(text, 68, y, 15, INK) + "</g>"
    return svg(H, "About: " + " ".join(ABOUT), b)

def stack():
    """A strip of tool tiles that keeps sliding, with no seam."""
    H, tile, gap = 232, 138, 12
    run = ""
    for i, name in enumerate(STACK):
        x = i * (tile + gap)
        # one ink colour for every logo keeps the theme together
        icon = re.sub(r'(fill|stroke)="(?!none)[^"]*"', rf'\1="{INK}"', ICONS.get({"Web Dev": "HTML5"}.get(name, name), ""))
        run += f'<rect x="{x}" y="96" width="{tile}" height="108" rx="14" fill="{PANEL}" stroke="{LINE}"/>'
        if name == "C / C++":
            run += big("C/C++", x + (tile - big_width("C/C++", 36, 1)) / 2, 153, 36, track=1)
        else:
            run += f'<g transform="translate({x+tile/2-21} 114) scale(1.75)" fill="{INK}">{icon}</g>'
        run += mono(name, x + tile / 2, 188, 12, MUTE, "middle")
    length = len(STACK) * (tile + gap)
    copies = W // length + 2
    moving = f'<g id="tools">{run}</g>' + "".join(f'<use href="#tools" x="{length*i}"/>' for i in range(1, copies))
    defs = (f'<linearGradient id="fl" x1="0" x2="1"><stop offset="0" stop-color="{BG}"/><stop offset="1" stop-color="{BG}" stop-opacity="0"/></linearGradient>'
            f'<linearGradient id="fr" x1="0" x2="1"><stop offset="0" stop-color="{BG}" stop-opacity="0"/><stop offset="1" stop-color="{BG}"/></linearGradient>'
            f'<clipPath id="win"><rect x="14" y="90" width="{W-28}" height="124"/></clipPath>')
    b = heading("STACK I USE", "ls ~/stack", f"{len(STACK)} tools")
    b += f'<g clip-path="url(#win)"><g class="strip">{moving}</g></g>'
    b += f'<rect x="14" y="90" width="80" height="124" fill="url(#fl)"/><rect x="{W-94}" y="90" width="80" height="124" fill="url(#fr)"/>'
    css = f".strip{{animation:strip {length/45:.1f}s linear infinite}}@keyframes strip{{to{{transform:translateX(-{length}px)}}}}"
    return svg(H, "Stack: " + ", ".join(STACK), b, css, defs)

def wrap(s, width, lines):
    out, cur = [], ""
    for word in (s or "").split():
        if cur and len(cur) + len(word) + 1 > width: out.append(cur); cur = word
        else: cur = (cur + " " + word).strip()
    if cur: out.append(cur)
    if len(out) > lines: out = out[:lines]; out[-1] = out[-1][:width-3] + "..."
    return out

def ago(iso, today):
    d = (today - datetime.date.fromisoformat(iso[:10])).days
    if d <= 0: return "today"
    return f"{d}d ago" if d < 45 else f"{d//30}mo ago"

def projects(repos):
    today = datetime.date.today()
    rows = max(1, (len(repos) + 1) // 2)
    H = 96 + rows * 196
    b = heading("PROJECTS", "./projects.sh --all", f"{len(repos)} projects" if repos else "")
    if not repos:
        b += f'<rect x="40" y="94" width="800" height="172" rx="14" fill="{PANEL}" stroke="{LINE}"/>'
        b += mono("> more projects soon", W/2 - 6, 176, 16, INK, "middle")
        b += f'<rect class="cur" x="{W/2+100}" y="163" width="9" height="17" fill="{ACC}"/>'
        b += mono("new builds are on the way", W/2, 206, 12, MUTE, "middle")
    for i, r in enumerate(repos):
        x, y = 40 + (i % 2) * 406, 94 + (i // 2) * 196
        b += f'<g {up(i+1)}><rect x="{x}" y="{y}" width="394" height="182" rx="14" fill="{PANEL}" stroke="{LINE}"/>'
        b += f'<rect x="{x}" y="{y+36}" width="394" height="1" fill="{LINE}"/><rect x="{x+18}" y="{y+15}" width="7" height="7" fill="{ACC}"/>'
        b += mono(r["name"][:36], x + 34, y + 23, 12, MUTE)
        title = r["name"] if len(r["name"]) <= 24 else r["name"][:22] + ".."
        b += mono(title, x + 18, y + 68, 18 if len(title) <= 18 else 15, INK)
        for j, line in enumerate(wrap(r["description"] or "No description yet.", 36, 2)):
            b += mono(line, x + 18, y + 93 + j * 18, 12, MUTE)
        tx = x + 18
        for t in r["topics"]:
            tw = len(t) * 6.7 + 18
            if tx + tw > x + 290: break
            b += f'<rect x="{tx:.0f}" y="{y+124}" width="{tw:.0f}" height="21" rx="10.5" fill="none" stroke="{LINE}"/>'
            b += mono(t, f"{tx+tw/2:.0f}", y + 138, 11, INK, "middle")
            tx += tw + 7
        b += mono(f'\u2605 {r["stars"]}', x + 18, y + 167, 12, ACC)
        b += mono("updated " + ago(r["pushed"], today), x + 68, y + 167, 12, MUTE)
        cx, cy, R = x + 340, y + 100, 30
        C = 2 * 3.14159265 * R
        total = sum(s for _, s in r["languages"])
        b += f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="none" stroke="{LINE}" stroke-width="8"/>'
        off = 0
        for k, (_, size) in enumerate(r["languages"][:5]):
            seg = C * size / total
            b += (f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="none" stroke="{SHADES[k]}" stroke-width="8" '
                  f'stroke-dasharray="{seg:.1f} {C-seg:.1f}" stroke-dashoffset="{-off:.1f}" transform="rotate(-90 {cx} {cy})"/>')
            off += seg
        if total:
            name, size = r["languages"][0]
            b += mono(f"{100*size/total:.0f}%", cx, cy + 5, 13, INK, "middle")
            b += mono(name[:12], cx, cy + 56, 11, MUTE, "middle")
        b += "</g>"
    return svg(H, "Projects: " + ", ".join(r["name"] for r in repos), b)

def city(cells, total, best, busiest):
    """cells: (week, weekday, level 0-4, height in px). One building per active day."""
    H, ox, oy, a, c = 540, 122, 112, 13, 6.5
    tops = ["", "#8f2430", "#c02a3a", "#ff2d3d", "#ff7a84"]
    left = ["", "#631922", "#861d29", "#b3202c", "#b8565e"]
    right = ["", "#451118", "#5d141c", "#7d161f", "#804047"]
    flat, weeks = [], {}
    for wk, day, lvl, h in sorted(cells):
        x, y = ox + (wk - day) * a, oy + (wk + day) * c
        if not lvl:
            flat.append(f"M{x} {y}l{a-1} {c-.5}l{1-a} {c-.5}l{1-a} {.5-c}Z")
            continue
        w, d = a - 1, c - .5
        weeks.setdefault(wk, []).append(
            f'<g class="rise" style="transform-origin:{x}px {y+d}px;animation-delay:{wk*0.035:.2f}s">'
            f'<path d="M{x-w} {y+d-h}l{w} {d}v{h}l{-w} {-d}Z" fill="{left[lvl]}"/>'
            f'<path d="M{x} {y+2*d-h}l{w} {-d}v{h}l{-w} {d}Z" fill="{right[lvl]}"/>'
            f'<path d="M{x} {y-h}l{w} {d}l{-w} {d}l{-w} {-d}Z" fill="{tops[lvl]}"/></g>')
    b = f'<path d="{"".join(flat)}" fill="#222225"/>'
    for wk in sorted(weeks):
        b += "".join(weeks[wk])
    active = sum(1 for cell in cells if cell[2])
    b += mono("CONTRIBUTION CITY", W - 40, 52, 12, ACC, "end", 3)
    b += big(f"{total:,}", W - 40, 122, 64, anchor="end")
    b += mono("contributions in the last year", W - 40, 148, 13, INK, "end")
    b += mono(f"{active} active days", W - 40, 180, 13, MUTE, "end")
    b += mono(f"longest streak: {best} days", W - 40, 200, 13, MUTE, "end")
    if busiest: b += mono(f"busiest day: {busiest}", W - 40, 220, 13, MUTE, "end")
    b += f'<rect x="40" y="372" width="14" height="14" fill="{ACC}"/>'
    b += big("THE CITY", 40, 440, 46, track=1) + big("I BUILT", 40, 494, 46, track=1, stroke=INK)
    b += mono("every building is a day", 40, 516, 11, MUTE)
    css = (".rise{animation:rise 10s cubic-bezier(.2,.8,.2,1) infinite both}"
           "@keyframes rise{0%{transform:scaleY(0);opacity:0}1%{opacity:1}18%,92%{transform:scaleY(1);opacity:1}"
           "99%,100%{transform:scaleY(0);opacity:0}}")
    return svg(H, f"{total} contributions in the last year, drawn as a 3D city", b, css)

def contact(kicker, label, width=434):
    """Half-width footer button."""
    H = 96
    s = (f'<rect width="{width}" height="{H}" rx="18" fill="{BG}"/><rect x="24" y="24" width="10" height="10" fill="{ACC}"/>'
         + mono(kicker, 42, 33, 11, MUTE, space=2) + mono(label, 24, 68, 17, INK)
         + f'<path d="M{width-52} 58l22-22m-17 0h17v17" fill="none" stroke="{ACC}" stroke-width="3"/>')
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{H}" viewBox="0 0 {width} {H}" role="img" aria-label="{esc(label)}">'
            f'<style>text{{font-family:{MONO}}}</style>{s}</svg>')

def frame_snake():
    f = path("assets", "snake-red.svg")
    if not os.path.exists(f): return
    s = open(f).read()
    if 'data-card="snake"' in s: return
    # the snake action writes hex colours without "#", which browsers paint as black
    s = re.sub(r"(--c\w*:)([0-9a-fA-F]{6})(?=[;}])", r"\1#\2", s)
    # profile colours: red blocks on dark tiles, off-white snake
    for var, colour in (("cs", INK), ("ce", "#222225"), ("c0", "#222225"), ("c1", "#6e1620"),
                        ("c2", "#b3202c"), ("c3", ACC), ("c4", "#ff7a84")):
        s = re.sub(rf"--{var}:#?[0-9a-fA-F]+", f"--{var}:{colour}", s)
    s = re.sub(r'<rect data-frame="1"[^>]*/>', "", s)
    top, h = -120, 280
    card = (f'<g data-card="snake"><rect x="-16" y="{top}" width="{W}" height="{h}" rx="22" style="fill:{BG}"/>'
            f'<g transform="translate(-16 {top})" style="font-family:{MONO}">{heading("SNAKE", "./eat-commits.sh")}</g></g>')
    s = re.sub(r'viewBox="[^"]*"', f'viewBox="-16 {top} {W} {h}"', s, count=1)
    s = re.sub(r'(<svg[^>]*?) height="\d+"', rf'\1 height="{h}"', s, count=1)
    s = s.replace("</style>", "</style>" + card, 1)
    open(f, "w").write(s)

# ---------------------------------------------------------------- data
QUERY = """query($login:String!){user(login:$login){
 contributionsCollection{contributionCalendar{totalContributions weeks{contributionDays{contributionCount weekday date}}}}
 pinnedItems(first:4,types:REPOSITORY){nodes{...on Repository{...R}}}
 repositories(first:12,ownerAffiliations:OWNER,isFork:false,privacy:PUBLIC,orderBy:{field:PUSHED_AT,direction:DESC}){nodes{...R}}}}
fragment R on Repository{name description stargazerCount pushedAt isPrivate
 repositoryTopics(first:3){nodes{topic{name}}}
 languages(first:5,orderBy:{field:SIZE,direction:DESC}){edges{size node{name}}}}"""

def live(login):
    req = urllib.request.Request("https://api.github.com/graphql",
        data=json.dumps({"query": QUERY, "variables": {"login": login}}).encode(),
        headers={"Authorization": "bearer " + os.environ["GH_TOKEN"], "Content-Type": "application/json"})
    d = json.load(urllib.request.urlopen(req, timeout=30))
    if "errors" in d: raise SystemExit(str(d["errors"]))
    u = d["data"]["user"]
    # pinned repos first; if nothing is pinned, the most recently pushed ones
    chosen = u["pinnedItems"]["nodes"] or [r for r in u["repositories"]["nodes"] if r["name"].lower() != login.lower()]
    repos = [{"name": r["name"], "description": r["description"], "stars": r["stargazerCount"], "pushed": r["pushedAt"],
              "topics": [t["topic"]["name"] for t in r["repositoryTopics"]["nodes"]],
              "languages": [(e["node"]["name"], e["size"]) for e in r["languages"]["edges"]]}
             for r in chosen if not r["isPrivate"]][:4]
    cal = u["contributionsCollection"]["contributionCalendar"]
    weeks = cal["weeks"][-53:]
    mx = max([d["contributionCount"] for w in weeks for d in w["contributionDays"]] + [1])
    cells, run, best = [], 0, 0
    for i, w in enumerate(weeks):
        for day in w["contributionDays"]:
            n = day["contributionCount"]
            lvl = min(4, 1 + int(3 * n / mx)) if n else 0
            cells.append((i, day["weekday"], lvl, round(10 + 80 * (n / mx) ** .6) if n else 0))
            run = run + 1 if n else 0
            best = max(best, run)
    return repos, (cells, cal["totalContributions"], best, mx if cal["totalContributions"] else 0)

def snapshot():
    s = load("snapshot.json")
    cells = [(w, d, l, [0, 24, 42, 62, 84][l]) for w, d, l in s["cells"]]
    return [], (cells, s["total"], s["best"], 0)

def write(name, text):
    with open(path("assets", name), "w") as f: f.write(text)

def main():
    if "--frame-snake" in sys.argv: return frame_snake()
    repos, town = snapshot() if "--snapshot" in sys.argv else live(sys.argv[1])
    write("header.svg", header()); write("about.svg", about()); write("stack.svg", stack())
    write("projects.svg", projects(repos)); write("city.svg", city(*town))
    write("tg.svg", contact("MESSAGE ME ON TELEGRAM", "@hycrish"))
    write("x.svg", contact("FOLLOW ME ON X", "@hycrish"))
    print("cards written")

if __name__ == "__main__":
    main()

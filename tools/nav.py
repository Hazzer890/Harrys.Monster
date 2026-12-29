#!/usr/bin/env python3
"""Rewrite the nav link list on every root page, so the repeated nav stays in step.

Edit the lists below (and PROJECT_PAGES when a case study is added), then run:
    python3 tools/nav.py && python3 tools/check_site.py
"""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

# (href, icon id in assets/icons.svg, label)
FEATURED = [
    ("team-4788.html", "users", "Team 4788"),
    ("power-the-town.html", "bolt", "Power the Town"),
    ("agentic-tuning.html", "sliders", "Agentic tuning"),
    ("robot-arm.html", "arm", "Robot arm cannon"),
    ("wares.html", "tag", "WARES"),
    ("projects.html", "grid", "All projects"),
]
# Each tool lives at https://<label>.harrys.monster
TOOLS = [
    ("chart", "analytics"), ("download", "dl"), ("pill", "dope"), ("egg", "eggs"),
    ("face", "facecutout"), ("heart", "grace"), ("flame", "grillion"), ("tag", "metadata"),
    ("music", "mp3"), ("file", "pdf"), ("plane", "send"), ("calendar", "timetable"),
]
GUIDES = [
    ("guide-to-github.html", "branch", "GitHub"),
    ("guide-to-msp430.html", "chip", "MSP430"),
    ("guide-to-ssh-curtin.html", "terminal", "SSH at Curtin"),
    ("guides.html", "book", "All guides"),
]
# Pages that light up the Projects button.
PROJECT_PAGES = {
    "projects.html", "team-4788.html", "robotics-west.html", "wares.html",
    "agentic-tuning.html", "single-use-software.html", "ai-web-products.html",
    "how-i-work.html", "power-the-town.html", "robot-arm.html", "festo-line.html",
    "hardware-builds.html", "software-builds.html", "tools.html",
    "maze-robot.html", "number-recognition.html", "what-is-first.html", "what-is-frc.html",
}
GUIDE_PAGES = {href for href, _, _ in GUIDES}

LINKS = re.compile(r'<ul class="nav-links" id="nav-links">.*?</ul>', re.S)
CARET = (
    '<svg class="nav-caret" viewBox="0 0 10 6" aria-hidden="true"><path d="M1 1l4 4 4-4" fill="none" '
    'stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></svg>'
)


def tile(href, icon, label, current):
    extra = ' target="_blank" rel="noopener"' if href.startswith("https:") else ""
    here = ' aria-current="page"' if href == current else ""
    return (
        f'            <a href="{href}" class="nav-tile"{extra}{here}><span class="nav-tile-icon">'
        f'<svg aria-hidden="true"><use href="assets/icons.svg#{icon}"/></svg></span>{label}</a>'
    )


def menu(name, label, tiles, active, current):
    on = " active" if active else ""
    rows = "\n".join(tile(*t, current) for t in tiles)
    return (
        f'        <li class="nav-item"><button type="button" class="nav-link nav-drop{on}" '
        f'aria-expanded="false" aria-controls="menu-{name}">{label}{CARET}</button>\n'
        f'          <div class="nav-drawer"><div class="nav-menu" id="menu-{name}">\n{rows}\n'
        f'          </div></div></li>'
    )


def link(href, label, active=False):
    on = ' active" aria-current="page' if active else ""
    return f'        <li><a href="{href}" class="nav-link{on}">{label}</a></li>'


def links(page):
    tools = [(f"https://{name}.harrys.monster", icon, name) for icon, name in TOOLS]
    items = [
        menu("projects", "Projects", FEATURED, page in PROJECT_PAGES and page != "tools.html", page),
        menu("tools", "Monster Tools", tools, page == "tools.html", page),
        menu("guides", "Guides", GUIDES, page in GUIDE_PAGES, page),
    ]
    # The now page arrives with the voice branch; its link turns on once the file exists.
    if (ROOT / "now.html").exists():
        items.append(link("now.html", "Now", page == "now.html"))
    items.append(link("timeline.html", "Who am I?", page == "timeline.html"))
    items.append(link("#contact" if page == "index.html" else "index.html#contact", "Contact"))
    return '<ul class="nav-links" id="nav-links">\n' + "\n".join(items) + "\n      </ul>"


def main():
    for page in sorted(ROOT.glob("*.html")):
        html, n = LINKS.subn(lambda m: links(page.name), page.read_text())
        assert n == 1, f"{page.name}: expected one nav list, found {n}"
        page.write_text(html)
    print("nav written")


if __name__ == "__main__":
    main()

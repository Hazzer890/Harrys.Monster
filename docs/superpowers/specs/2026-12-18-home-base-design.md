# Home base: design

18 Dec 2026 · branch `home-base` · approved by Harry in thread ("Ship it").

## Why

Two kinds of visitor matter. People who use the tools or guides and have lost the address need to find them from the nav or the homepage. Everyone else should leave with a real sense of who Harry is and what he can do in engineering and software.

The hero is fine and people do scroll. The boxes below it are the problem: seven white boxes of similar size with grey paragraphs, so it is easy to skim past without taking in what each is about, and five of the seven go to a case study. Tools, the now page and most of the site are never offered.

## Goals

- The boxes under the intro show what each one is before it is read, and each goes somewhere different.
- Tools and guides are named on the homepage and reachable in one click.
- The nav gives projects, tools and guides a door each, with a slot for the voice thread's page.

## Non-goals

- No change to the hero, the background, the intro text or the contact form.
- No new pages. No edits to case study pages beyond what `tools/nav.py` rewrites.
- No more boxes than today (seven plus the heading).

## Anti-goals

- Clutter. Harry rejected five mocks that added shelves, door bars and walls of cards to the homepage.
- Copy that reads as AI. Box text is trimmed from sentences already on the site.

## Approaches

1. **Doors and shelves on the homepage** (options A to F in the thread: a door bar on the first screen, a tools shelf, a lobby, one wall of everything, trails by subject). Rejected by Harry as clutter.
2. **Nav only.** Leaves the homepage boxes as easy to miss as they are.
3. **Same boxes, better boxes (picked).** Keep the count, change what each box shows, says and links to. Harry approved the content table and the look in words.

## The boxes

| # | Box | Says | Links to |
|---|---|---|---|
| Heading | The set | A short line | `projects.html` |
| 1 | FRC Team 4788 | Lead mentor since 2021, division win at the 2025 Championship | case study |
| 2 | Power the Town | The renewable energy game and its boards | case study |
| 3 | Agentic model tuning | The agent that ran 21 rounds of model search | case study |
| 4 | Tools | The twelve tools by name | each tool, and `tools.html` |
| 5 | Guides | The three guides by title | each guide, and `guides.html` |
| 6 | Now | What he is doing at the moment | `now.html` |
| 7 | Who am I? | One line on student to mentor | `timeline.html` |

Robot arm cannon and WARES leave the homepage. They stay in the Projects menu and on `projects.html`. The old Experience and Guides link cards go, boxes 5 and 7 replace them.

Look: each box has a header row with an icon and its kind (Project, Tools, Guides, Now, About), a larger title, one or two lines, and a link line naming where it goes. 4788 carries a photo, the only project with one on the site. Tools shows twelve named chips and Guides three rows, built from the nav's tiles.

## The nav

Projects, Tools, Guides, Now, Who am I?, Contact.

- "Home" goes, the monster logo already goes home.
- "Monsters" becomes "Tools" (my call, shown to Harry in three mocks without objection, not explicitly approved).
- `tools/nav.py` now writes the whole link list on every page, so order and labels live in one place.

## The voice thread's slots

The voice branch adds `now.html` and no writing section, so its slot is "Now", not "Writing" as first mocked.

- Nav: `nav.py` adds the Now link when `now.html` exists, so it appears on merge after one run of the script.
- Homepage: box 6 sits in `index.html` inside a comment marked `NOW-SLOT`. Uncomment it at merge. The grid is laid out for six or seven boxes.

## Constraints

- Light mode, system fonts, hover-only motion, no blur or canvas, cards on the photo background.
- `python3 tools/nav.py && python3 tools/check_site.py` passes.

## Left to the builder (my calls, not Harry's)

- Grid placement of the seven boxes and which icon each gets.
- `timeline.html` and `how-i-work.html` stay as they are. Who am I? keeps its nav entry, How I work stays a project page.
- The brand guide artifact was built from the old nav and needs a re-sync once this merges.

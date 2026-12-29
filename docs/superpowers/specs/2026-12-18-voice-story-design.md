# Voice and story: design

18 Dec 2026 · branch `voice` · awaiting Harry's approval.

## Why

The site says what Harry built and how it works. It rarely says why he did it or what he thinks. Harry wants the site to feel like his, and wants a reader to get that on a personal level. In his words, a reader should come away feeling he is passionate, gets invested, and "would go to war for them and for the work".

The content already on the site stays. This adds his story and his voice around it.

## Goals

- `timeline.html` tells his story in first person, from childhood to now, above the existing dated entries.
- A new `now.html` says what he is doing at the moment, including that he is open to work in AI.
- Later, at merge: short first-person notes on the existing pages where his story touches the work.
- Every passage is his own wording, lightly edited, and he approves each one rendered on the real page.

## Non-goals

- No writing section, blog, feed or index (held off until he has more than one standalone piece).
- No changes to the facts or structure of existing pages.
- No visual redesign. The Sept 2026 retheme stands, and new pages reuse existing components.
- No build step.

## Anti-goals

- Opinions or memories written for him. If the interview did not cover it, it does not go in.
- A stated list of values. The stories carry them.
- Anything he marked private in the interview, or that I marked private and he did not overturn. The interview thread holds that list, it is not repeated in this public repo.
- Names of students, teammates or mentors.
- Claims the FIRST record does not support (see the content expansion spec's anti-goals). His history is worded as student on 5663, then lead mentor of 4788.
- Copy that reads as AI. All prose goes through the harry-voice skill, at a light edit.

## Approaches

1. **Story page and now page (picked, first).** The "About me" panel on `timeline.html` grows into the story. `now.html` is new. Ships from this branch alone.
2. **Notes on existing pages (picked, second pass at merge).** Two or three first-person sentences on pages the story touches. It waits because the `home-base` and `deeper-work` branches are editing those pages.
3. **A writing section.** Held off. Harry has one opinion piece (AI as a tool), which fits inside the story page. Revisit if he writes more.

## The story page

`timeline.html` keeps its title, intro line and every dated entry. The "About me" panel is replaced by "My story", about 1,300 words, in these parts. The skills list in the current panel stays, placed after the story.

| Part | Covers |
|---|---|
| Building things | Planks and nails at his grandma's house at 3 or 4. The bin robot built on an RC car in year three. Lego robotics. Moving to Melbourne at 8, finding it hard, running Minecraft servers on a laptop found on the street. The no-rolling time-measuring challenge at 10. Back in Perth, any STEM activity going, partly to get out of PE. |
| Houston at 14 | Arts college and VFX in year 7. Another repaired laptop in year 8. Unsure about the FIRST team, pre-season in late 2016 (first CAD, first C++), media captain in 2017, Sydney, then the world championship in Houston. VFX let him simulate a better world and Houston made him want to build it. Coming home was hard. |
| Simple but effective | 2018: in every day, the intake and its revisions, failing fast, the driver seat, the first regional win. The captain whose leadership he modelled his own on. |
| Captain | 2019: voted captain, only programmer, robot done in two weeks, flown in two halves, landing in Canberra the night before, the lead mentor booking buses at 4am, playoffs anyway. 2020: the merger into 4788, what it taught him about leading people who did not choose him, COVID cancelling the regional a week out. 2021: last year of eligibility, spent as a mentor, backed by the previous lead mentor to take over. |
| The other side | Uni by an alternate pathway, Robotics Club secretary and Engineers Club vice president. Houston again in 2023 as a mentor, lab demonstrator since. Students: the two who struggled and later did a joint thesis, the pirate emails, fun fitted inside the limits of engineering, caring about learning over grades, the tired days. Why outreach: showing people of any age how much they can do with technical ability. |
| What I think | AI is a tool like Excel or a calculator, and you get better with it by understanding the tool and the thing you use it on. Resources should never be what limits a student's ingenuity, and he has taken less paid work to make sure of it. Robotics West and WARES as the same fight. |

A link to `now.html` sits between the story and the timeline.

## The now page

`now.html`, short, dated at the top so a stale page is obvious. Covers: building something new most days (AI-assisted CAD, a transcription tool, PCB work), mentoring 4788 and Lebob into the 2027 season and bringing AI into it carefully, Robotics West incorporated and working towards charity registration (FTC events, the WARP offseason, K to 8 programs), reading *Thinking Inside the Box* by David Epstein, and that he is open to work in AI, with his "like being there when the internet was invented" reason.

## Notes on existing pages (second pass)

Candidates, each two or three sentences: the Canberra night and the 2018 intake on `team-4788.html`, why Robotics West exists on `robotics-west.html`, lowering the barrier for teachers on `wares.html`, software getting cheap on `single-use-software.html`. Final placement is decided at merge with the other two branches.

## Constraints

- This branch does not touch `index.html`, the nav, or the case study pages. `now.html` needs a nav entry and a homepage link added at merge.
- `now.html` is added to `sitemap.xml`. `python3 tools/nav.py && python3 tools/check_site.py` passes.
- Light mode, system fonts, hover-only motion, no blur or canvas.

## Left to the builder (my calls, not Harry's)

- Section headings and exact paragraph breaks in the story.
- Whether the story is one long panel or one panel per part, judged from the render.
- Swearing is softened ("I don't care much about my own grades") unless Harry says to keep it.
- Photos: none in this pass, he has not supplied any.

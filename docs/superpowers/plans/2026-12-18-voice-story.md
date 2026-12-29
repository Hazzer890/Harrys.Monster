# Voice and Story Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Put Harry's story on `timeline.html` in first person and add a `now.html`, both in his own wording.

**Architecture:** Two hand-written static pages using the site's existing components. Prose is a light edit of Harry's interview answers, which are kept in a private file outside this repo. Harry approves each page from a render before it is committed.

**Tech Stack:** Static HTML and CSS, `tools/nav.py`, `tools/check_site.py`.

**Spec:** `docs/superpowers/specs/2026-12-18-voice-story-design.md`

## Global Constraints

- Source for all prose: Harry's verbatim answers in `~/Documents/Memoir/2026-12-18-my-story-interview.md`. That file also lists what stays off the site. Nothing from that list is published, and nothing is added that he did not say.
- All prose goes through the harry-voice skill at a light edit: his sentence shapes kept, dictation filler ("you know", "kind of") removed, no em dashes.
- No names of students, teammates or mentors.
- History wording: student on 5663, then lead mentor of 4788. No "led for ten seasons", no "national winners 2018".
- Do not touch `index.html`, the nav markup, or the case study pages.
- Light mode, system fonts, hover-only motion, no blur or canvas. Reuse existing classes, add CSS only if a render shows a problem.
- `python3 tools/nav.py && python3 tools/check_site.py` passes before each commit.

## Review Focus

- A sentence that states something Harry did not say (an invented feeling, date or outcome). Expected: every claim traces to the transcript.
- A private item leaking in softened form. Expected: none of the off-site list appears, even by hint.
- Text checked by Harry differing from text committed. Expected: any edit after his approval is shown to him again.
- The story panel on a phone (about 1,300 words in one column). Expected: readable line length, no horizontal scroll at 360px wide.
- `now.html` going stale. Expected: a visible "Updated" date at the top.

---

### Task 1: The story on timeline.html

**Files:**
- Modify: `timeline.html` (the `<section id="about">` block only)

- [ ] **Step 1:** Read `references/samples.md` in the harry-voice skill, then draft the six parts from the transcript: Building things, Houston at 14, Simple but effective, Captain, The other side, What I think. About 1,300 words. Section title "My story", index `01` kept.
- [ ] **Step 2:** Replace the two "About me" paragraphs with the story, each part under an `<h3>`. Keep the skills list after the story. Add a link to `now.html` after the skills list.
- [ ] **Step 3:** Render the page at 1440px and 360px wide and check line length, heading rhythm and overflow. If one panel reads as a wall of text, split into one panel per part and render again.
- [ ] **Step 4:** Show Harry the render and the text. Apply his changes and show him again until he approves.
- [ ] **Step 5:** Run `python3 tools/nav.py && python3 tools/check_site.py`. Expected: no failures apart from the `now.html` link, which Task 2 resolves. Commit after Task 2 if that link fails the check.

### Task 2: now.html

**Files:**
- Create: `now.html` (copy the head, header, nav and footer from `how-i-work.html`)
- Modify: `sitemap.xml` (add `https://harrys.monster/now.html`)

- [ ] **Step 1:** Draft the page from the transcript: what he is building, the 2027 season, Robotics West, the book, open to work in AI. Title "Now", with "Updated 18 December 2026" under it and a link to the contact section.
- [ ] **Step 2:** Build the page and add it to the sitemap. No nav entry (added at merge by the `home-base` branch).
- [ ] **Step 3:** Render at 1440px and 360px, then show Harry the render and the text. Apply his changes until he approves.
- [ ] **Step 4:** Run `python3 tools/nav.py && python3 tools/check_site.py`. Expected: exit 0.
- [ ] **Step 5:** Commit both pages.

```bash
git add timeline.html now.html sitemap.xml
git commit -m "Add my story to the timeline page and a now page"
```

### Task 3: Notes for the merge pass

**Files:**
- Modify: `docs/superpowers/specs/2026-12-18-voice-story-design.md`

- [ ] **Step 1:** Draft the short first-person notes for `team-4788.html`, `robotics-west.html`, `wares.html` and `single-use-software.html`, show them to Harry as text, and record the approved wording in the spec under "Notes on existing pages" so they can be placed once the other branches merge. Commit.

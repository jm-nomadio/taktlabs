# Review 1: Takt Labs site v2 (mission m-takt-site-v2)

Reviewer, 2026-12-11. Read-only on site/ and tools/.

## Verdict: FAIL (one blocking layout bug; everything else passes or is minor)

The site is close. Positioning, proof grouping, honesty and brand are good. One page breaks at 360px. Fix item 1 and this becomes a PASS. Items 2 to 4 should be fixed in the same pass. Items 5 to 12 are minor.

## What was checked

- **Logos (DoD 1): pass.** All four SVGs in site/assets match the brand book byte for byte. The sha256 values equal the brand-book asset records:
  - horizontal_onlight: bab688ec…
  - horizontal_ondark: f7c11cc5…
  - favicon: fa8787e4…
  - favicon_16: d0cd438b…
  - All 12 pages use the header lockup (light and dark swap), the footer lockup and both favicon links.
  - The only inline SVGs are the legend icons (simple rectangles and diamonds) and the JS diagrams. No mountain or polyline imitates the logo.
  - Topo pattern: a labelled stand-in, as documented in LOGO-MAP.md. This is the accepted gap and is not failed.
- **Positioning (DoD 2): pass.** The home hero and services cover the audit, custom agent teams and automations, internal tools, content and marketing engines, and training and handoff. The Takt app is framed as the packaged offer and labelled "in build".
- **Proof structure (DoD 3): pass.**
  - Six proof pages, grouped on proof/index under the four required types.
  - Each page has one animated system diagram.
  - The animation pauses offscreen. Verified: the caption is frozen while scrolled away.
- **No giveaways (DoD 4): pass.**
  - No prompts, code, repo names, internal URLs or data. The only external URLs are Google Fonts.
  - Every proof page ends with "What this could look like in your business" (labelled "ideas, not past clients") and the copper audit call to action.
- **Banned content (DoD 5): pass.**
  - These searches found nothing anywhere in the site: "AchieveIt", "26 to 12", "700,000", "700k", Lakeland, Polk, Thomas, Florida.
  - Every number on the proof pages traces to the inventory:
    - 13 scheduled tasks
    - 27 seconds
    - 48-hour hold
    - ten agents and six agents
    - 20 to 30 seconds (labelled as an adapted example)
  - The only numbers that don't trace are on app.html (item 5).
- **Responsive and accessibility (DoD 6): one failure (item 1).** I ran Playwright on all 12 pages × 360/1280 × light/dark, which is 48 full-page screenshots, plus reduced motion on nomadio, game-processor and index at both widths.
  - No horizontal overflow on any page.
  - No overlapping or clipped diagram labels (checked by bounding box).
  - No console errors or failed requests, apart from the blocked Google Fonts.
  - The crawl found 24 unique hrefs: all return 200, with no broken anchors.
  - Reduced motion shows a static, fully labelled diagram with a summary caption.
  - Phones get a vertical relayout.
- **Brand (DoD 7): pass.**
  - Paper, Deep Pine and Pine carry the surfaces.
  - Copper is only on the .btn.cta button: Deep Pine label, 19px bold, as the color page requires. There is one per screen. Index and app have two, but they are more than 2,500px apart.
  - Dune is used only for rules and underlines.
  - Fonts are JetBrains Mono and Space Grotesk, with fallbacks in the sandbox.
  - Corner brackets, the survey-sheet plates and the legend are consistent.
- **Selling structure (DoD 8): pass.** Each proof page has:
  - the problem
  - what was built, in the diagram and the facts row
  - numbered steps
  - what stays human
  - "What changed", with honest status labels (Running, Built, Caught, Goal, Pending, Planned, Qualitative)
  - three adapted examples
  - the call to action

## Fixes, prioritized

### Blocking

1. **app.html (via tools/content.py): the "Set up for you. Runs in the background." steps stay three columns at 360px.**
   - The `<ol class="hsteps">` has an inline `style="grid-template-columns:repeat(3,minmax(0,1fr))"`. That overrides the mobile media query, so each step is about 100px wide.
   - Headings break one word per line ("You / approve / what / goes / out") and the body text is a narrow ribbon. See the 360 light and dark screenshots.
   - Fix: remove the inline style, or move it into a class or modifier that the `.hsteps` mobile rule collapses to one column, the same way it already works on index.html.

### Should fix (not blocking, but a careful reader will notice)

2. **proof/video-pipeline.html diagram: the agent count doesn't match the picture.**
   - The page says "six agents", but the diagram draws the storyboard editor ("Story check") and the Reviewer as Automatic check diamonds. Only four nodes use the agent style.
   - Per the inventory, both are agents.
   - Fix: give both the agent node style, and update the say0/alt text ("with two automatic checks"). Alternatively, label them "Storyboard editor agent" and "Reviewer agent" and keep a separate check marker.
3. **"The owner's problem in their words, paraphrased. Not a customer quote." appears under every problem quote.**
   - On nomadio, video-pipeline, advanture-season and command-center the "owner" is Jonathan writing in first person, so "in their words" reads oddly.
   - On reporting-agents it's wrong: that is an employer, not an owner.
   - Fix: use "My words, written for this page." on Jonathan's own projects. Use "The problem as the team described it, paraphrased." on reporting-agents and game-processor.
4. **Diagram text is too small on phones.**
   - At 360px, sub-labels render at about 8px.
   - proof/advanture-season.html is the worst: its chain uses only the middle half of the 294px plate, so even the node titles are about 8px.
   - Fix:
     - Widen the advanture mobile layout, either as two columns like the others or with full-width nodes.
     - Set a minimum rendered label size of about 11px for titles and about 10px for sub-labels on narrow layouts.
     - The mini diagrams on the proof cards (index, proof/index, about) are about 7px at 360. Either enlarge them or treat them as decorative and add `aria-hidden`.

### Minor

5. **app.html: the pricing isn't in the sourced inventory.**
   - Unsourced figures: $99/mo, $249/mo, the $99/mo add-on, the $750 to $1,500 setup, the 3 and 10 user limits, the 14-day trial, and the check-ins at day 7 and day 30.
   - It is clearly labelled "planning numbers, not final" and is offer terms, not a result, so I am not failing it.
   - Confirm it carries over from the approved v1 site or brand decisions. If so, note the source, for example in a SOURCES note next to LOGO-MAP.md. If not, list it as a decision for Jonathan.
6. **proof/game-processor.html, "Unpaid invoices" card: it says "with a button to resend the text", but texting is marked Planned elsewhere on the page.** Fix: "with a resend-text button (texting is planned)".
7. **proof/game-processor.html, problem line: "Customers find out their order is ready when someone remembers to text them" stretches the source.** The source says "after-the-fact texting". Fix: "Customers get after-the-fact texts when an order is ready."
8. **proof/reporting-agents.html, outcome: "Leadership reads one ranked brief each day *instead of separate reports*" claims a before-and-after the inventory doesn't support.** Fix: cut the "instead of…" clause.
9. **proof/nomadio.html, team list: "Performance and lessons: Weekly review of what worked" is listed as a running agent, but its first run is Dec 13.** Fix: add "(new)" or "first run this week", or leave it as is if it ships after Dec 13.
10. **about.html, "No silent failures: A failed or missing run shows up within a day.": the hub lists this as a goal.** Fix: "The goal: a failed or missing run shows up within a day." The same applies to the absolute wording on services and index ("so nothing fails quietly"). Softening it is optional.
11. **services.html: "Agents for drafting, checking, sweeping inboxes and chats…": the proof shows chat sweeps only, not inbox sweeps.** Fix: "sweeping chats and task lists", or keep "inboxes" as an offer, not a claim.
12. **proof/advanture-season.html, outcome "the checklist caught a frame that needed cropping for privacy": the source is a checklist item to crop that frame.** "Caught" is a fair reading. Optionally reword to "the pre-post checklist flagged a frame to crop for privacy before posting".

## Known accepted gap

- The topo pattern is a generated stand-in (assets/topo-standin_*.svg). It is clearly named and documented in LOGO-MAP.md. Swap in the brand file, or an optimised export of it, before publishing.

## Evidence

- Screenshots: /tmp/rv/shots/ (full pages, T_* 360 tiles, S_* 1280 slices, RM-* reduced-motion diagrams). This location is temporary.
- Scripts: /tmp/rv/shoot.js (overflow, label overlap, Copper count and console errors), /tmp/rv/crawl.js (links), /tmp/rv/fs.js (label sizes and offscreen pause).
- The server on port 8765 was stopped.

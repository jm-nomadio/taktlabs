# Product

<!-- impeccable:product-schema 1 -->

<!-- Written 2026-12-21 from CLAUDE.md, the brand book (reference/brand-book/), and the
     proof inventories, which Jonathan has confirmed across earlier sessions. No separate
     interview was held for this file. CLAUDE.md wins where the two ever differ. -->

## Platform

web

## Users
Owners of small, owner-run businesses (outfitters, food producers, service firms,
small software teams) who still do too much by hand: quotes, follow-ups, invoices,
schedules, and reports. They arrive from a referral, a search, or a post, usually on a
phone, and decide in a few minutes whether Takt Labs understands their kind of business
and is worth a free audit.

## Product Purpose
runontakt.com is the marketing site for Takt Labs, an AI consulting and implementation
studio. It shows what we build, how an engagement runs (Audit, Define, Build, Run), and
what it costs, then asks for one thing: a free audit request through the form on
/contact/. Success is a qualified audit request.

Takt Labs is the company. Takt is the product (the app), which must not read as live.

## Positioning
We build the systems for the owner and hand them over: the jobs that eat the week get
done by software that we set up, document, and keep running. The name is the Swiss
clock-face timetable (Taktfahrplan), where every connection is made and nothing is
carried by hand, with a nod to tact and tactical. Not the beat or rhythm meaning.

## Operating Context
- Static Astro site on Cloudflare Pages; the audit form posts to a Pages Function (D1,
  Turnstile, and Brevo).
- Most visitors are on phones. Every page must work at 360px and 1280px, light and dark.
- Jonathan reviews changes on Cloudflare preview deployments, often on a phone.

## Capabilities and Constraints
- Prices are planning numbers and must read that way.
- No analytics, no third-party scripts beyond Turnstile, and a strict CSP
  (public/_headers). New outside hosts go in the CSP.
- Scenes (the animated UI minis) show their finished state without JavaScript, stop
  under prefers-reduced-motion, and keep a pause button.

## Brand Commitments
- Tagline: "Stop doing manual work." Secondary: "Steady pace, higher ground."
- Voice: a capable friend who has done this before. Plain, steady, a little dry. We
  speak as "we", never "I". Always the Oxford comma.
- Logos come only from the kit in src/assets/brand/, unchanged, through Logo.astro.
- Brand core colors, fonts, and the topo pattern are fixed; see DESIGN.md and CLAUDE.md.

## Evidence on Hand
Case studies only from Nomadio, Advanture Season, AchieveIt (always "a B2B software
company", no names or numbers), Polk Wild Game, and the Command Center, and only facts in
reference/build-sources/proof-inventory.md or inventory-b2b.md. There are no
testimonials, client logos, or metrics beyond those files: never invent them.

## Product Principles
1. Show the work running, not claims about it.
2. Plain over clever: an owner should understand every line on first read.
3. One ask per screen: the audit.
4. Honest numbers: planning prices, real proof, nothing that pretends to be live.

## Accessibility & Inclusion
WCAG AA contrast, touch targets of at least 44px, keyboard access, no motion under
prefers-reduced-motion, and every scene readable without JavaScript.

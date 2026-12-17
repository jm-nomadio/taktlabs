# Proof inventory: Takt Labs site v2 (mission m-takt-site-v2)

Researcher, 2026-12-11. Read-only. Every fact has a source tag. Nothing here is a prompt, code, repo name or internal URL meant for the public page. Builder: use the "Public wording" notes, not the source detail.

## Source key

- **[HUB-P:x]**: Command Center hub database, `projects/x`
- **[HUB-T:x]**: hub `tasks/x`
- **[HUB-I:x]**: hub `inbox/x`
- **[HUB-R:x]**: hub `runs/x` (the scheduled-agent health table)
- **[HUB-A:x]**: hub `agents/x` (the agent-team roster)
- **[HUB-M:x]**: hub `missions/x`
- **[TRIG]**: scheduled-task list (list_triggers, read 2026-12-11). Only names, cadence and enabled state are used.
- **[REPO-README]**: README of the Nomadio content repo. **[REPO-VA]**: its `docs/video-agents.md` (dated Dec 8, 2026).
- **[WEB-NOM]**: gonomadio.com homepage, fetched 2026-12-11
- **[ART-POLK]**: artifact "Polk Wild Game: Operations App Spec (Lovable build)" (Claude Doc, dated 2026-11-30)
- **[ART-CAREER]**: artifact "Jonathan Morgan" (executive site draft, updated 2026-12-02)
- **[ART-LIST]**: list_artifacts results (titles only)

Past chats could NOT be read: the tools for searching and reading conversations are not available in this session. See Gaps.

---

## 1. Nomadio: product, a 10-agent marketing team, and a video pipeline

**Public wording:** "A SaaS I built and run: a digital guide product for people who rent out vans, RVs, boats and cabins. A team of scheduled AI agents runs its marketing, and every post waits for my approval."

**What problem**
- Rental owners hand renters PDFs and answer late-night questions. Nomadio replaces that with a mobile guide shared as one link. [WEB-NOM: "Ditch the PDF: Smart rental guides in minutes"; "a beautiful, mobile-friendly guide for their renters"; covers equipment, troubleshooting and driving tips]
- Marketing problem: one founder has to keep a blog, social, LinkedIn and outreach going. The goal is "Blog, social and LinkedIn keep shipping with under 2 hours a week of your time". This is a goal, not a result. [HUB-P:nomadio goals; goals_confirmed false]

**Who it serves**
- Van, RV, boat and cabin rental owners, plus fleet operators and van builders. [HUB-P:nomadio summary; TRIG agent names "Partnerships & Fleet"]
- The product began with Jonathan's own van rental. [ART-CAREER, side projects: "It began with my own van rental and is now a live product with a free trial."]
- The site offers a 14-day free trial with no credit card. [WEB-NOM]

**The parts**

*Marketing agent team.* These are 11 scheduled tasks, all enabled. The Content & SEO Strategist runs twice (weekly and monthly), so there are 10 distinct agents. [TRIG; HUB-R]

| Agent | Cadence (Denver time) |
|---|---|
| CMO weekly brief | Sun 2:35pm |
| Content & SEO Strategist (weekly plan) | Fri 1:13pm |
| Content & SEO Strategist (monthly SEO audit) | Monthly on the 1st, 10:41am |
| Blog Writer | Mon and Thu 11:47am |
| Editor | Mon and Thu 1:37pm |
| Social (makes drafts from the approved weekly plan) | Daily 10:19am |
| LinkedIn & Founder Voice | Tue 8:52am |
| Partnerships & Fleet | Sun 5:26pm |
| Market Intel | Monthly on the 3rd, 9:34am |
| Chief of Staff Monday digest | Mon 6:22am |
| Performance and Lessons | Sun 1:08pm (new; first run Dec 13) |

- Count mismatch: the executive site draft says "Nine scheduled agents help with the marketing" (as of Dec 2). [ART-CAREER] The hub now says "Ten scheduled agents run the marketing." [HUB-P:nomadio] Use "ten" or "a team of about ten".

*Blog pipeline.* Automated steps run in the repo:
- Cover image generation, with two options per post
- Automated checks: required fields, SEO length limits, banned phrases, minimum word count
- Sending the post to the product as a Draft
- An hourly publish step that does nothing until an auto-publish switch is turned on
- Hold controls for one post or for all posts
[REPO-README]

*Six-agent video pipeline:*
1. Strategist
2. Scriptwriter
3. Storyboarder
4. Storyboard editor (PASS, REVISE or RESTRATEGIZE)
5. Producer, who triggers the render
6. Reviewer (SHIP, REWRITE, RESTRATEGIZE or FIX RENDER)

After the Reviewer, a video goes to Jonathan. [REPO-VA]

The render produces:
- a vertical reel
- a cover frame
- a caption
- word-timed captions
- a QA report covering "QA checks, shots still needed, and the script"

[REPO-README]

**The flow**

Blog:
1. The Strategist keeps a rolling editorial calendar. The CMO picks a weekly theme and assigns the work. [TRIG names and cadence; the README says the Strategist reads the weekly search data]
2. The Blog Writer drafts posts and opens them for review. Two cover images and the automated checks run on their own. [REPO-README steps 1 and 2]
3. The Editor agent edits, picks a cover or asks for a new one, then merges. Otherwise it leaves the post open and "tells Jonathan why". [REPO-README step 3]
4. Merging sends the post to Nomadio as a Draft with publish_after set 48 hours out. [REPO-README step 4]
5. Posts go live only if Jonathan has switched on auto-publish. Otherwise they "sit in Nomadio as Drafts and Jonathan publishes them himself". He can also "hold" any post. [REPO-README "Turning automatic publishing on" and "Holding posts"]

Video:
1. Strategy picks a pain point from the pain library.
2. Script, storyboard and edit follow, with up to two trips back per stage, then the agents "stop and ask Jonathan". [REPO-VA]
3. Rendering starts only after the storyboard editor's PASS. [REPO-VA]
4. The Reviewer checks the render report, frames and caption. [REPO-VA]
5. The Social agent makes drafts in the social scheduler. These are "drafts only; Jonathan taps post". [REPO-VA "Running it"]
6. The Reviewer cannot hear audio, "so Jonathan listens to every video before it posts". [REPO-VA "Not built yet"]

**Automated vs. human approval**
- Automated:
  - drafting, editing, covers and validation [REPO-README]
  - story checks: stage order, the brand named by the fifth beat, no unverified claims, title length [REPO-VA]
  - render QA report [REPO-README]
  - a failed voice step opens a pipeline-failure issue instead of falling back [REPO-VA]
- Human gates:
  - weekly plan approval. Since Dec 9 the Social agent "only makes posts from an approved plan". [HUB-T:t-nom-pr52; HUB-R Social note]
  - publishing posts, unless he turns on auto-publish [REPO-README]
  - tapping post on every social draft, and listening to every video [REPO-VA]
  - sending all outreach emails himself. The Partnerships & Fleet agent drafts only. [HUB-R and TRIG name; the public wording is supported by "I approve anything that goes out" in ART-CAREER]
  - new taglines: agents may only add "proposed" ones [REPO-VA]

**Tools, high level**
- Product: Lovable, Supabase, Stripe, Cloudflare, Claude [ART-CAREER]
- Content pipeline: Claude agents on a schedule, GitHub Actions, an image model for covers, text-to-speech voice, a video renderer [REPO-README; REPO-VA]
- Social drafts: Buffer [REPO-VA "Buffer drafts"]
- Search data: weekly Google Search Console exports [REPO-README]

**Real outcomes (with source)**
- First video made end to end by the agents: 27 seconds, all render checks pass, not posted yet. [HUB-I:i-20261209-video; HUB-T:t-nom-video-1209]
- Blog posts shipped by the agents: the Editor merged two posts on Dec 10, and both are set to auto-publish after Sat Dec 12 unless held. [HUB-I:i-20261211-nom-blogs] PRs #33, #34 and #36 merged Dec 8. [HUB-I:i-20261210-prs-merged]
- Honest friction worth showing:
  - render failures show up as pipeline-failure issues (#49 and #50) and are tracked [HUB-I:i-20261209-pipe49 and pipe50]
  - the project health was red on Dec 10 [HUB-P:nomadio]
- Revenue, customers, traffic and time saved: **none confirmed**. The goal "first paying owners and one fleet customer by Mar 31" is not confirmed as met. [HUB-P:nomadio]
- Do not use page-speed numbers (score 57, LCP 8.2s). They are a problem to fix, not proof. [HUB-P:nomadio goals]

---

## 2. Advanture Season: a family outdoor content brand

**Public wording:** "A family outdoor content brand with a review-first reel workflow, a weekly AI performance review, and strict privacy rules for the kids."

**What problem:** keep a family content account posting and learning, without hours of analytics work and without exposing the kids. [HUB-P:advanture summary and goals; ART-CAREER side projects]

**Who it serves:** a Colorado family's Instagram and TikTok account. [HUB-P:advanture: "Family outdoor account on Instagram and TikTok"]

**The parts**
- Weekly review agent: "Advanture Season weekly review", Sundays 5:47pm, enabled. [TRIG; HUB-R]
- Daily sweep agent: "Advanture Season chat sweep", daily at 6:32am, self-scheduling. It pulls decisions and tasks from the project chats into the hub. [TRIG; HUB-R:sweep-advanture; HUB-I:i-2026-12-09-adv-sweep-setup]
- Reel workflow:
  - a shared skill "reel-editing-workflow" (review-first editing for Nomadio and Advanture Season), now saved [HUB-P:skills]
  - a storyboard artifact for the Christmas tree reel [HUB-P:advanture links]
- Lead magnet flow: a PDF guide on Beacons and a ManyChat keyword "TREE" that sends the guide by DM. [HUB-P:advanture; HUB-I:i-2026-12-09-adv-tree-decisions]
- Brand assets: a media kit and a website concept. [ART-LIST: "AdvantureSeason Media Kit", "AdvantureSeason Website Concept"]

**The flow** (put together from hub records)
1. Storyboard the reel. [HUB-P:advanture links]
2. Edit the reel, then review it before posting. The Christmas tree reel "final cut reviewed Dec 8 (1080x1920, 30s, music in)". [HUB-T:t-adv-tree]
3. Pre-post checklist:
   - publish the ManyChat flow and test it
   - check the guide link
   - crop "the slice of a child's face in the last frame"
   [HUB-T:t-adv-tree]
4. Jonathan posts in a chosen slot. [HUB-T:t-adv-tree]
5. On Sunday the review agent pulls the numbers, compares them to baselines and suggests one thing to try next week. It is read-only. [TRIG name and cadence; HUB-R]

**Automated vs. human**
- Automated: the weekly performance review and the daily chat sweep. [HUB-R]
- Human:
  - editing decisions and posting [HUB-T:t-adv-tree]
  - privacy defaults: 11 proposed defaults are "still unconfirmed", so Jonathan must decide them [HUB-T:t-adv-privacy-defaults]

**Privacy rules (public, high level):**
- Keep kids' faces and names off camera. [HUB-P:advanture goals]
- "strict privacy rules for the kids" [ART-CAREER]
- Do not list specifics beyond this until Jonathan confirms the defaults. [HUB-T:t-adv-privacy-defaults]

**Tools, high level:** Claude, Metricool, Canva, Lovable [ART-CAREER], plus ManyChat and Beacons [HUB-P:advanture]

**Real outcomes**
- "It's passed 700,000 lifetime views" [ART-CAREER, executive site draft]. **Needs Jonathan to confirm it is OK to use on Takt.**
- A best-ever post figure exists in the review agent's setup. It is not used here because the brief limits scheduled-task use to names and cadence. Ask Jonathan if he wants a top-post stat.
- Recent posting is irregular. The last posts per Metricool were Oct 9 and Oct 17. [HUB-P:advanture] Don't imply a steady cadence.
- Time saved: none confirmed.

---

## 3. AchieveIt (employer): keep generic, no names, no numbers

**Public wording:** "Inside a B2B software company where I run operations and marketing: reporting agents with a reviewer that checks every finding, a quote builder that replaced a sales spreadsheet, a daily cash forecast, and one shared set of KPI definitions." Do not name the company on the public site without Jonathan's approval. That is a mission approval gate. [HUB-M:m-takt-site-v2 approval_gates]

All facts below come from Jonathan's own public-facing draft, [ART-CAREER] "What I build with AI". **Excluded on purpose:**
- the "26 to 12" backtest stat (Jonathan asked to stop using it) [HUB-M spec; HUB-T:t-career-elevenlabs notes]
- every revenue, pipeline and ARR number
- client and sector names
- system names such as the CRM and SEO tool

**What problem:** leadership needs trustworthy daily numbers, and sales needs consistent pricing, without people stitching spreadsheets together by hand. [ART-CAREER: "I build agents and internal apps for the work nobody enjoys doing by hand. Each one starts as a manual job with a rule about who approves the result."]

**The parts**
- *Finance monitoring agents:* read-only agents covering receivables, recurring revenue, payables and cards, and the books. "A reviewer checks every finding", and they produce "one daily brief to leadership". Rails:
  - read-only
  - never writes to a system of record
  - named approvers
  - rule changes go through review
  [ART-CAREER]
- *Marketing agent team:* "One orchestrator and six specialists": content and social, SEO, paid media, website and conversion, marketing ops, and product and customer marketing. They share "One KPI table: the same definition of a lead, an opportunity, and a win" and clear source rules. A person approves what goes out. [ART-CAREER]
- *Daily cash forecast:* "Runs every morning. A person approves the month-end baseline before it's published." [ART-CAREER]
- *Pricing and quote builder:* "I replaced a sales spreadsheet with a web app that prices each package, models reseller margins, and creates quote links reps can share." [ART-CAREER]
- *Shared KPI definitions:* "I run the planning cycle, the quarterly cadence, and the KPI definitions, so every team measures things the same way." Also "Define it first". [ART-CAREER]
- Also on the draft, optional: a contract review rule set (advisory), a self-updating recurring-revenue bridge, and business rules taught to Claude. [ART-CAREER]

**The flow: cash forecast** [ART-CAREER diagram]
1. Pull from accounting, CRM and card spend.
2. Check that every source has the same date.
3. Tie the model to the ledger.
4. Log yesterday's actuals against the forecast.
5. Post a summary to the finance channel.
6. A person approves the baseline.

**The flow: finance agents** [ART-CAREER diagram]
1. Specialist agents each watch one area.
2. A reviewer agent checks every finding.
3. One ranked daily brief goes to leadership.

**Automated vs. human**
- Monitoring, reconciliation checks and drafting the brief are automated.
- People approve the baseline and anything that goes out. Approvers are named.
- "A watchdog flags any failed run, and a one-line rollback is ready." [ART-CAREER]

**Tools, high level:** Claude, Claude Code, Python, scheduled routines, Lovable, Supabase, a CRM [ART-CAREER]. For public use, say "the company's accounting system, CRM and chat".

**Real outcomes:** **none to use.** Every number on [ART-CAREER] is either excluded (the 26 to 12 stat) or internal and confidential. Use qualitative wording only, labelled as such. Any metric needs Jonathan's sign-off. [HUB-M approval_gates]

---

## 4. Polk Wild Game: operations app for a game meat processor

**Public wording:** "An operations app for a family-run game processor: a drop-off form with live price estimates, a butcher queue and time clock, and owner screens for unpaid invoices and pay. Built in a low-code tool, plus a website."

**What problem:** "One web app replaces the paper drop-off form, the paper time sheets and the after-the-fact texting." [ART-POLK Overview]

**Who it serves:** a game meat processing shop in Lakeland, Florida, run by Thomas. It is family help, not a paying client. [HUB-P:polk: "Website, drop-off form and staff time and order app for Thomas's processing shop in Lakeland"; area "Family help"] Don't name Thomas on the public site.

**The parts (screens)** [ART-POLK Screens]
1. Customer drop-off form. It needs no login, works on a phone or a counter tablet, and shows a live estimate "labeled as an estimate".
2. Butcher queue and order detail. Butchers claim an order, enter final weights per cut, and press Finalize to lock the weights and create the invoice.
3. Time clock. Butchers enter a PIN, clock in and out on a shared tablet, tick cleaning duty, and see today's animal count.
4. Owner screens:
   - unpaid invoices with a resend-text button
   - pay-period report per butcher
   - shift approval and CSV export
   - price list editor
   - a dashboard

There is also a website. [HUB-P:polk; live site link exists, do not publish its URL without OK]

**The flow** (order lifecycle) [ART-POLK]
1. The customer fills the drop-off form and sees an estimate.
2. The front desk checks the animal in and gives it a tag number.
3. A butcher claims the order. Animal counts are credited automatically, "so nobody writes counts on a sheet".
4. The butcher enters real weights, and the invoice is calculated with the same formula as the estimate.
5. The app texts the customer. Payment happens by tap to pay, and the order is marked paid.
6. The customer picks up and the order closes.

**Automated vs. human**
- Automated:
  - live estimates
  - invoice math
  - animal counts per butcher
  - pay report totals
  - texts, planned
- Human:
  - the butcher presses Finalize
  - "edits after that need owner approval"
  - the owner approves timesheets and edits prices
  [ART-POLK]

**Tools, high level:**
- Lovable, a Supabase backend, phones and tablets [ART-POLK]
- planned: Twilio texting and the QuickBooks tap-to-pay workflow [ART-POLK]

**Real outcomes:** **none confirmed.**
- Status: Thomas has not yet tried it on real orders. The goal is "Thomas tries it on real orders this season". [HUB-P:polk goals]
- The next step is waiting on the shop build before sending Thomas an intro. [HUB-T:t-polk-send]
- Label the page "built, in pilot" at most. Jonathan should confirm the status.

---

## 5. The Command Center: personal chief of staff plus an agent team

**Public wording:** "My own operating system: a chief-of-staff agent that reads my work every morning, tracks every project, checks that every scheduled agent actually ran, and hands multi-step jobs to a small agent team (lead, researcher, builder, reviewer) that stops at approval gates."

**What problem:** many projects and about 20 scheduled agents. Things break silently and decisions get lost in chat history. Goal: "Nothing fails silently: every failed or missing run shows up within a day." [HUB-P:hub goals]

**Who it serves:** Jonathan, a one-person operator running several businesses. [HUB-P:* across all projects]

**The parts**
- Hub page with these collections: projects, tasks, inbox, runs (agent health), missions, messages, agents. [HUB collections; ART-LIST "Command Center"]
- Scheduled agents [TRIG; HUB-R]:

| Agent | Cadence |
|---|---|
| Chief of Staff morning brief | Daily 7:09am |
| Chief of Staff chat sweep | Daily (re-arms itself; about 6:41am) |
| Nomadio chat sweep | Daily (self-scheduling) |
| Advanture Season chat sweep | Daily (self-scheduling) |
| Mission runner (Lead) | On demand |
| Mission watchdog | Every 4 hours, 9am to 9pm |

- Agent roster [HUB-A]: Chief of staff, Lead, Researcher (read-only), Builder (drafts and private artifacts only), Reviewer (read-only, checks work it did not make), plus project workers for Nomadio and Advanture Season. The project workers are "not set up yet".

**The flow**
1. Each morning, the chat sweeps pull decisions, new tasks and finished items from recent chats into the hub. [HUB-R:cos-chat-sweep and sweep-*; HUB-I:i-2026-12-09-adv-sweep-setup]
2. The morning brief checks every scheduled agent's last run and marks it green, yellow or red. [HUB-R records with health and notes, e.g. "Looks like a leftover test. Approval to turn it off is in Tasks."]
3. It ranks the day's top three and proposes missions for multi-step work. A brief goes to Jonathan's phone. [HUB-A:chief-of-staff role; HUB-R morning brief note "Updates the hub and sends your brief."]
4. When a mission is approved, the Lead plans it and assigns the Researcher, Builder and Reviewer. The Reviewer passes the work or sends it back. [HUB-A; HUB-M:m-takt-site done_items "Reviewer passed"]
5. Anything outward-facing hits a gate. Examples: publishing, buying a domain, using a metric. Jonathan approves before it happens. [HUB-M:m-takt-site and m-takt-site-v2 approval_gates]
6. The watchdog restarts stalled missions. [HUB-R:mission-watchdog note "Restarts stalled missions."]

**Automated vs. human**
- Automated: sweeps, health checks, ranking, drafting, and the research, build and review loop.
- Human:
  - approving missions and gates
  - approving changes to other agents' prompts [HUB-T:t-hub-bridges, "It changes their prompts, so it needs your OK"]
  - turning off scheduled tasks [HUB-T:t-hub-testtask, needs_approval]

**Tools, high level:** Claude scheduled tasks, an artifact database as the hub, GitHub (read-only checks), Claude Docs and artifacts. [HUB-R; TRIG]

**Real outcomes**
- The hub was "created and seeded from your chats, artifacts, GitHub and 13 scheduled tasks" on Dec 8. [HUB-I:i-setup]
- First mission (m-takt-site): it produced a private site draft that "passed review after one round of fixes" and handed eight decisions to Jonathan. [HUB-I:i-20261211-takt-site; HUB-M:m-takt-site]
- Mission runner "Unattended test passed". [HUB-R mission runner]
- It caught real problems. Examples:
  - flagged open pipeline failures [HUB-I:i-20261209-pipe49]
  - predicted that the Social agent would stall without an approved plan [HUB-I:i-20261210-pr52]
  - flagged a leftover test task [HUB-R]
- Time saved or other metrics: **none confirmed**. The hub is days old.

---

## 6. Optional

**6a. Executive personal site (jonathandmorgan.com rebuild)**
- Status: a draft exists as a private artifact. The goal is "New site live on your domain by Jan 15". Hosting is not yet chosen. [HUB-P:career; HUB-T:t-career-host; ART-CAREER]
- What it shows: a scope map, a career "staircase", animated workflow diagrams of AI builds, a podcast section, and the tools used. [ART-CAREER]
- Could appear as a "personal site and diagrams" proof, but it is mainly a job-search asset. **Recommendation: skip as a proof page.** Use it as a source for the About page only. Note that it names AchieveIt and gives numbers, so do not copy those.
- Outcomes: none.

**6b. PTA order-tracking sheet automation**
- **Not sourced.** The hub mentions only "PTA flyers and decks" under Home, family and PTA, plus a "PTA toolkit" idea. [HUB-P:home; HUB-P:ideas] No artifact matches "PTA". [ART-LIST] **Do not build this page.**

---

## Scheduled-task facts the lead asked for

- **Mission workers:** no "Nomadio mission worker" or "Advanture Season mission worker" exists. The full trigger list was read: 18 tasks over 4 pages. [TRIG] The hub roster says both are "not set up yet". [HUB-A:nomadio-worker; HUB-A:advanture-worker] So the Nomadio product knowledge base and Advanture Season's best-performing formats could not be pulled.
- **Other tasks:** "TEST repo and project access" (daily 12:40pm) is a leftover test. Do not cite it. [HUB-R]

## Claims to confirm with Jonathan before going public
1. Advanture Season "700,000 lifetime views" (from his executive site draft).
2. Nomadio agent count: say "ten" and drop "nine".
3. Whether AchieveIt may be named, or only described as "a B2B software company where I run operations". Use no numbers either way.
4. Polk Wild Game status ("built; owner pilot pending"), and whether to show the shop's name and town.
5. Whether to show the first agent-made Nomadio video, and the blog posts the agents shipped, as examples.

# B2B proof inventory (anonymized employer work)

Researcher, 2026-12-11. Source: artifact "AchieveIt proof source notes (private)", slug b430f725-608b-4d07-9235-730d62b5a2cb. Tags like [N1 How it works] point to a section of that artifact (N1 = section "1. Daily cash flow forecasting agent").

**Rules applied**
- Qualitative content only. Nothing from any "Numbers to confirm before sharing" block.
- The 26 to 12 stat is excluded.
- The company is called "a B2B software company".
- No client names, internal data or system names. Named tools in the notes are made generic: accounting system, CRM, spend platform, document store, team chat, work board.
- Skipped:
  - in-build: Renewal uplift advisor (N7)
  - minor items: Finance request intake app (N5), Commission distribution assistant (N9), CRM revenue automations (N10), Operations tracker (N11)
- Every entry needs Jonathan's wording confirmation before going public. The notes say "confirm each before publishing" [Header].

---

## 1. Daily cash forecasting agent

**Problem:** The cash forecast was a large spreadsheet rebuilt and checked by hand. Leadership often saw a forecast that was already out of date or didn't match the books. [N1 Business problem]

**Who it serves:**
- Finance leadership and the CEO.
- AP and AR staff, who get exceptions assigned to them.

[N1 Who used it]

**Parts:**
- Overnight data feeds from the accounting system, CRM and spend platform into a forecast workbook
- A forecast agent
- A second, exception-triage agent
- A midday watchdog
- A dated snapshot history
- A chat summary, a weekly variance report and a month-end comparison

[N1 How it works; N1 Checks]

**Flow:**
1. Overnight feeds pull cash, receivables, payables and bills. [N1 step 1]
2. A freshness check confirms every source has the same as-of date. If a feed is stale, the run holds and retries instead of publishing bad numbers. [N1 step 2]
3. Tie-out. The agent reconciles opening cash to the books, logs yesterday's actuals against the forecast line by line, and saves a dated snapshot. [N1 step 3]
4. A triage agent proposes a likely cause and an owner for each alert. It escalates only the items that need a decision. [N1 step 4]
5. At month-end, a named finance leader approves the new baseline. Nothing is published as the base case without that approval. [N1 step 5]
6. Output: a short daily chat summary, a weekly forecast-vs-actual report by line, and a month-end comparison. [N1 step 6]

**Automated vs. human:**
- Automated: feeds, freshness check, reconciliation, logging and triage.
- Human: baseline approval. Re-runs on demand can be triggered only by approved people, and only for that day's forecast.

[N1 steps 4 and 5; N1 Checks]

**Safeguards:**
- Every run stops on stale data instead of guessing.
- Every run reconciles to the books.
- A watchdog alerts a person if the morning run didn't publish.
- Snapshots are append-only.
- Model changes go through logged change control, with a rollback switch.
- An automated test suite runs before any code change is merged.

[N1 Checks]

**Tools, high level:** accounting system, CRM, spend platform, a shared workbook, team chat, AI agents on a schedule. [N1 step 1, generalized]

**Outcomes (qualitative):**
- A reconciled forecast every morning without anyone rebuilding it.
- Misses are measured by line every week, so assumptions improve.
- Data problems surface as specific, assigned items.

[N1 Outcomes]

**Small-business version:** a morning agent that pulls accounting and bank data, updates a 13-week cash view, and texts the owner only when something looks off. [N1 For a small business]

---

## 2. Finance agent team (receivables, revenue, payables, close)

**Problem:** Billing errors, missed invoices and revenue-tracking gaps were found late, at month-end or by a customer. A small finance team had no time to cross-check the CRM, billing and the books daily. [N2 Business problem]

**Who it serves:**
- The finance leader and the CEO, who read the daily brief.
- The outsourced accounting team, which gets the questions. Keep it unnamed.

[N2 Who used it]

**Parts:**
- receivables monitor
- recurring-revenue reconciler
- payables and card-spend monitor
- close controller
- bookkeeping reviewer
- second-opinion reviewer
- daily brief writer
- reply-triage agent

[N2 Agents]

**Flow:**
1. Read-only access to the CRM, accounting system, spend platform and payroll data. [N2 step 1]
2. Each specialist compares two systems that should agree. Example: a renewal that was won but never invoiced. [N2 step 2]
3. Each finding is tagged Explained, Likely cause or Unexplained. "Explained" requires that the money ties out and the invoice is paid. [N2 step 3]
4. A reviewer agent re-checks "likely cause" items against fresh source records each morning. [N2 step 4]
5. One ranked daily brief goes to a private chat channel. When people reply, a triage agent checks their claim against the records before closing the item. [N2 step 5]
6. Output: the brief, a findings workbook per area, and a decision log. [N2 step 6]

**Automated vs. human:**
- Automated: monitoring, classification, review and the brief.
- Human: people read and respond to the brief. Named people approve. Rule changes go through a reviewed change request.

[N2 step 5; N2 Checks]

**Safeguards:**
- Read-only. The agents never write to any system of record.
- They never email or contact customers, vendors or resellers.
- Every agent was backtested on historical data before going live.
- Agents can't edit their own instructions.
- Every run is archived.

[N2 Checks]

**Tools, high level:** CRM, accounting system, spend platform, payroll data, team chat, AI agents. [N2 step 1, generalized]

**Outcomes (qualitative):**
- Gaps surface within a day instead of at month-end.
- Leadership reads one ranked list.
- "Backtesting sharply cut false alarms before launch, so the team trusts what gets flagged."

[N2 Outcomes] Use only that qualitative line. The backtest figures are excluded.

**Small-business version:** an agent that checks each morning that everything sold yesterday was invoiced, and that every overdue invoice has a follow-up. [N2 For a small business]

---

## 3. Marketing agent team with a CMO strategist

**Problem:** A small marketing team couldn't keep up with reporting, attribution cleanup, SEO monitoring and campaign analysis while also doing the marketing. Monthly reviews started with pulling numbers. [N3 Business problem] The notes say "three-person". Say "small".

**Who it serves:**
- The head of marketing and the marketing director, who approve.
- Marketing specialists, who review.

[N3 Who used it]

**Parts:**
- Specialists: marketing ops (KPIs, attribution, budget), SEO, paid media, website and conversion, content, product marketing, customer stories, and project management.
- A health monitor.
- An "Ask the CMO" Q&A agent.
- A CMO strategist that combines everyone's work into one brief.

[N3 Agents] Don't publish the agent count. It is under "Numbers to confirm".

**Flow:**
1. A daily feed brings CRM, web analytics, search, ad and social data into one read-only workbook. [N3 step 1]
2. Every agent loads a shared rulebook first. It covers the ideal customer profile, KPI definitions, funnel stages, attribution rules, goals, brand voice, and which source wins when two disagree. [N3 step 2]
3. Specialist work:
   - a light daily watch that posts only on breaks
   - monthly prep packs
   - the ops agent checks every new opportunity against the attribution rules

   [N3 step 3]
4. The CMO strategist reads every agent's output, resolves conflicts, ranks the top 3 priorities for the week, and keeps an open-items log. [N3 step 4]
5. Recommendations go to named owners on a work board to accept, decline or park. Only named approvers approve content, ad or website changes. [N3 step 5]
6. Output: one Monday brief with each agent's pack in the thread, plus monthly review packs and alerts. [N3 step 6]

**Automated vs. human:**
- Automated: the agents start read-only and recommend-only. "Autonomy is earned step by step."
- They never publish, spend money, or contact prospects or customers.
- Humans approve every change.

[N3 Checks; N3 step 5]

**Safeguards:**
- Every finding carries its evidence: source, record, value and as-of date.
- A stale source blocks only the findings that depend on it.
- Email, form and web text is treated as data, never as instructions.
- Agents can't change their own rules.
- Before launch, the numbers were validated against the team's own reports.

[N3 Checks]

**Tools, high level:** CRM, web analytics, search and SEO tools, ad platforms, social, a work board, team chat. [N3 step 1, generalized]

**Outcomes (qualitative):**
- Reviews start from findings, not data pulls.
- Attribution cleanup moved from a monthly manual task to a daily check.
- Decision-makers read one ranked weekly brief.

[N3 Outcomes]

**Small-business version:** a weekly "marketing manager" brief covering which channel brought real leads, what broke on the website, and three things to do this week. [N3 For a small business]

---

## 4. Pricing and quote builder

**Problem:** Reps priced deals in a complex spreadsheet. Tier, term and reseller pricing came out inconsistent, and quotes were hard to share. [N4 Business problem]

**Who it serves:** account executives, plus an admin view for sales ops. [N4 Who used it]

**Parts:**
- rep input form
- pricing engine with a central rate card
- admin panel
- shareable branded quote

[N4 How it works]

**Flow:**
1. The rep enters the package, the number of users, the term and any reseller. [N4 step 1]
2. The engine applies volume tiers, term discounts and reseller margin models from the rate card. [N4 step 2]
3. Only approved discounts apply automatically. Anything else shows as a visible special price. [N4 step 3]
4. Sales ops maintains rates, discounts and margins in an admin panel, not in code. [N4 step 4]
5. The output is a saved quote with a shareable, branded link. [N4 step 5]

**Automated vs. human:**
- Automated: pricing math and approved discounts.
- Human: special prices are visible exceptions, and admins own the rate card.

[N4 steps 3 and 4]

**Safeguards:**
- One central rate card.
- Internal discount logic is hidden from customer views.
- Pricing settings are admin-only.
- Fixes are tested against known pricing scenarios.

[N4 Checks]

**Tools, high level:** a web app. The notes name no tools. The earlier inventory says "Lovable, React, Supabase" from the executive site draft. Use "a web app" or a generic low-code stack.

**Outcomes (qualitative):**
- Reps produce consistent quotes in minutes without editing a spreadsheet.
- Pricing rules live in one place that sales ops can update.

[N4 Outcomes] Usage and error reduction were never measured. [N4 Numbers]

**Small-business version:** a quote builder with the price list built in, so every estimate is consistent and can be sent as a link. [N4 For a small business]

---

## 5. Business-rules knowledge layer (shared definitions)

**Problem:** General AI tools answered questions about company data wrongly. They used the wrong revenue definition, misread confusingly named fields, and filled gaps with guesses. [N6 Business problem]

**Who it serves:** leadership, RevOps, finance and marketing. Every agent above also loads it. [N6 Who used it]

**Parts:**
- written definitions
- a reconciliation of those definitions against the live CRM schema
- confidence tags
- a reusable AI skill

[N6 How it works]

**Flow:**
1. Write down how sales, recurring revenue, churn and renewals are counted. [N6 step 1]
2. Compare each rule with how the data is actually stored, and document the traps. [N6 step 2]
3. Tag every fact Confirmed, Inferred or Public. Gaps are written as "not established" instead of guessed. [N6 step 3]
4. Corrections from leadership update the rules. [N6 step 4]
5. Output: a skill any agent or analyst loads before answering a question about the business. [N6 step 5]

**Automated vs. human:** agents apply the rules automatically. People author the rules and correct them. Every wrong answer is traced back to a missing rule, and that rule is added. [N6 steps 4 and 5; N6 Checks]

**Safeguards:** testing by correction, and confidence tags on every rule. [N6 Checks]

**Tools, high level:** AI skill file, CRM schema. [N6, generalized]

**Outcomes (qualitative):**
- Answers about pipeline, revenue and retention use the company's real definitions.
- An error caught once stays fixed for every agent.

[N6 Outcomes]

**Small-business version:** a one-page "how we count things" file the AI reads first, so its answers match the books. [N6 For a small business]

---

## 6. Sales forecast simulator (optional; well sourced)

**Problem:** Annual sales forecasts were single-number guesses with no sense of how likely they were. [N8 Business problem]

**Who it serves:** the executive team, for annual planning. [N8 Who used it]

**Parts:**
- historical deal data
- the shared "sale" definition from the knowledge layer
- a simulation engine
- an interactive dashboard

[N8 How it works]

**Flow:**
1. Several years of won and lost deals, the open pipeline by stage, and the opportunity creation rate from the CRM. [N8 step 1]
2. Apply the company's definition of a sale. [N8 step 2]
3. Run thousands of simulated years from historical win rates, deal sizes and pipeline creation. [N8 step 3]
4. List every assumption so leadership can challenge it. [N8 step 4]
5. Output: a dashboard with low, base and stretch scenarios, each with its likelihood. [N8 step 5]

**Automated vs. human:**
- Automated: the simulation.
- Human: leadership challenges the assumptions and decides the plan.

[N8 step 4]

**Safeguards:**
- Read-only CRM access.
- Every assumption is stated.
- The forecast is checked against prior-year actuals.

[N8 Checks]

**Tools, high level:** CRM data, a simulation model, a dashboard. [N8, generalized]

**Outcomes (qualitative):**
- Planning moved from one number to ranges with likelihoods.
- It shows which levers matter most, such as win rate versus pipeline volume.

[N8 Outcomes] Don't use the simulation count or the scenario count. [N8 Numbers]

**Small-business version:** take last year's sales and current leads, and get a realistic low, likely and best case for next year. [N8 For a small business]

---

## Conflicts with the current inventory, section 3 (from the executive site draft)

1. **Reviewer scope.** Section 3 says "a reviewer checks every finding". The notes say the reviewer re-checks the "likely cause" items each morning [N2 step 4; N2 Checks]. Change the wording to "a reviewer agent re-checks uncertain findings against the source records".
2. **Finance team makeup.** Section 3 lists four watch areas: receivables, recurring revenue, payables and cards, and the books. The notes add a close controller, a second-opinion reviewer, a brief writer and a reply-triage agent, which checks people's replies against the records [N2 Agents; N2 step 5].
3. **Marketing team shape.** Section 3 says "one orchestrator and six specialists" (content and social, SEO, paid media, website, marketing ops, product marketing). The notes list more roles: customer stories, project management, a health monitor and "Ask the CMO" [N3 Agents]. Use "a team of specialist agents" and drop the "six".
4. **CMO role.** Section 3 says the CMO agent "sets the brief and routes the work". The notes say the CMO strategist combines outputs, resolves conflicts, ranks the top 3, and keeps an open-items log [N3 step 4]. It synthesizes; it doesn't route.
5. **Cash forecast flow.** Section 3 has 5 steps plus approval. The notes add a stale-data hold and retry, a separate exception-triage agent, and approval-limited re-runs [N1 steps 2 and 4; N1 Checks]. This is an addition, not a contradiction. Update the diagram.
6. **Quote builder tools.** Section 3 cites "Lovable, React, Supabase". The notes name no tools [N4]. This is not a contradiction. Keep the public page tool-agnostic.
7. **Section 3 says "Outcomes: none to use."** The notes now provide approved-style qualitative outcomes for every entry. Use those, labelled as qualitative.

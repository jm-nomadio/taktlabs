# Live vs local source text diff

Baseline: tools/b2b.py + tools/content.py (built with the original tools/build.py into /tmp/orig/site, text extracted, compared to live version 1797051395-2828).
Note: the current site/ folder is a newer "how hands-on" (build3/v3data) variant; live is NOT based on it. Live matches the b2b.py/content.py source except for the items below. In the lists, "local" = b2b.py/content.py text, "live" = live text.

## NEW PAGE: proof/reporting-agents.html (B2B hub) - see hub-page.md

## index.html (home), the featured tile (cash-forecast tile replaced by hub tile)
- href local: proof/cash-forecast.html -> live: proof/reporting-agents.html
- title local: `Daily cash forecasting agent` -> live: `Agent systems for a B2B software company`
- line local: `A reconciled forecast every morning. Stale data stops the run, and a named person approves the baseline.`
  live: `Shared business rules, cash, finance and marketing agents, and a quote app. People make every decision.`
- link text local: `See how it works` -> live: `See all five systems`

## proof/index.html
- ADDED a new tile (before the other B2B tiles, after the first tile group item 1): href `../proof/reporting-agents.html`, industry `B2B software`, title `Agent systems for a B2B software company`, line `Shared business rules, cash, finance and marketing agents, and a quote app. People make every decision.`, link `See all five systems`. The five individual B2B tiles remain unchanged.
- Marketing tile line (TILES_B2B['mkt'])
  local: `Specialist agents report up to a strategist that ranks the top three. Owners decide.`
  live: `Specialist agents report up to a strategist that ranks the priorities. Owners decide.`

## about.html
- same marketing tile line as above (local "ranks the top three" -> live "ranks the priorities").

## All five B2B pages: breadcrumb
- local: `Proof / <Group>` -> live: `Proof / ` then a link to reporting-agents.html reading `B2B software company / <Group>` (breadcrumb gains a "B2B software company" level linking reporting-agents.html).
- dek: local `Built inside a B2B software company where I run operations and marketing. ...` -> live `Built inside a B2B software company. ...` (rest of each dek unchanged) on all five pages.
- tblock Status: local `In daily use` / `In use` -> live `Built for internal use` on all five.

## proof/cash-forecast.html
- Who it serves: local `Finance leadership and the CEO; AP and AR staff` -> live `Finance leadership; the people who own each exception`
- steps: local `Output: a short daily summary in team chat, a weekly forecast-vs-actual report by line, and a month-end comparison.` -> live `Output: a short daily summary in team chat and a weekly forecast-vs-actual report by line.`
- local `A stale feed holds the run. A midday watchdog alerts a person if the morning forecast didn't publish.` -> live `A stale feed holds the run. A watchdog alerts a person if the morning forecast didn't publish.`
- local `Model changes go through logged change control with a rollback switch, and automated tests run before any code change is merged.` -> live `Model changes go through logged change control with a rollback switch.`
- human list: local `Only approved people can trigger a re-run, and only for that day's forecast` -> live `Only approved people can trigger a re-run`
- human list: local `AP and AR staff resolve the exceptions assigned to them` -> live `The people assigned each exception resolve it`
- yours: local `A morning agent pulls accounting and bank data, updates a 13-week cash view, and texts you only when something looks off.` -> live `A morning agent pulls accounting and bank data, updates a rolling cash view, and messages you only when something looks off.`
- prev/next nav: local `Previous: Review-first content workflow` (-> advanture-season.html) -> live `Overview: Agent systems for a B2B software company` (-> reporting-agents.html)

## proof/finance-agents.html
- Who it serves: local `The finance leader and the CEO; the outside accounting team` -> live `Finance leadership, who read the brief and decide`
- local `The agents never write to a system of record, and never email or contact customers, vendors or resellers.` -> live `The agents never write to a system of record, and never send email or contact customers or vendors.`
- REMOVED card: `Tested before launch` / `Every agent was backtested on historical data before going live.`
- local `Agents can't edit their own instructions. Rule changes go through a reviewed change request, and every run is archived.` -> live `Agents can't edit their own instructions. Rule changes go through a reviewed change request.`
- ADDED card: `Replies are checked` / `When someone replies "fixed" or "that's expected", an agent checks the claim against the records before the item is closed.`
- human list: local `Any contact with customers, vendors or resellers` -> live `Any contact with customers or vendors`
- REMOVED outcome: `Qualitative` / `Backtesting sharply cut false alarms before launch, so the team trusts what gets flagged.`

## proof/marketing-agents.html
- Who it serves: local `The head of marketing and marketing director, who approve; specialists, who review` -> live `The marketing team and named approvers`
- local `...ranks the top three priorities for the week, and keeps an open-items log.` -> live `...ranks the top priorities for the week, and keeps an open-items log.`
- local `Agents can't change their own rules.` -> live `Rule changes go through a reviewed change request.`
- local `They never publish, spend money or contact prospects or customers.` -> live `They never publish, spend money or contact prospects.`
- yours 1: local `...and three things to do this week.` -> live `...and the few things to do this week.`
- yours 2: local `...and the top three fixes, for the owner to approve.` -> live `...and the top fixes, for the owner to approve.`
- yours 3: local `...ranking the top three moves before the account review.` -> live `...ranking the top moves before the account review.`

## proof/quote-builder.html
- Who it serves: local `Account executives, plus an admin view for sales ops` -> live `Sales reps, plus an admin view for sales operations`
- human list: local `Fixes are tested against known pricing scenarios before release` -> live `The rep builds and sends every quote`

## proof/business-rules.html
- Who it serves: local `Leadership, revenue operations, finance and marketing, plus every agent` -> live `Leadership, analysts and every agent`
- prev/next nav: local `Next: Operations app` (-> game-processor.html) -> live `Next: Back to the B2B overview` (-> reporting-agents.html)

## Unchanged
Everything else in the nine files matches the source text (apostrophes straight vs curly aside: the built pages match).

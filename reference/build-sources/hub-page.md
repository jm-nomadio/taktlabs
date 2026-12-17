# Agent systems for a B2B software company

Page: proof/reporting-agents.html (title: "Agent systems for a B2B software company"). Breadcrumb: Proof (index.html) / B2B software company.

Built inside a B2B software company. One shared set of business rules, agent systems that watch cash, finance and marketing, and a quote app for sales. Each one reports to people, and people make the decisions.

- Industry: B2B software
- Who it serves: Leadership, finance, marketing and sales
- Status: Built for internal use
- Built with: The CRM, accounting system, spend platform, web analytics, a shared workbook, team chat, AI agents

## What was built (animated diagram)
Legend: AI agent / Automatic check / Tool or data / Person / Human approval / Result
Caption: Shared business rules feed the agent systems. Their briefs go to people who decide. A quote builder runs alongside.

## The problem
Reports were rebuilt by hand, mistakes turned up at month-end, and when we asked AI about our own numbers it used the wrong definitions. A small team spent its time gathering numbers instead of acting on them.
*The problem as the team described it, paraphrased.*

## How it fits together
1. Write down how the business counts things, check it against the data, and package it as rules every agent loads first.
2. Give agents read-only access to the systems they need: the CRM, the accounting system, spend, and marketing data.
3. Each agent system watches one area: cash, finance, or marketing. It flags only what needs attention, with the evidence attached.
4. Findings arrive as short, ranked briefs in team chat, not as a stack of reports.
5. Named people approve, decline or park every recommendation. The finance and marketing agents are read-only: they never publish, spend, send email or contact customers.
6. When an answer is wrong, the missing rule is added, so the fix holds for every agent.

## The five systems
Start with the business rules. The other four build on them.

### Shared business rules -> business-rules.html
The foundation. One written set of definitions, checked against how the data is really stored, that every agent loads before it answers.
Link: "See how it works" -> business-rules.html

### Daily cash forecasting agent -> cash-forecast.html
The cash forecast rebuilds itself every morning, holds on stale data, and a finance leader approves the month-end baseline.
Link: "See how it works" -> cash-forecast.html

### Finance agent team -> finance-agents.html
Read-only specialists compare systems that should agree, a second-opinion agent re-checks, and leadership reads one ranked brief.
Link: "See how it works" -> finance-agents.html

### Marketing agents with a CMO strategist -> marketing-agents.html
Specialist agents watch their areas. A CMO strategist agent ranks the week's priorities, and named owners decide.
Link: "See how it works" -> marketing-agents.html

### Pricing and quote builder -> quote-builder.html
An app, not an agent. Reps price deals from one rate card, and anything off-policy shows as a visible special price.
Link: "See how it works" -> quote-builder.html

## What stays human
- A finance leader approves the month-end cash baseline
- Named people accept, decline or park every recommendation
- Named approvers sign off on any content, ad or website change
- Sales ops owns the rate card; reps build and send quotes
- Rule changes go through a reviewed change request

## What changed
Qualitative. This is internal work at an employer, so no figures, names or screenshots are shown.

- Qualitative: Leadership gets a reconciled cash forecast and one ranked brief, without anyone rebuilding reports.
- Qualitative: Billing and revenue gaps surface within a day instead of at month-end.
- Qualitative: AI answers use the company's real definitions, and an error caught once stays fixed.

(No numeric figures. The only "Status" wording is "Built for internal use".)

## What this could look like in your business
Examples of the same pattern adapted to other owner-run businesses. These are ideas, not past clients.

- A contractor: A "how we count things" file, a morning cash view that messages you only when something looks off, and a check that every finished job got invoiced.
- A clinic: Shared definitions for a new patient and a no-show, a daily check that every visit was billed, and one weekly brief on where new patients came from.
- An agency: One definition of billable time, agents that compare scopes, time and invoices, and a proposal builder with your rate card built in.

## Navigation
- All proof -> index.html (proof index)
- Start: Shared business rules -> business-rules.html

## CTA
Something like this in your business?
Start with a free workflow audit. We map where the hours go, then decide together whether a build like this is worth it.
Button: "Get a free workflow audit" -> ../audit.html

## Links to the five B2B pages
- business-rules.html (card, button, and "Start" nav)
- cash-forecast.html
- finance-agents.html
- marketing-agents.html
- quote-builder.html

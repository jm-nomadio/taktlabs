"""Copy and diagram specs for the Takt Labs site.
Every claim about past work comes from proof-inventory.md (mission m-takt-site-v2)."""


def N(i, l, s, k, h=None, v=None):
    d = dict(id=i, l=l, s=s, k=k)
    if h is not None: d['h'] = h
    if v is not None: d['v'] = v
    return d


def L(ids, say): return dict(light=ids, say=say)
def Go(pairs, say): return dict(go=pairs, say=say)
def mini(*nodes): return dict(nodes=[dict(id=f'm{i}', l=l, k=k) for i, (l, k) in enumerate(nodes)],
                              edges=[[f'm{i}', f'm{i + 1}'] for i in range(len(nodes) - 1)])


# ---------------------------------------------------------------- diagrams
HOME = dict(
    alt='A job comes in, an agent drafts the work, automatic checks run, you approve, it is sent and logged, and a weekly review feeds back into the drafts.',
    say0='The pattern behind every build: agents do the drafting and checking, you approve what goes out, and a weekly review keeps it improving.',
    nodes=[N('in', 'Job comes in', 'a lead or an order', 'tool', [0, 0]),
           N('dr', 'Agent drafts', 'reply, quote, post', 'agent', [1, 0]),
           N('ck', 'Checks run', 'prices and rules', 'check', [2, 0]),
           N('you', 'You approve', 'send, edit or hold', 'gate', [3, 0]),
           N('out', 'Sent, logged', 'customer and CRM', 'out', [4, 0]),
           N('rv', 'Weekly review', 'what worked', 'agent', [3, 1])],
    edges=[['in', 'dr'], ['dr', 'ck'], ['ck', 'you'], ['you', 'out'], ['out', 'rv'], ['rv', 'dr', 'bR']],
    steps=[L(['in'], 'A job comes in: a lead, an order, a request.'),
           Go([['in', 'dr']], 'An agent drafts the reply, quote or post.'),
           Go([['dr', 'ck']], 'Automatic checks run against your prices and rules.'),
           Go([['ck', 'you']], 'It waits for you. Send it, edit it or hold it.'),
           Go([['you', 'out']], 'Approved work goes out and gets logged.'),
           Go([['out', 'rv']], 'Once a week, a review agent looks at what worked.'),
           Go([['rv', 'dr']], 'What it learns goes back into the next drafts.')])

NOMADIO = dict(
    alt='Search data feeds a strategist agent and a CMO agent. Jonathan approves the weekly plan. A blog writer, automatic checks and an editor agent produce drafts that Jonathan publishes. A social agent makes scheduler drafts that Jonathan taps to post.',
    say0='Agents plan, write, check and edit. Jonathan approves the weekly plan, publishes posts, and taps post on every social draft.',
    nodes=[N('sd', 'Search data', 'weekly export', 'tool', [0, 0], [0, 0]),
           N('st', 'Strategist', 'editorial calendar', 'agent', [0, 1], [1, 0]),
           N('cmo', 'CMO agent', 'picks weekly theme', 'agent', [0, 2], [0.5, 1]),
           N('plan', 'Plan approval', 'Jonathan, weekly', 'gate', [1, 1], [0.5, 2]),
           N('bw', 'Blog writer', 'drafts posts', 'agent', [2, 0], [0, 3]),
           N('ck', 'Auto checks', 'covers and SEO', 'check', [3, 0], [0, 4]),
           N('ed', 'Editor agent', 'edits, picks cover', 'agent', [4, 0], [0, 5]),
           N('pub', 'Publish', 'Jonathan, or hold', 'gate', [5, 0], [0, 6]),
           N('so', 'Social agent', 'drafts from plan', 'agent', [2, 2], [1, 3]),
           N('bf', 'Scheduler', 'drafts only', 'tool', [3, 2], [1, 4]),
           N('tap', 'Tap to post', 'Jonathan', 'gate', [4, 2], [1, 5])],
    edges=[['sd', 'st'], ['st', 'cmo'], ['cmo', 'plan'], ['plan', 'bw'], ['plan', 'so'], ['bw', 'ck'], ['ck', 'ed'],
           ['ed', 'pub'], ['so', 'bf'], ['bf', 'tap']],
    steps=[L(['sd'], 'Weekly search data comes in.'),
           Go([['sd', 'st']], 'The strategist agent updates the editorial calendar.'),
           Go([['st', 'cmo']], "The CMO agent picks the week's theme and assigns the work."),
           Go([['cmo', 'plan']], 'The weekly plan waits for Jonathan to approve it.'),
           Go([['plan', 'bw'], ['plan', 'so']], 'Approved. Blog and social work start from the plan.'),
           Go([['bw', 'ck'], ['so', 'bf']], 'Checks run on each post. Social drafts land in the scheduler.'),
           Go([['ck', 'ed'], ['bf', 'tap']], 'The editor agent edits and picks a cover. Social drafts wait for Jonathan.'),
           Go([['ed', 'pub']], 'Posts sit as drafts until Jonathan publishes or holds them.')])

VIDEO = dict(
    alt='A pain library feeds strategist, scriptwriter and storyboarder agents. A storyboard editor agent passes or sends work back. A producer agent starts the render, a reviewer agent checks it, Jonathan listens, and it becomes a social draft.',
    say0='Six agents take a video from idea to render. Two of them review the work and can send it back. Jonathan listens to every video before it posts.',
    nodes=[N('pl', 'Pain library', 'customer problems', 'tool', [0, 0]),
           N('st', 'Strategist', 'picks one pain', 'agent', [1, 0]),
           N('sw', 'Scriptwriter', 'writes the script', 'agent', [2, 0]),
           N('sb', 'Storyboarder', 'plans the shots', 'agent', [3, 0]),
           N('se', 'Story editor', 'pass or revise', 'agent', [4, 0]),
           N('pr', 'Producer', 'starts the render', 'agent', [4, 1]),
           N('rd', 'Render', 'reel, cover, QA', 'tool', [3, 1]),
           N('rv', 'Reviewer', 'ship or send back', 'agent', [2, 1]),
           N('you', 'Jonathan', 'listens to each', 'gate', [1, 1]),
           N('dr', 'Social draft', 'he taps post', 'out', [0, 1])],
    edges=[['pl', 'st'], ['st', 'sw'], ['sw', 'sb'], ['sb', 'se'], ['se', 'sb', 'b'], ['se', 'pr'], ['pr', 'rd'],
           ['rd', 'rv'], ['rv', 'you'], ['you', 'dr']],
    steps=[L(['pl'], 'A customer pain point is picked from the library.'),
           Go([['pl', 'st']], 'The strategist agent shapes the angle.'),
           Go([['st', 'sw']], 'The scriptwriter agent writes the script.'),
           Go([['sw', 'sb']], 'The storyboarder agent plans the shots.'),
           Go([['sb', 'se']], 'A storyboard editor agent passes it, or sends it back.'),
           Go([['se', 'pr']], 'Only after a pass does the producer start the render.'),
           Go([['pr', 'rd']], 'The render makes a vertical reel, a cover, captions and a QA report.'),
           Go([['rd', 'rv']], 'The reviewer agent checks the report, frames and caption.'),
           Go([['rv', 'you']], "Jonathan listens to every video. The agents can't hear audio."),
           Go([['you', 'dr']], 'It waits as a social draft until he taps post.')])

ADV = dict(
    alt='Storyboard, edit, a pre-post checklist and posting are done by people. A keyword sends a guide by DM. A read-only Sunday review agent suggests one idea that feeds the next storyboard.',
    say0='People storyboard, edit, check and post. A read-only agent reviews the numbers each Sunday and suggests one thing to try.',
    nodes=[N('sb', 'Storyboard', 'plan the reel', 'person', [0, 0], [0, 0]),
           N('ed', 'Edit', 'review-first cut', 'person', [1, 0], [1, 0]),
           N('ck', 'Checklist', 'privacy and links', 'gate', [2, 0], [1, 1]),
           N('po', 'Post', 'in a chosen slot', 'gate', [3, 0], [0, 1]),
           N('kw', 'Keyword DM', 'sends the guide', 'tool', [4, 0], [0, 2]),
           N('rv', 'Sunday review', 'read-only numbers', 'agent', [3, 1], [1, 2]),
           N('nx', 'One idea', 'to try next week', 'out', [1, 1], [0, 3])],
    edges=[['sb', 'ed'], ['ed', 'ck'], ['ck', 'po'], ['po', 'kw'], ['po', 'rv'], ['rv', 'nx'], ['nx', 'sb', 'bL']],
    steps=[L(['sb'], 'Plan the reel on a storyboard.'),
           Go([['sb', 'ed']], 'Edit it, then review the cut before anything is scheduled.'),
           Go([['ed', 'ck']], 'Pre-post checklist: test the DM flow, check the link, check every frame for privacy.'),
           Go([['ck', 'po']], 'Jonathan posts in a chosen slot.'),
           Go([['po', 'kw'], ['po', 'rv']], 'A comment keyword sends the free guide by DM. On Sunday the review agent reads the numbers.'),
           Go([['rv', 'nx']], "It compares them to the account's baselines and suggests one thing to try."),
           Go([['nx', 'sb']], 'That idea feeds the next storyboard.')])

REPORT = dict(
    alt='Company systems feed four read-only specialist agents. A reviewer agent checks every finding and a ranked daily brief goes to leadership. Separately, a cash forecast runs a date check and a ledger tie-out, and a person approves the baseline before the summary is posted.',
    say0='Read-only agents watch the numbers, a reviewer checks every finding, and leadership gets one ranked brief. A person approves the forecast baseline.',
    nodes=[N('sys', 'Systems', 'read-only access', 'tool', [0, 2]),
           N('a1', 'Receivables', 'watches one area', 'agent', [1, 0]),
           N('a2', 'Revenue', 'recurring revenue', 'agent', [1, 1]),
           N('a3', 'Payables', 'payables and cards', 'agent', [1, 2]),
           N('a4', 'Books', 'accounting records', 'agent', [1, 3]),
           N('rv', 'Reviewer agent', 'checks findings', 'check', [2, 1.5]),
           N('br', 'Daily brief', 'ranked findings', 'out', [3, 1.5]),
           N('ld', 'Leadership', 'reads one brief', 'person', [4, 1.5]),
           N('dc', 'Date check', 'sources match', 'check', [1, 4]),
           N('tie', 'Ledger tie-out', 'model vs. books', 'check', [2, 4]),
           N('ap', 'Approval', 'month-end baseline', 'gate', [3, 4]),
           N('sum', 'Forecast post', 'finance channel', 'out', [4, 4])],
    edges=[['sys', 'a1'], ['sys', 'a2'], ['sys', 'a3'], ['sys', 'a4'], ['a1', 'rv'], ['a2', 'rv'], ['a3', 'rv'],
           ['a4', 'rv'], ['rv', 'br'], ['br', 'ld'], ['sys', 'dc'], ['dc', 'tie'], ['tie', 'ap'], ['ap', 'sum']],
    steps=[L(['sys'], "Agents read from the company's accounting system, CRM and card spend. They never write back."),
           Go([['sys', 'a1'], ['sys', 'a2'], ['sys', 'a3'], ['sys', 'a4']], 'Each specialist agent watches one area.'),
           Go([['a1', 'rv'], ['a2', 'rv'], ['a3', 'rv'], ['a4', 'rv']], 'A reviewer agent checks every finding.'),
           Go([['rv', 'br']], 'Findings are ranked into one daily brief.'),
           Go([['br', 'ld']], 'Leadership reads one ranked brief.'),
           Go([['sys', 'dc']], 'Every morning the cash forecast checks that all sources share the same date.'),
           Go([['dc', 'tie']], 'It ties the model to the ledger and logs actuals against the forecast.'),
           Go([['tie', 'ap']], 'A person approves the month-end baseline.'),
           Go([['ap', 'sum']], 'Then the summary posts to the finance channel.')],
    v=dict(nodes=[N('sys', 'Systems', 'read-only access', 'tool', v=[0.5, 0]),
                  N('sp', 'Specialists', 'four, one area each', 'agent', v=[0.5, 1]),
                  N('rv', 'Reviewer agent', 'checks findings', 'check', v=[0.5, 2]),
                  N('br', 'Daily brief', 'ranked findings', 'out', v=[0.5, 3]),
                  N('ld', 'Leadership', 'reads one brief', 'person', v=[0.5, 4]),
                  N('dc', 'Date check', 'sources match', 'check', v=[0.5, 5]),
                  N('tie', 'Ledger tie-out', 'model vs. books', 'check', v=[0.5, 6]),
                  N('ap', 'Approval', 'month-end baseline', 'gate', v=[0.5, 7]),
                  N('sum', 'Forecast post', 'finance channel', 'out', v=[0.5, 8])],
           edges=[['sys', 'sp'], ['sp', 'rv'], ['rv', 'br'], ['br', 'ld'], ['sys', 'dc', 'R'], ['dc', 'tie'],
                  ['tie', 'ap'], ['ap', 'sum']],
           steps=[L(['sys'], 'Agents read from accounting, the CRM and card spend. They never write back.'),
                  Go([['sys', 'sp']], 'Specialists watch receivables, revenue, payables and the books.'),
                  Go([['sp', 'rv']], 'A reviewer agent checks every finding.'),
                  Go([['rv', 'br']], 'Findings are ranked into one daily brief.'),
                  Go([['br', 'ld']], 'Leadership reads one brief.'),
                  Go([['sys', 'dc']], 'The cash forecast checks every source has the same date.'),
                  Go([['dc', 'tie']], 'It ties the model to the ledger.'),
                  Go([['tie', 'ap']], 'A person approves the month-end baseline.'),
                  Go([['ap', 'sum']], 'Then the summary posts to the finance channel.')]))

POLK = dict(
    alt='Drop-off form with a live estimate, front desk check-in, butcher queue, the butcher finalizes weights, the invoice is calculated, the customer is texted and pays (both planned), and pickup closes the order. The butcher queue also credits the time clock, and the owner approves shifts and prices.',
    say0='One app replaces the paper drop-off form, paper time sheets and after-the-fact texts. People finalize weights and approve shifts.',
    nodes=[N('form', 'Drop-off form', 'live estimate', 'tool', [0, 0], [0.5, 0]),
           N('desk', 'Front desk', 'check-in, tag', 'person', [1, 0], [0.5, 1]),
           N('q', 'Butcher queue', 'claim the order', 'tool', [2, 0], [0, 2]),
           N('fin', 'Finalize', 'locks weights', 'gate', [3, 0], [0, 3]),
           N('inv', 'Invoice', 'same formula', 'check', [4, 0], [0.5, 4]),
           N('txt', 'Text customer', 'planned', 'tool', [5, 0], [0.5, 5]),
           N('pay', 'Tap to pay', 'planned', 'tool', [5, 1], [0.5, 6]),
           N('pick', 'Pickup', 'order closes', 'out', [4, 1], [0.5, 7]),
           N('clock', 'Time clock', 'PIN, shared tablet', 'tool', [2, 2], [1, 2]),
           N('own', 'Owner review', 'shifts and prices', 'gate', [3, 2], [1, 3])],
    edges=[['form', 'desk'], ['desk', 'q'], ['q', 'fin'], ['fin', 'inv'], ['inv', 'txt'], ['txt', 'pay'],
           ['pay', 'pick'], ['q', 'clock'], ['clock', 'own']],
    steps=[L(['form'], 'The customer fills the drop-off form and sees a live estimate.'),
           Go([['form', 'desk']], 'The front desk checks the animal in and gives it a tag number.'),
           Go([['desk', 'q']], 'The order lands in the butcher queue.'),
           Go([['q', 'clock']], "A butcher claims it. The animal count is credited automatically."),
           Go([['q', 'fin']], 'The butcher enters final weights and presses Finalize.'),
           Go([['fin', 'inv']], 'The invoice uses the same formula as the estimate.'),
           Go([['inv', 'txt']], 'The customer gets a text that it is ready (planned).'),
           Go([['txt', 'pay']], 'They pay by tap to pay (planned).'),
           Go([['pay', 'pick']], 'Pickup closes the order.'),
           Go([['clock', 'own']], 'The owner approves shifts and edits prices.')])

COMMAND = dict(
    alt='Chat sweep agents feed a hub. A morning brief checks every agent run, sends a daily brief and proposes missions. Jonathan approves a mission, a lead agent assigns a researcher and a builder, a reviewer checks the work, and an approval gate stops anything outward-facing before it is done. A watchdog restarts stalled missions.',
    say0='Sweeps and a morning brief keep one hub current. Approved missions go to a small agent team that stops at approval gates.',
    nodes=[N('sw', 'Chat sweeps', 'every morning', 'agent', [0, 0], [0.5, 0]),
           N('hub', 'The hub', 'projects, tasks', 'tool', [1, 0], [0.5, 1]),
           N('mb', 'Morning brief', 'checks every run', 'agent', [2, 0], [0.5, 2]),
           N('ph', 'Daily brief', 'top three', 'out', [2, 1], [1, 3]),
           N('ok', 'Mission OK', 'Jonathan approves', 'gate', [3, 0], [0, 3]),
           N('lead', 'Lead agent', 'plans, assigns', 'agent', [4, 0], [0, 4]),
           N('wd', 'Watchdog', 'restarts stalls', 'agent', [5, 0], [1, 4]),
           N('rs', 'Researcher', 'read-only', 'agent', [4, 1], [0, 5]),
           N('bd', 'Builder', 'drafts only', 'agent', [5, 1], [1, 5]),
           N('rv', 'Reviewer', 'pass or send back', 'check', [5, 2], [0.5, 6]),
           N('g2', 'Approval gate', 'before it goes out', 'gate', [4, 2], [0.5, 7]),
           N('dn', 'Done', 'logged in the hub', 'out', [3, 2], [0.5, 8])],
    edges=[['sw', 'hub'], ['hub', 'mb'], ['mb', 'ph'], ['mb', 'ok'], ['ok', 'lead'], ['wd', 'lead', 'd'],
           ['lead', 'rs'], ['lead', 'bd', 'v'], ['rs', 'rv', 'v'], ['bd', 'rv'], ['rv', 'g2'], ['g2', 'dn']],
    steps=[L(['sw'], 'Each morning, sweep agents pull decisions and tasks from recent chats.'),
           Go([['sw', 'hub']], 'Everything lands in one hub: projects, tasks, inbox and agent runs.'),
           Go([['hub', 'mb']], 'The morning brief checks that every scheduled agent actually ran.'),
           Go([['mb', 'ph'], ['mb', 'ok']], "It sends the day's top three and proposes missions for Jonathan to approve."),
           Go([['ok', 'lead']], 'An approved mission goes to the lead agent.'),
           Go([['lead', 'rs'], ['lead', 'bd']], 'The lead assigns a researcher (read-only) and a builder (drafts only).'),
           Go([['rs', 'rv'], ['bd', 'rv']], "A reviewer checks work it didn't make: pass, or send it back."),
           Go([['rv', 'g2']], 'Anything outward-facing stops at a gate for Jonathan.'),
           Go([['g2', 'dn']], 'Then it ships, and the hub logs it.')])

# ---------------------------------------------------------------- proof tiles
TILES = {
    'nomadio': dict(href='proof/nomadio.html', industry='Software for rental owners',
                    title='A ten-agent marketing team',
                    line='Scheduled agents keep a founder\'s blog, social and outreach moving. Every post waits for approval.',
                    mini=mini(('Agents plan', 'agent'), ('You approve', 'gate'), ('Drafts', 'out'))),
    'command': dict(href='proof/command-center.html', industry='One-person operator',
                    title='A chief of staff and agent team',
                    line='A morning brief that checks every agent actually ran, and a small team that stops at approval gates.',
                    mini=mini(('Brief', 'agent'), ('You approve', 'gate'), ('Agent team', 'agent'))),
    'polk': dict(href='proof/game-processor.html', industry='Wild game processing',
                 title='Operations app for a processor',
                 line='One app for drop-off, the butcher queue, the time clock and owner screens. Built; owner pilot pending.',
                 mini=mini(('Drop-off', 'tool'), ('Finalize', 'gate'), ('Invoice', 'check'))),
    'video': dict(href='proof/video-pipeline.html', industry='Software marketing',
                  title='A six-agent video pipeline',
                  line='Agents take a short video from idea to render. A person listens to every one before it posts.',
                  mini=mini(('Five agents', 'agent'), ('Reviewer', 'agent'), ('You listen', 'gate'))),
    'adv': dict(href='proof/advanture-season.html', industry='Family content brand',
                title='Review-first content workflow',
                line='Reels go through a privacy checklist before posting, and a Sunday review suggests one thing to try.',
                mini=mini(('Edit', 'person'), ('Checklist', 'gate'), ('AI review', 'agent'))),
}
GROUPS = [
    ('Agent teams and automation', 'Scheduled agents that each do one job, with a reviewer and approval gates.', ['nomadio', 'fin', 'mkt', 'command']),
    ('Apps and internal tools', 'Forms, queues, time clocks and owner screens that replace paper and spreadsheets.', ['quote', 'polk']),
    ('Content engines', 'Pipelines that draft, check and queue content in your voice. You decide what posts.', ['video', 'adv']),
    ('Reporting and decision support', 'Agents that watch the numbers, and the shared definitions that keep their answers right.', ['hub', 'cash', 'rules']),
]
YOURS_NOTE = ''


def tiles(prefix, ctx, keys):
    return '<div class="tiles">' + ''.join(ctx['tile'](TILES[k], prefix) for k in keys) + '</div>'


# ---------------------------------------------------------------- pages
def home(prefix, ctx):
    d = ctx['diagram']
    return f'''<section class="hero topo" aria-labelledby="h1"><div class="wrap">
<h1 id="h1">Hand off the work that repeats. Keep the final say.</h1>
<p class="lede">Takt Labs is AI consulting and implementation for small, owner-run businesses. I find the jobs that eat your week, build agents and tools that do them, and set each one up so nothing reaches a customer without your OK.</p>
<div class="acts"><a class="btn cta" href="{prefix}audit.html">Get a free workflow audit</a><a class="more" href="{prefix}proof/index.html">See what I've built</a></div>
{d(HOME, 'The pattern behind every build')}
</div></section>

<section class="band" aria-labelledby="h-ways"><div class="wrap">
<h2 id="h-ways">Three ways to work together</h2>
<p class="lede">Start small. Most owners start with the audit and decide from there.</p>
<div class="ways">
<article class="way"><span class="n">Start here</span><h3>Workflow audit</h3><p>A free, short call to map where your hours go: leads, quotes, scheduling, reporting, content. You get a plain list of what AI could take on, and what it shouldn't.</p><a class="more" href="{prefix}audit.html">Request an audit</a></article>
<article class="way"><span class="n">Custom</span><h3>Build it for you</h3><p>Agent teams, automations and internal apps built around how your business already runs, with approval rules written in from day one. Quoted after the audit.</p><a class="more" href="{prefix}services.html">See services</a></article>
<article class="way"><span class="n">Packaged</span><h3>Run it with you: the Takt app</h3><p>The repeatable version: quotes, lead follow-up and a knowledge assistant, set up for you for a flat monthly fee. In build now, with planning prices.</p><a class="more" href="{prefix}app.html">About the Takt app</a></article>
</div></div></section>

<section class="band" aria-labelledby="h-proof"><div class="wrap">
<h2 id="h-proof">Proof: things I've built and run</h2>
<p class="lede">Each one is something I built for my own businesses, a family business, or the company I work for. Every page shows the system working, what stays human, and an honest status.</p>
{tiles(prefix, ctx, ['nomadio', 'fin', 'cash', 'quote', 'command', 'polk'])}
<p style="margin-top:24px"><a class="more" href="{prefix}proof/index.html">All proof, grouped by type</a></p>
</div></section>

<section class="band" aria-labelledby="h-how"><div class="wrap">
<h2 id="h-how">How it works</h2>
<ol class="hsteps">
<li><h3>Audit</h3><p>A short call about how your week runs. We pick the one job that costs you the most time.</p></li>
<li><h3>Define it first</h3><p>We write down what "done" means and who approves the result, before anything is built.</p></li>
<li><h3>Build and test</h3><p>I build it and test it with you on real examples from your business, then fix what misses.</p></li>
<li><h3>Run and hand off</h3><p>It runs in the background with health checks, so nothing fails quietly. You learn how to pause, hold or change it.</p></li>
</ol></div></section>
{ctx['cta'](prefix)}'''


SERVICES = [
    ('audit', 'Workflow audit', 'Free. The starting point for everything else.',
     ['A short call to map how leads, quotes, scheduling, reporting and content move today',
      'A plain list of the jobs AI could take on, and the ones it shouldn\'t',
      'A recommended first build, with who approves what written down'],
     ['Whether to build anything at all', 'Which job goes first'], [], True),
    ('agents', 'Custom agent teams and automations', 'Scheduled agents that each do one job, checked by a reviewer, with you at the gates.',
     ['Agents for drafting, checking, sweeping chats and task lists, and reporting',
      'A reviewer step that checks work before a person sees it',
      'Approval gates before anything reaches a customer, your books or the public',
      'Run-health checks, so a failed or missing run shows up instead of failing quietly'],
     ['Anything that goes to a customer, touches money or gets published', 'The rules the agents follow, and changes to them'],
     [('proof/finance-agents.html', 'Finance agent team'), ('proof/nomadio.html', 'Ten-agent marketing team'), ('proof/command-center.html', 'Chief of staff and agent team')], False),
    ('apps', 'Internal tools and apps', 'Forms, queues, time clocks, quote builders and owner screens that replace paper and spreadsheets.',
     ['A web app your team uses on phones, tablets or a laptop',
      'Live estimates and calculations that match your price list',
      'Owner screens for unpaid invoices, pay periods, approvals and prices'],
     ['Your prices and your data', 'Approvals: changes after a job is finalized need your OK'],
     [('proof/game-processor.html', 'Operations app for a wild game processor'), ('proof/quote-builder.html', 'Pricing and quote builder')], False),
    ('content', 'Content and marketing engines', 'Blog, social, LinkedIn and short video pipelines that draft in your voice and wait for you.',
     ['A weekly plan built from your search data and your calendar',
      'Drafts checked against your writing rules and a list of claims you\'ve verified',
      'Review-first workflows with a privacy checklist where people or kids appear',
      'A weekly read-only review of what worked, with one thing to try next'],
     ['The weekly plan', 'Every publish and every post', 'Any new claim or tagline'],
     [('proof/video-pipeline.html', 'Six-agent video pipeline'), ('proof/advanture-season.html', 'Review-first content workflow')], False),
    ('training', 'Training and handoff', 'So the system is yours to run, not a black box.',
     ['A walkthrough of each workflow on a short call',
      'A one-page guide per workflow: what runs, when, and who approves',
      'How to pause, hold or roll back any piece'],
     ['The system itself: you can run it, change it or switch it off'], [], False),
]


def services(prefix, ctx):
    rows = ''
    for sid, name, line, get, yours, proof, is_audit in SERVICES:
        see = ''
        if proof:
            see = '<p class="see">See it working: ' + ', '.join(f'<a href="{prefix}{h}">{t}</a>' for h, t in proof) + '</p>'
        rows += f'''<article class="svc" id="{sid}"><div class="meta"><h2 style="font-size:clamp(22px,2.6vw,28px)">{name}</h2><p>{line}</p>{see}</div>
<div class="cols"><div><h4>What you get</h4><ul>{''.join(f'<li>{g}</li>' for g in get)}</ul></div>
<div class="yours"><h4>What stays in your hands</h4><ul>{''.join(f'<li>{y}</li>' for y in yours)}</ul></div></div></article>'''
    return f'''<section class="hero topo" aria-labelledby="h1"><div class="wrap">
<h1 id="h1">Services</h1>
<p class="lede">Five kinds of work, all built the same way: start with one manual job, write down who approves the result, then build the smallest thing that does it well. Every build is quoted after the audit.</p>
</div></section>
<section class="band" style="padding-top:0" aria-label="Service list"><div class="wrap">{rows}</div></section>
{ctx['cta'](prefix, 'Not sure which one fits?', 'That is what the audit is for. A short call, a plain answer, and no sign-up.')}'''


def proof_index(prefix, ctx):
    groups = ''
    for name, line, keys in GROUPS:
        groups += f'<section class="group" aria-label="{name}"><h2>{name}</h2><p>{line}</p>{tiles(prefix, ctx, keys)}</section>'
    return f'''<section class="hero topo" aria-labelledby="h1"><div class="wrap">
<h1 id="h1">Proof: I built these, and I can build something like them for you</h1>
<p class="lede">Systems I built for my own businesses, a family business and the company I work for. Each page shows the system working, the steps, what stays human, and what's confirmed so far. No client names, code or private data.</p>
{groups}
</div></section>
{ctx['cta'](prefix, 'Want one of these, shaped to your business?', 'Start with a free workflow audit. We will find the one job worth building first.')}'''


def app(prefix, ctx):
    return f'''<p class="inbuild">The Takt app is in build. Every tool on this page is planned, not live yet.</p>
<section class="hero topo" aria-labelledby="h1"><div class="wrap">
<h1 id="h1">The Takt app: run on rhythm.</h1>
<p class="lede">The packaged, repeatable version of the custom work: AI tools that run the repetitive parts of a service business, set up for you, for a flat monthly fee. Quotes, follow-ups and answers for small, owner-run service businesses, so you never take on a software project.</p>
<div class="acts"><a class="btn cta" href="{prefix}audit.html">Get a free workflow audit</a></div>
</div></section>

<section class="band" aria-labelledby="h-prob"><div class="wrap two">
<div><h2 id="h-prob">The same jobs, every hour, by hand.</h2><p class="lede">You run a service business. The work that pays gets squeezed by the work that repeats: replies, quotes and the same questions, over and over. You don't want a software project. You want those parts handled.</p></div>
<div><ul class="pq">
<li><span class="t">08:00</span><span class="q">Leads wait too long for a reply.</span></li>
<li><span class="t">11:00</span><span class="q">Every quote is built by hand.</span></li>
<li><span class="t">14:00</span><span class="q">I answer the same questions all day.</span></li>
<li><span class="t">17:00</span><span class="q">I don't have time to set up software.</span></li>
</ul><p class="small" style="margin-top:12px">Written to describe the problem, not quotes from customers.</p></div>
</div></section>

<section class="band" id="tools" aria-labelledby="h-tools"><div class="wrap">
<h2 id="h-tools">Quotes, follow-ups, answers. One login.</h2>
<p class="lede">Three core tools and one optional one, in a single web app, billed monthly. Here is what each will do once it's built.</p>
<div class="grid4">
<article class="tool"><div class="row"><span>Core tool</span><span class="tag">Planned</span></div><h3>Quote generator</h3><p>Will turn a short intake form into a branded quote. You approve it before it goes to the customer.</p><p class="give"><b>You provide</b>Your price list, service descriptions and logo.</p></article>
<article class="tool"><div class="row"><span>Core tool</span><span class="tag">Planned</span></div><h3>Lead follow-up</h3><p>Will catch leads from your web form or email, sort them, draft a reply and log each one in a simple pipeline.</p><p class="give"><b>You provide</b>Your form or inbox forwarding, and notes on your tone.</p></article>
<article class="tool"><div class="row"><span>Core tool</span><span class="tag">Planned</span></div><h3>Knowledge assistant</h3><p>Will answer your staff's questions from your own SOPs, FAQs and policies, so fewer of them land on you. Your documents, your answers.</p><p class="give"><b>You provide</b>Your documents.</p></article>
<article class="tool opt"><div class="row"><span>Optional add-on</span><span class="tag">Planned</span></div><h3>Marketing module</h3><p>Will write blog, LinkedIn and email drafts in your voice, checked against writing rules and a list of claims you've verified. Nothing goes out unless you approve it.</p><p class="give"><b>You provide</b>A 60-minute brand interview and 5 to 10 writing samples.</p></article>
</div>
<p class="small" style="margin-top:20px">The quote generator will be built first. The marketing module comes after the three core tools. It is modelled on the <a href="{prefix}proof/nomadio.html">marketing agent team I run for my own product</a>.</p>
</div></section>

<section class="band" aria-labelledby="h-set"><div class="wrap">
<h2 id="h-set">Set up for you. Runs in the background.</h2>
<ol class="hsteps three">
<li><h3>Tell us your business</h3><p>It will start with a free workflow audit: a short call about how your week runs, then a standard intake form.</p></li>
<li><h3>We set it up</h3><p>We'll load your price list, service descriptions and documents, and tune the tools to your tone using real examples from your business. We'll test them with you and fix what misses.</p></li>
<li><h3>You approve what goes out</h3><p>A short training call and a one-page guide, then it will run in the background. Nothing will reach a customer without your review. We'll check in at day 7 and day 30.</p></li>
</ol></div></section>

<section class="band" id="pricing" aria-labelledby="h-pricing"><div class="wrap">
<h2 id="h-pricing">A flat monthly fee. Here's what's in it.</h2>
<p class="planning">Planned launch pricing: planning numbers, not final.</p>
<div class="plans">
<div class="plan"><h3>Starter</h3><p class="price">$99<small>/mo</small></p><ul><li>1 tool</li><li>Up to 3 users</li></ul></div>
<div class="plan main"><h3>Growth</h3><p class="price">$249<small>/mo</small></p><ul><li>All three core tools</li><li>Up to 10 users</li><li>Custom branding</li></ul></div>
</div>
<div class="extras">
<div><b>Marketing add-on</b><span class="p">$99/mo</span><span class="d">Includes a 60-minute brand interview to set it up.</span></div>
<div><b>Done-for-you setup</b><span class="p">$750 to $1,500 one time</span><span class="d">Document import, tone tuning and a training call.</span></div>
<div><b>Connecting your other tools</b><span class="p">Fixed quote</span></div>
</div>
<p class="small" style="margin-top:16px">We plan to offer a 14-day trial at launch. Each business gets a fair-use allowance of AI usage.</p>
</div></section>

<section class="band" id="faq" aria-labelledby="h-faq"><div class="wrap">
<h2 id="h-faq">Straight answers.</h2>
<div class="faq">
<details open><summary>What's live today?</summary><p>Nothing in the app yet. It is in build, and every tool on this page is planned. The quote generator comes first, then lead follow-up and the knowledge assistant. The marketing module follows those three. Custom builds are available now: see <a href="{prefix}services.html">services</a>.</p></details>
<details><summary>Who sets it up?</summary><p>We will. You'll give us your price list, service descriptions and documents. We'll load them, tune the tools to your tone, test them with you on real examples and walk you through it on a short call. You don't build anything.</p></details>
<details><summary>Does anything go out without my approval?</summary><p>No. Quotes will get your review before a customer sees them. Marketing drafts will stay drafts until you approve them, and social posts and emails will never send on their own.</p></details>
<details><summary>Who is it for?</summary><p>Small, owner-run service businesses: home services and trades, agencies, real estate, studios and clinics. If you're busy, practical and don't want a software project, it's built for you.</p></details>
<details><summary>How is this different from a custom build?</summary><p>The app covers the jobs most service businesses share, at a flat monthly fee. A custom build is shaped around one business's own workflow. The audit tells you which fits.</p></details>
</div></div></section>
{ctx['cta'](prefix, 'See if the app fits your business.', 'The free workflow audit covers the app and custom builds. You will get a plain answer either way.')}'''


def about(prefix, ctx):
    return f'''<section class="hero topo" aria-labelledby="h1"><div class="wrap two">
<div><h1 id="h1">I'm Jonathan Morgan. I build agent systems for real work.</h1>
<p class="lede">I live in Colorado. By day I run operations and marketing at a B2B software company, where I build agents and internal apps for the work nobody enjoys doing by hand. Each one starts as a manual job with a rule about who approves the result.</p>
<p class="lede">On my own time I built Nomadio, a product for people who rent out vans, RVs, boats and cabins. It began with my own van rental. I also run a family outdoor content brand, and I built a chief-of-staff system to keep all of it straight.</p>
<p class="lede">Takt Labs is how I bring the same approach to other owner-run businesses. Takt is the steady beat a production line runs to. That is the goal here: the repetitive work keeps its rhythm, and you keep the final say.</p>
<div class="acts"><a class="btn cta" href="{prefix}audit.html">Get a free workflow audit</a></div></div>
<div><h2 style="font-size:20px">How I work</h2><ul class="facts">
<li><b>Define it first</b><span>What counts as done, and who approves it, gets written down before anything is built.</span></li>
<li><b>People approve</b><span>Anything that goes to a customer, touches money or gets published waits for a person.</span></li>
<li><b>Read first</b><span>Agents start read-only. They earn write access one job at a time, with named approvers.</span></li>
<li><b>No silent failures</b><span>Every scheduled agent is checked. The goal: a failed or missing run shows up within a day.</span></li>
<li><b>Honest status</b><span>Planned is planned. I don't claim results I haven't measured.</span></li>
</ul>
<h2 style="font-size:20px;margin-top:32px">Built with</h2><p class="small" style="margin-top:8px">Claude and Claude Code, scheduled agents, Python, GitHub Actions, low-code app builders and hosted databases, plus the tools a business already uses.</p></div>
</div></section>
<section class="band" aria-labelledby="h-work"><div class="wrap">
<h2 id="h-work">Some of what I've built</h2>
{tiles(prefix, ctx, ['nomadio', 'fin', 'mkt'])}
<p style="margin-top:24px"><a class="more" href="{prefix}proof/index.html">All proof</a></p>
</div></section>'''


def audit(prefix, ctx):
    return f'''<section class="hero topo" aria-labelledby="h1"><div class="wrap two">
<div><h1 id="h1">Tell me what eats your week.</h1>
<p class="lede">A free workflow audit: a short call to map the repetitive work in your business and see what is worth building. It's free, and you don't need to sign up for anything.</p>
<ul class="ticks">
<li>We'll look at how leads, quotes, scheduling, reporting and questions move today.</li>
<li>You'll get a plain answer on what AI could take on, and what it shouldn't.</li>
<li>If something is worth building, you'll get a recommended first job, with approvals written down.</li>
<li>If the <a href="{prefix}app.html">Takt app</a> fits better than a custom build, I'll say so.</li>
</ul></div>
<form class="form" id="audit-form" novalidate>
<label for="f-name">Your name<input id="f-name" name="name" autocomplete="name" required></label>
<label for="f-biz">Business<input id="f-biz" name="business" autocomplete="organization" required></label>
<label for="f-email">Email<input id="f-email" name="email" type="email" autocomplete="email" required></label>
<label for="f-week">What eats your week?<textarea id="f-week" name="week" required placeholder="Quotes, follow-ups, scheduling, the same questions from staff..."></textarea></label>
<button class="btn cta" type="submit">Get a free workflow audit</button>
<p class="msg" id="audit-msg" role="status" aria-live="polite" hidden></p>
<p class="hint">Draft: this form isn't connected yet. Nothing you type is sent or stored.</p>
</form>
</div></section>'''


PAGES = {
    'index.html': dict(title='Takt Labs', active='home', body=home,
                       desc='AI consulting and implementation for small, owner-run businesses: workflow audits, custom agent teams and apps, and the Takt app.',
                       search='Home page of a small AI consulting and implementation studio for owner-run businesses. Visitors see an animated diagram of the approval-first pattern, three ways to work together, proof tiles with mini diagrams, and a free workflow audit call to action. Paper and deep pine colours with contour lines, monospace headings.'),
    'services.html': dict(title='Takt Labs services', active='services', body=services,
                          desc='Workflow audits, custom agent teams and automations, internal tools, content engines, and training and handoff.',
                          search='Services page listing five kinds of AI implementation work, each with what you get and what stays in the owner\'s hands, plus links to worked examples. Survey-sheet styling with paper and deep pine colours.'),
    'proof/index.html': dict(title='Takt Labs proof', active='proof', body=proof_index,
                             desc='Systems Jonathan built and runs, grouped by type, each with an animated diagram and honest status.',
                             search='Portfolio index of six case studies grouped into agent teams, apps, content engines and reporting. Each tile has an animated mini flow diagram, an industry and a one-line outcome. Paper and deep pine survey-sheet look.'),
    'app.html': dict(title='Takt app', active='app', body=app,
                     desc='The Takt app: quotes, lead follow-up and a knowledge assistant for owner-run service businesses, for a flat monthly fee. In build; planning prices.',
                     search='Product page for a planned AI app for service businesses with four planned tools, a three-step setup, planning-number pricing and a short FAQ. Paper and deep pine colours, monospace headings.'),
    'about.html': dict(title='About Takt Labs', active='about', body=about,
                       desc='Jonathan Morgan: a Colorado operations leader who builds agent systems for real work.',
                       search='About page for the founder of a small AI consulting studio, with a short bio, working principles and links to examples. Paper and deep pine colours.'),
    'audit.html': dict(title='Free workflow audit', active='audit', body=audit,
                       desc='Request a free workflow audit. The form is a draft and is not connected yet.',
                       search='Request form for a free workflow audit with name, business, email and a description of the work that eats the week. The form is a draft and sends nothing. Calm single-column form on a paper ground.'),
}

# ---------------------------------------------------------------- proof pages
ORDER = [('nomadio.html', 'Ten-agent marketing team'), ('video-pipeline.html', 'Six-agent video pipeline'),
         ('advanture-season.html', 'Review-first content workflow'), ('cash-forecast.html', 'Daily cash forecast'), ('finance-agents.html', 'Finance agent team'), ('marketing-agents.html', 'Marketing agent team'), ('quote-builder.html', 'Quote builder'), ('business-rules.html', 'Shared business rules'),
         ('game-processor.html', 'Operations app'), ('command-center.html', 'Chief of staff and agent team')]


def nav(slug):
    i = [o[0] for o in ORDER].index(slug + '.html')
    return ORDER[i - 1], ORDER[(i + 1) % len(ORDER)]


def P(**k):
    k['prev'], k['next'] = nav(k['slug'])
    return k


PROOFS = [
    P(slug='nomadio', group='Agent teams and automation', spec=NOMADIO,
      title='Ten-agent marketing team', desc='How a team of ten scheduled AI agents runs marketing for a one-founder software product, with every post waiting for approval.',
      search='Case study page showing an animated system diagram of a ten-agent AI marketing team for a small software product: strategist, writer, editor and social agents with human approval gates. Includes steps, what stays human, honest status and adapted examples.',
      h1='A ten-agent marketing team for my own software product',
      dek='Nomadio is a product I built and run: mobile guides for people who rent out vans, RVs, boats and cabins. A team of scheduled AI agents keeps its marketing moving, and nothing goes out without my approval.',
      tblock=[('Industry', 'Software for rental owners'), ('Who it serves', 'One founder: me'), ('Status', 'Running. Ten scheduled agents'),
              ('Built with', 'Scheduled Claude agents, GitHub Actions, an image model, a social scheduler')],
      problem='I\'m one founder. The blog, social, LinkedIn and partner outreach all need to keep shipping, and I can\'t write all of it. I also won\'t let a bot post in my name without checking it.',
      steps=['A strategist agent keeps a rolling editorial calendar from weekly search data. A CMO agent picks the week\'s theme and assigns the work.',
             'I approve the weekly plan. The social agent only makes posts from an approved plan.',
             'A writer agent drafts blog posts. Two cover image options and automated checks (required fields, SEO length limits, banned phrases, minimum word count) run on their own.',
             'An editor agent edits the post and picks a cover. If something is off, it leaves the post open and tells me why.',
             'Approved posts land in the product as drafts with a 48-hour hold. They go live only if I\'ve switched on auto-publish, and I can hold any post.',
             'The social agent turns the plan into drafts in the scheduler. Drafts only: I tap post.'],
      extra='''<section class="band" aria-labelledby="h-team"><div class="wrap">
<h2 id="h-team">The team: ten agents, each with one job</h2>
<ul class="team">
<li><b>CMO</b><span>Weekly brief: picks the theme and assigns work</span></li>
<li><b>Content and SEO strategist</b><span>Weekly plan, plus a monthly SEO audit</span></li>
<li><b>Blog writer</b><span>Drafts posts twice a week</span></li>
<li><b>Editor</b><span>Edits, picks covers, flags problems to me</span></li>
<li><b>Social</b><span>Daily drafts from the approved plan</span></li>
<li><b>LinkedIn and founder voice</b><span>Weekly drafts in my voice</span></li>
<li><b>Partnerships and fleet</b><span>Drafts outreach. I send every email myself</span></li>
<li><b>Market intel</b><span>Monthly look at the market</span></li>
<li><b>Chief of staff</b><span>Monday digest of what happened and what's next</span></li>
<li><b>Performance and lessons (new)</b><span>Weekly review of what worked. First run this week</span></li>
</ul>
<p class="small" style="margin-top:16px">The video side has its own six-agent pipeline: <a href="video-pipeline.html">see how it works</a>.</p>
</div></section>''',
      human=['Approving the weekly plan', 'Publishing posts, unless auto-publish is on, and holding any post',
             'Tapping post on every social draft', 'Sending every outreach email myself. The partnerships agent only drafts',
             'Approving new taglines. Agents can only propose them'],
      outnote='Status only. There are no revenue, traffic or time-saved figures yet.',
      outcomes=[('Running', 'Blog posts have gone through the whole pipeline: drafted, checked, edited by the editor agent and queued as drafts.', False),
                ('Built', 'The video pipeline made its first video end to end: 27 seconds, all render checks passing. It hasn\'t been posted yet.', False),
                ('Caught', 'When a render fails, the pipeline opens a tracked issue instead of failing quietly.', False),
                ('Goal', 'Keep the blog, social and LinkedIn shipping with under two hours a week of my time. That is a goal, not a result yet.', True)],
      yours=[('A contractor', 'Agents draft a monthly project spotlight, before-and-after captions and review-request emails. You approve a one-page plan each week and tap send.'),
             ('A clinic', 'Agents draft patient-education posts from your approved topic list and check them against your rules, like no claims beyond your own handouts. Nothing posts until your office approves it.'),
             ('An agency', 'Agents draft client newsletters and social calendars in each client\'s voice, run your style checks, and queue drafts for the account lead to approve.')]),

    P(slug='video-pipeline', group='Content engines', spec=VIDEO,
      title='Six-agent video pipeline', desc='How six AI agents take a short video from idea to render, with automatic checks and a person listening to every video.',
      search='Case study page with an animated diagram of a six-agent short video pipeline: strategist, scriptwriter, storyboarder, storyboard editor, producer and reviewer, ending at a human listen-and-post gate. Includes steps, what stays human and honest status.',
      h1='A six-agent pipeline for short videos',
      dek='Part of the marketing system for Nomadio, my own product. Six agents take a short video from a customer problem to a finished vertical reel. I listen to every one before it posts.',
      tblock=[('Industry', 'Software marketing'), ('Who it serves', 'One founder: me'), ('Status', 'Built. First video made; not posted yet'),
              ('Built with', 'Scheduled Claude agents, text-to-speech, a video renderer, a social scheduler')],
      problem='Short videos work, but scripting, storyboarding, rendering and checking each one takes hours I don\'t have. And I won\'t post something I haven\'t watched and heard.',
      steps=['A strategist agent picks a customer pain point from a library of them.',
             'A scriptwriter and a storyboarder agent turn it into a script and a shot plan.',
             'A storyboard editor agent passes it, sends it back for revision, or restarts the strategy. After two trips back at any stage, the agents stop and ask me.',
             'Only after a pass does a producer agent start the render: a vertical reel, a cover frame, a caption, word-timed captions and a QA report.',
             'A reviewer agent checks the render report, frames and caption, then ships it, sends it back or flags the render.',
             'The social agent saves it as a draft in the scheduler. The reviewer can\'t hear audio, so I listen to every video and tap post.'],
      human=['Listening to every video before it posts', 'Tapping post on every social draft',
             'Deciding when the agents get stuck: after two trips back they stop and ask', 'Approving any new tagline. Agents can only propose them'],
      outnote='Status only. No views or posting-volume figures yet.',
      outcomes=[('Built', 'The first video made by the agents end to end: 27 seconds, with all render checks passing. Not posted yet.', False),
                ('Caught', 'Story checks run automatically: the beats stay in order, no unverified claims, titles fit.', False),
                ('Caught', 'A failed voice step opens a pipeline-failure issue instead of quietly falling back.', False)],
      yours=[('A contractor', '20 to 30 second job-site explainers drafted from your photo library and your most common questions. You watch each cut before it posts.'),
             ('A clinic', 'Short "what to expect at your first visit" videos scripted only from your approved materials. You check every word and listen to every take.'),
             ('An agency', 'First-cut social videos for clients, each with a QA report, so account leads review a finished draft instead of a blank page.')]),

    P(slug='advanture-season', group='Content engines', spec=ADV,
      title='Review-first content workflow', desc='A review-first reel workflow with a privacy checklist and a read-only weekly review agent, for a family outdoor content brand.',
      search='Case study page with an animated diagram of a review-first social video workflow for a family outdoor brand: storyboard, edit, privacy checklist, posting, a keyword DM and a read-only Sunday review agent. Includes steps, privacy rules and honest status.',
      h1='A review-first content workflow for a family outdoor brand',
      dek='Advanture Season is my family\'s outdoor content brand on Instagram and TikTok. Reels follow a review-first workflow, a read-only agent reviews the numbers every Sunday, and the kids stay off camera.',
      tblock=[('Industry', 'Family content brand'), ('Who it serves', 'A Colorado family: mine'), ('Status', 'Workflow and weekly review running'),
              ('Built with', 'Claude, a social analytics tool, a design tool, a DM automation, a link page')],
      problem='We want the account to keep posting and keep learning what works, without hours of analytics, and without ever exposing the kids.',
      steps=['Storyboard the reel before cutting anything.',
             'Edit review-first: the cut gets reviewed before anything is scheduled. A shared editing workflow keeps the steps the same every time.',
             'Run the pre-post checklist: publish and test the comment-keyword flow, check the guide link, and check every frame for privacy.',
             'Post in a chosen slot. Commenting a keyword sends a free guide by DM.',
             'Every Sunday a read-only review agent pulls the numbers, compares them to the account\'s baselines and suggests one thing to try next week.',
             'A daily sweep agent pulls decisions and to-dos from the project chats into one task list.'],
      human=['Every editing decision, and every post', 'Privacy: kids\' faces and names stay off camera',
             'Privacy defaults are decided by me, not by an agent', 'Acting on the weekly suggestion, or not'],
      outnote='Status only. No growth or time-saved figures are claimed here.',
      outcomes=[('Worked', 'A holiday reel went through storyboard, edit and review, and the pre-post checklist flagged a frame to crop for privacy before posting.', False),
                ('Running', 'The Sunday review runs every week and is read-only. It suggests; it never posts.', False),
                ('Running', 'A daily sweep keeps decisions from getting lost in chat history.', False)],
      yours=[('A contractor', 'A before-and-after reel checklist that catches client addresses, house numbers and faces, plus a Sunday note on which jobs got attention.'),
             ('A clinic', 'A privacy check on every post (no faces, names or paperwork in frame) and a weekly review that suggests one topic to try.'),
             ('An agency', 'A review-first workflow per client, with a Sunday summary and one suggestion for each account.')]),

    P(slug='game-processor', group='Apps and internal tools', spec=POLK,
      title='Operations app for a wild game processor', desc='An operations app for a family-run game processor: drop-off form with live estimates, butcher queue, time clock and owner screens.',
      search='Case study page with an animated diagram of an operations web app for a small meat processing shop: drop-off form with a live estimate, front desk, butcher queue, finalize gate, invoice, planned texting and tap to pay, time clock and owner review. Status: built, owner pilot pending.',
      h1='Operations app for a wild game processor',
      dek='Built for a family-run game processing shop, as family help rather than a paid project. One web app for drop-off, the butcher queue, the time clock and the owner\'s screens.',
      tblock=[('Industry', 'Wild game processing'), ('Who it serves', 'A family-run shop: owner, front desk, butchers'), ('Status', 'Built, owner pilot pending'),
              ('Built with', 'A low-code app builder, a hosted database, phones and tablets')],
      problem='Drop-off is a paper form. Time sheets are paper. Customers get after-the-fact texts when an order is ready.',
      steps=['The customer fills out the drop-off form on a phone or a counter tablet, with no login, and sees a live price estimate, clearly labelled as an estimate.',
             'The front desk checks the animal in and gives it a tag number.',
             'A butcher claims the order from the queue. Animal counts are credited automatically, so nobody keeps a tally on a sheet.',
             'The butcher enters final weights per cut and presses Finalize. That locks the weights and creates the invoice, using the same formula as the estimate.',
             'The customer gets a text that the order is ready, and pays by tap to pay. Both are planned, not built yet.',
             'Pickup closes the order. Butchers clock in and out with a PIN on a shared tablet, and the owner approves shifts.'],
      extra='''<section class="band" aria-labelledby="h-own"><div class="wrap">
<h2 id="h-own">The owner's screens</h2>
<div class="cards">
<article class="card"><h3>Unpaid invoices</h3><p>Every open invoice in one list, with a resend-text button (texting is planned).</p></article>
<article class="card"><h3>Pay periods</h3><p>A report per butcher for each pay period, with shift approval and an export.</p></article>
<article class="card"><h3>Prices and dashboard</h3><p>A price list editor that feeds the estimates and invoices, plus a dashboard.</p></article>
</div></div></section>''',
      human=['The butcher presses Finalize', 'Edits after that need the owner\'s approval',
             'The owner approves timesheets', 'The owner sets and edits prices'],
      outnote='No results yet. The owner hasn\'t run real orders through it.',
      outcomes=[('Built', 'Drop-off form, butcher queue, time clock and owner screens are built, plus a website for the shop.', False),
                ('Pending', 'Owner pilot: the goal is for the owner to try it on real orders this season.', True),
                ('Planned', 'Texting customers and tap to pay.', True)],
      yours=[('A contractor', 'Job intake with a live estimate, a crew time clock, and an invoice built from final measurements, using the same formula as the quote.'),
             ('A clinic', 'A check-in form, a room queue, and an end-of-day list of unpaid balances with a resend button.'),
             ('An agency', 'Request intake with an estimate, a production queue, and hours tracked to each job for the owner to approve.')]),

    P(slug='command-center', group='Agent teams and automation', spec=COMMAND,
      title='Chief of staff and agent team', desc='A chief-of-staff agent and a small agent team for a one-person operator, with health checks and approval gates.',
      search='Case study page with an animated diagram of a personal command center: chat sweeps, a hub, a morning brief that checks every agent run, and a lead, researcher, builder and reviewer agent team with approval gates.',
      h1='A chief of staff and agent team for a one-person operator',
      dek='My own operating system. A chief-of-staff agent reads my work every morning, tracks every project, checks that every scheduled agent actually ran, and hands multi-step jobs to a small agent team that stops at approval gates.',
      tblock=[('Industry', 'One person, several businesses'), ('Who it serves', 'Me'), ('Status', 'Running since early December'),
              ('Built with', 'Claude scheduled tasks, a small database as the hub, read-only code checks')],
      problem='I run several projects and close to twenty scheduled agents. Things break quietly, and decisions get lost in chat history.',
      steps=['Each morning, sweep agents pull decisions, new tasks and finished items from recent chats into one hub.',
             'The morning brief checks every scheduled agent\'s last run and marks it green, yellow or red.',
             'It ranks the day\'s top three, proposes missions for multi-step work, and sends the brief to my phone.',
             'When I approve a mission, a lead agent plans it and assigns a researcher (read-only), a builder (drafts only) and a reviewer that checks work it didn\'t make.',
             'The reviewer passes the work or sends it back. Anything outward-facing, like publishing, buying something or using a metric, stops at a gate for me.',
             'A watchdog restarts stalled missions every few hours.'],
      human=['Approving missions, and every gate', 'Approving changes to other agents\' instructions',
             'Turning off scheduled tasks', 'Anything that publishes, spends or uses a number in public'],
      outnote='The hub is days old. No time-saved figures yet.',
      outcomes=[('Running', 'Set up in early December and seeded from my existing chats, documents, code and 13 scheduled tasks.', False),
                ('Worked', 'Its first mission produced a private website draft that passed review after one round of fixes, and handed me eight decisions.', False),
                ('Caught', 'It flagged open pipeline failures, warned that an agent would stall without an approved plan, and found a leftover test task.', False)],
      yours=[('A contractor', 'A morning brief across jobs, crews and unpaid invoices, plus a check that every automation actually ran overnight.'),
             ('A clinic', 'A daily operations brief for the practice manager, with tasks pulled from email and chat into one list.'),
             ('An agency', 'An agent team for client deliverables: research, draft, review, and an approval gate before anything goes to a client.')]),
]

from b2b import TILES_B2B, proofs as _b2b_proofs, hub_page as _hub_page
TILES.update(TILES_B2B)
PROOFS[3:3] = _b2b_proofs(P)
PROOFS.append(_hub_page())
for _p in PROOFS:
    if _p['slug'] == 'cash-forecast': _p['prev'] = ('reporting-agents.html', 'Agent systems for a B2B software company')
    if _p['slug'] == 'business-rules': _p['next'] = ('reporting-agents.html', 'Back to the B2B overview')

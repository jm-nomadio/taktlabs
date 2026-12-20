# takt-site

Marketing site for Takt Labs, built with Astro and hosted on Cloudflare Pages.
Private and unreleased. Nothing here is deployed to a public domain.

Start with CLAUDE.md. Source material is in reference/ (read-only).

## Launch

Launched 2026-12-20: runontakt.com is connected to the Pages project and `LAUNCHED` in
`src/site.ts` is `true`, so pages carry no `noindex` and `robots.txt` allows all and points at
`/sitemap.xml`. Setting it back to `false` hides the site from search again.

- runontakt.com: a proxied CNAME to `taktlabs-site-c6x.pages.dev`, attached under Pages > Custom
  domains. The Namecheap parking records were removed.
- taktlabs.co, www.taktlabs.co, and www.runontakt.com 301 to https://runontakt.com, keeping the
  path and query string (Single Redirect rules on each zone, with proxied `A 192.0.2.1`
  placeholder records).
- The `*.pages.dev` addresses send `X-Robots-Tag: noindex` (in `public/_headers`), so only
  runontakt.com is indexed.
- Cloudflare Access (app "taktlabs-site - Cloudflare Pages") covers only
  `*.taktlabs-site-c6x.pages.dev`, the preview URLs. Never add the bare
  `taktlabs-site-c6x.pages.dev` back: runontakt.com is served through it, so the login would
  cover the live site too (it did at launch, removed 2026-12-20).
- `site` in `astro.config.mjs` is `https://runontakt.com`: canonical links, share tags, and
  sitemap URLs.

Also in place:
- `public/_headers`: security headers (including a CSP) and long caching for hashed files.
  A new third-party script or embed needs its host added to the CSP there.
- `src/pages/404.astro`: served for any unknown path.
- `src/pages/sitemap.xml.ts`: lists the fixed pages plus every case study. Add new one-off
  pages to its list.
- Share image: `public/og.png` (every page) and `public/apple-touch-icon.png`, made from the kit by
  `npm run og` (scripts/og-image.mjs). Re-run it and commit the PNGs after a tagline or kit change.

## Audit form

The form on /audit/ is plain HTML that posts to a Cloudflare Pages Function at `/api/audit`
(`functions/api/audit.ts`). JavaScript enhances it to answer in place; without JavaScript the
function redirects back to `/audit/#sent` or `/audit/#failed`.

What the function does, in order:

1. Refuses cross-origin posts and anything but POST.
2. Honeypot (`website` field): if filled, it answers "sent" and keeps nothing.
3. Cloudflare Turnstile, if `TURNSTILE_SECRET` is set.
4. Validates and normalizes the fields into one `Lead` (`functions/_lib/lead.ts`).
5. Saves the lead to D1 first. Without the `DB` binding nothing is saved and the visitor sees
   "This form isn't connected yet…", which keeps the page's hint true.
6. Runs the senders in the background (`functions/_lib/senders/`). A failed sender is logged
   (Functions logs), never shown to the visitor.

To swap the email or CRM vendor, write senders with the `Sender` shape in
`functions/_lib/senders/types.ts` and list them in `functions/_lib/senders/index.ts`. The page
and the function don't change.

Tests: `npm test` (Node's test runner, with a fake D1 and a mocked `fetch`).

### Settings (Cloudflare Pages > the project > Settings)

Everything ships off. Each setting switches one thing on:

| Name | Kind | Turns on |
| --- | --- | --- |
| `DB` | D1 binding (Functions > Bindings) | Saving leads. Without it the form answers "not connected" |
| `PUBLIC_TURNSTILE_SITE_KEY` | Build variable | The Turnstile widget on the page (needs a rebuild) |
| `TURNSTILE_SECRET` | Secret | Turnstile verification in the function |
| `BREVO_API_KEY` | Secret | `autoReply` (confirmation email to the visitor) and `crm` (Brevo contact) |
| `NOTIFY_TO` | Variable | `notify` (email to this address, e.g. hello@runontakt.com); also needs `BREVO_API_KEY` |
| `MAIL_FROM` | Variable, optional | Sender address for both emails. Default hello@runontakt.com |
| `BREVO_AUTOREPLY_TEMPLATE_ID` | Variable, optional | Brevo template for the visitor's confirmation email. Unset, or rejected by Brevo: plain text |

Set the same values for Preview only if you want previews to save and send.

Turn Turnstile on before `BREVO_API_KEY`: the auto-reply goes to whatever address is typed into
the form. The only visitor text in it is the first name, and only when it's a single word of
letters (30 at most; otherwise "there"), so it can't carry a spammer's words or links. Turnstile
keeps bots from using it at all.

### The confirmation email (Brevo template)

The visitor's confirmation email is a Brevo template ("Audit auto-reply"), so its design and wording
are edited in Brevo (Templates > Edit), with no code change or deploy. The site sends the template
ID from `BREVO_AUTOREPLY_TEMPLATE_ID` and one param, `{{ params.FIRSTNAME }}` (the first name, or
"there"). The subject and the layout live in the template. `email/audit-autoreply.html` is the
starting design (brand colors, the kit lockup as `public/email/takt-logo-ondark.png`); after it's
in Brevo, Brevo's copy is the live one. If the template is missing or Brevo rejects it, the plain
text in `functions/_lib/senders/brevo.ts` goes out instead and the error is logged.

### Switch-on order

1. Done: the copy PR set the final hint, thank-you, and auto-reply text, and added the unticked
   marketing opt-in checkbox (field `marketing_opt_in`, value `yes`).
2. Done 2026-12-20: D1 database `taktlabs-leads`, migration applied, bound as `DB` for
   Production and Preview. Previews write to the same database, so delete test rows afterwards.
3. Done 2026-12-20: Turnstile widget "Takt Labs audit form" (Managed) for runontakt.com,
   www.runontakt.com, and taktlabs-site-c6x.pages.dev; `PUBLIC_TURNSTILE_SITE_KEY` and
   `TURNSTILE_SECRET` set for Production and Preview. `NOTIFY_TO` is set to hello@runontakt.com.
4. Done 2026-12-20: Brevo domain authenticated (brevo-code TXT, DKIM CNAMEs `brevo1`/`brevo2`
   as DNS only, DMARC `p=none` reporting to hello@runontakt.com, plus Brevo's `img.` and `r.`
   tracking CNAMEs), sender hello@runontakt.com, contact attributes created, and
   `BREVO_API_KEY` set as a secret for Production and Preview.
5. Done: redeployed. Send a test from /audit/ after any change to these settings.

### Brevo contact attributes

Create these in Brevo (Contacts > Settings > Contact attributes) before setting the key, or the
contact update fails (logged, not shown):

| Attribute | Type |
| --- | --- |
| `FULL_NAME`, `COMPANY`, `AUDIT_NOTE`, `SOURCE_PAGE`, `CONSENT_SOURCE`, `LEAD_ID` | Text |
| `CONSENT_AT` | Date |
| `MARKETING_OPT_IN` | Boolean |

The `crm` sender never adds anyone to a marketing list. `MARKETING_OPT_IN` is true only when the
visitor ticks the box on /audit/. The checkbox promises "I can stop them any time", so send updates
only as Brevo campaigns to a segment of `MARKETING_OPT_IN = true`: campaigns carry Brevo's
unsubscribe link. Never email the whole contact list.

### Brevo DNS for runontakt.com

Authenticate the domain in Brevo (Senders, domains & dedicated IPs > Domains > Add a domain) and
add the records it shows at the DNS host. Copy the exact values from Brevo; they are per account.

| Type | Name | Value |
| --- | --- | --- |
| TXT | `@` (runontakt.com) | `brevo-code:…` (domain verification, from Brevo) |
| CNAME | `brevo1._domainkey` | DKIM target from Brevo |
| CNAME | `brevo2._domainkey` | DKIM target from Brevo |
| TXT | `_dmarc` | `v=DMARC1; p=none; rua=mailto:<address that should get DMARC reports>` |

Start DMARC at `p=none` to watch reports, and tighten it later. If the domain already has a
`_dmarc` record, edit that one instead of adding a second.

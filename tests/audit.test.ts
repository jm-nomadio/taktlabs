// Tests for POST /api/audit. Run with `npm test` (Node's built-in runner; no Cloudflare needed).
import { test, beforeEach, afterEach } from 'node:test';
import assert from 'node:assert/strict';
import { onRequest } from '../functions/api/audit.ts';
import { MESSAGES } from '../functions/_lib/messages.ts';
import { HONEYPOT } from '../functions/_lib/validate.ts';
import type { Env } from '../functions/_lib/senders/types.ts';
import type { LeadDB } from '../functions/_lib/store.ts';

const ORIGIN = 'https://preview.example.pages.dev';

class FakeDB implements LeadDB {
  rows: unknown[][] = [];
  sql: string[] = [];
  fail = false;
  prepare(sql: string) {
    this.sql.push(sql);
    return { bind: (...values: unknown[]) => ({ run: async () => { if (this.fail) throw new Error('disk full'); this.rows.push(values); return {}; } }) };
  }
}

type Call = { url: string; init: RequestInit | undefined };
let calls: Call[] = [];
let fetchStatus = 201;
let turnstileOk = true;
const realFetch = globalThis.fetch;
let logged: string[] = [];
const realError = console.error;

beforeEach(() => {
  calls = []; fetchStatus = 201; turnstileOk = true; logged = [];
  globalThis.fetch = (async (url: string | URL | Request, init?: RequestInit) => {
    const u = String(url);
    calls.push({ url: u, init });
    if (u.includes('turnstile')) return new Response(JSON.stringify({ success: turnstileOk }), { status: 200 });
    return new Response('{}', { status: fetchStatus });
  }) as typeof fetch;
  console.error = (m: string) => { logged.push(m); };
});
afterEach(() => { globalThis.fetch = realFetch; console.error = realError; });

function form(extra: Record<string, string> = {}): FormData {
  const f = new FormData();
  const base: Record<string, string> = { name: ' Pat Doe ', business: 'Doe Plumbing', email: 'Pat@Example.com', week: 'Quotes take all evening.', source_page: '/audit/', [HONEYPOT]: '' };
  for (const [k, v] of Object.entries({ ...base, ...extra })) f.append(k, v);
  return f;
}

async function post(env: Env, body: FormData, opts: { json?: boolean; origin?: string; method?: string } = {}) {
  const headers: Record<string, string> = { origin: opts.origin ?? ORIGIN, 'user-agent': 'test' };
  if (opts.json !== false) headers.accept = 'application/json';
  const request = new Request(`${ORIGIN}/api/audit`, { method: opts.method ?? 'POST', body: opts.method === 'GET' ? undefined : body, headers });
  const pending: Promise<unknown>[] = [];
  const res = await onRequest({ request, env, waitUntil: (p) => { pending.push(p); } });
  await Promise.all(pending);
  return res;
}

test('without the DB binding nothing is saved and the visitor sees "unavailable"', async () => {
  const res = await post({ BREVO_API_KEY: 'k', NOTIFY_TO: 'hello@runontakt.com' }, form());
  assert.equal(res.status, 503);
  assert.deepEqual(await res.json(), { ok: false, message: MESSAGES.unavailable });
  assert.equal(calls.length, 0);
});

test('a valid post is saved once, normalized, and gets the thank-you', async () => {
  const db = new FakeDB();
  const res = await post({ DB: db }, form());
  assert.equal(res.status, 200);
  assert.deepEqual(await res.json(), { ok: true, message: MESSAGES.sent });
  assert.equal(db.rows.length, 1);
  const row = db.rows[0]!;
  assert.equal(row[2], 'Pat Doe');
  assert.equal(row[4], 'pat@example.com');
  assert.equal(row[7], 0, 'marketing_opt_in defaults to false');
  assert.match(db.sql[0]!, /^INSERT INTO leads \(id, created_at, name, business, email, week, source_page, marketing_opt_in, consent_at, consent_source, user_agent, country\)/);
  assert.equal(calls.length, 0, 'no senders without keys');
});

test('without JavaScript the browser is sent back to the page', async () => {
  const ok = await post({ DB: new FakeDB() }, form(), { json: false });
  assert.equal(ok.status, 303);
  assert.equal(ok.headers.get('location'), '/audit/#sent');
  const bad = await post({ DB: new FakeDB() }, form({ email: 'nope' }), { json: false });
  assert.equal(bad.headers.get('location'), '/audit/#failed');
  const off = await post({}, form(), { json: false });
  assert.equal(off.headers.get('location'), '/audit/#unavailable');
});

test('invalid fields are rejected and nothing is saved', async () => {
  const cases: Record<string, string>[] = [{ email: 'not-an-email' }, { name: '' }, { week: 'x'.repeat(5001) }, { business: '   ' }];
  for (const extra of cases) {
    const db = new FakeDB();
    const res = await post({ DB: db }, form(extra));
    assert.equal(res.status, 400);
    assert.equal(db.rows.length, 0);
  }
});

test('a filled honeypot looks like success but keeps nothing', async () => {
  const db = new FakeDB();
  const res = await post({ DB: db, BREVO_API_KEY: 'k' }, form({ [HONEYPOT]: 'http://spam.example' }));
  assert.equal(res.status, 200);
  assert.equal(db.rows.length, 0);
  assert.equal(calls.length, 0);
});

test('cross-origin posts and other methods are refused', async () => {
  const db = new FakeDB();
  assert.equal((await post({ DB: db }, form(), { origin: 'https://evil.example' })).status, 403);
  assert.equal((await post({ DB: db }, form(), { method: 'GET' })).status, 405);
  assert.equal(db.rows.length, 0);
});

test('Turnstile is checked only when TURNSTILE_SECRET is set', async () => {
  const db = new FakeDB();
  turnstileOk = false;
  const bad = await post({ DB: db, TURNSTILE_SECRET: 's' }, form({ 'cf-turnstile-response': 'tok' }));
  assert.equal(bad.status, 400);
  assert.equal(db.rows.length, 0);
  turnstileOk = true;
  const good = await post({ DB: db, TURNSTILE_SECRET: 's' }, form({ 'cf-turnstile-response': 'tok' }));
  assert.equal(good.status, 200);
  assert.equal(db.rows.length, 1);
  assert.ok(calls.every((c) => c.url.includes('challenges.cloudflare.com')));
});

test('with Brevo keys the three senders run with the expected payloads', async () => {
  const db = new FakeDB();
  const res = await post({ DB: db, BREVO_API_KEY: 'key-123', NOTIFY_TO: 'hello@runontakt.com' }, form());
  assert.equal(res.status, 200);
  const brevo = calls.filter((c) => c.url.startsWith('https://api.brevo.com/v3/'));
  assert.equal(brevo.length, 3);
  const bodies = brevo.map((c) => ({ url: c.url, body: JSON.parse(String(c.init?.body)), key: (c.init?.headers as Record<string, string>)['api-key'] }));
  assert.ok(bodies.every((b) => b.key === 'key-123'));
  const [notify, autoReply, crm] = bodies;
  assert.equal(notify!.url, 'https://api.brevo.com/v3/smtp/email');
  assert.deepEqual(notify!.body.to, [{ email: 'hello@runontakt.com' }]);
  assert.equal(notify!.body.sender.email, 'hello@runontakt.com');
  assert.equal(notify!.body.replyTo.email, 'pat@example.com');
  assert.equal(autoReply!.body.to[0].email, 'pat@example.com');
  assert.equal(autoReply!.body.sender.email, 'hello@runontakt.com');
  assert.ok(!('htmlContent' in notify!.body) && !('htmlContent' in autoReply!.body), 'plain text only');
  assert.ok(!JSON.stringify(autoReply!.body).includes('Quotes take all evening') && !JSON.stringify(autoReply!.body).includes('Pat Doe'), 'auto-reply carries no visitor text');
  assert.equal(crm!.url, 'https://api.brevo.com/v3/contacts');
  assert.equal(crm!.body.updateEnabled, true);
  assert.equal(crm!.body.attributes.MARKETING_OPT_IN, false);
  assert.equal(crm!.body.attributes.CONSENT_SOURCE, '/audit/');
  assert.ok(crm!.body.attributes.CONSENT_AT);
});

test('the opt-in checkbox is saved and sent to Brevo only when ticked', async () => {
  for (const [extra, stored, sent] of [[{ marketing_opt_in: 'yes' }, 1, true], [{}, 0, false]] as const) {
    calls = [];
    const db = new FakeDB();
    const res = await post({ DB: db, BREVO_API_KEY: 'k' }, form(extra));
    assert.equal(res.status, 200);
    assert.equal(db.rows[0]![7], stored);
    const crm = calls.find((c) => c.url.endsWith('/contacts'));
    assert.equal(JSON.parse(String(crm!.init?.body)).attributes.MARKETING_OPT_IN, sent);
  }
});

test('notify needs NOTIFY_TO; without it only autoReply and crm run', async () => {
  await post({ DB: new FakeDB(), BREVO_API_KEY: 'k' }, form());
  const urls = calls.map((c) => c.url);
  assert.deepEqual(urls, ['https://api.brevo.com/v3/smtp/email', 'https://api.brevo.com/v3/contacts']);
  assert.equal(JSON.parse(String(calls[0]!.init?.body)).to[0].email, 'pat@example.com');
});

test('a failing sender is logged and the visitor still gets the thank-you', async () => {
  fetchStatus = 500;
  const res = await post({ DB: new FakeDB(), BREVO_API_KEY: 'secret-key', NOTIFY_TO: 'hello@runontakt.com' }, form());
  assert.equal(res.status, 200);
  assert.equal(logged.length, 3);
  assert.ok(logged.every((m) => m.startsWith('audit: sender ') && !m.includes('secret-key') && !m.includes('pat@example.com')));
});

test('a failed D1 save shows "unavailable" and runs no senders', async () => {
  const db = new FakeDB(); db.fail = true;
  const res = await post({ DB: db, BREVO_API_KEY: 'k', NOTIFY_TO: 'x@y.z' }, form());
  assert.equal(res.status, 503);
  assert.equal(calls.length, 0);
});

/**
 * POST /api/audit: the audit form's endpoint (Cloudflare Pages Function).
 *
 * Order: same-origin check, honeypot, Turnstile (if TURNSTILE_SECRET), validation,
 * one normalized Lead, save to D1 (binding DB), then the senders in the background.
 * Without the DB binding nothing is saved and the visitor sees the "isn't connected"
 * message. Sender failures are logged, never shown. Every outside service is off until
 * its env var exists; see README, "Audit form".
 */
import { buildLead } from '../_lib/lead.ts';
import { MESSAGES, type MessageKey } from '../_lib/messages.ts';
import { saveLead } from '../_lib/store.ts';
import { verifyTurnstile } from '../_lib/turnstile.ts';
import { validate } from '../_lib/validate.ts';
import { runSenders } from '../_lib/senders/index.ts';
import type { Env } from '../_lib/senders/types.ts';

interface Ctx {
  request: Request;
  env: Env;
  waitUntil(p: Promise<unknown>): void;
}

const PAGE = '/audit/';

function reply(request: Request, status: number, key: MessageKey): Response {
  const wantsJson = (request.headers.get('accept') ?? '').includes('application/json');
  if (wantsJson) {
    return new Response(JSON.stringify({ ok: key === 'sent', message: MESSAGES[key] }), {
      status,
      headers: { 'content-type': 'application/json; charset=utf-8', 'cache-control': 'no-store' },
    });
  }
  // No JavaScript: back to the page, where CSS :target shows the matching note.
  const anchor = key === 'sent' ? '#sent' : key === 'unavailable' ? '#unavailable' : '#failed';
  return new Response(null, { status: 303, headers: { location: PAGE + anchor, 'cache-control': 'no-store' } });
}

/** One handler for every method, so non-POST requests get a clean 405. */
export async function onRequest(ctx: Ctx): Promise<Response> {
  if (ctx.request.method !== 'POST') {
    return new Response('Method Not Allowed', { status: 405, headers: { allow: 'POST' } });
  }
  return handlePost(ctx);
}

async function handlePost({ request, env, waitUntil }: Ctx): Promise<Response> {
  const url = new URL(request.url);
  const origin = request.headers.get('origin');
  if (origin && origin !== url.origin) return new Response('Forbidden', { status: 403 });

  let form: FormData;
  try {
    form = await request.formData();
  } catch {
    return reply(request, 400, 'invalid');
  }

  const checked = validate(form);
  // Bots that fill the honeypot get the normal thank-you and nothing is kept.
  if (!checked.ok && checked.spam) return reply(request, 200, 'sent');

  if (env.TURNSTILE_SECRET) {
    const token = form.get('cf-turnstile-response');
    const ok = await verifyTurnstile(typeof token === 'string' ? token : '', env.TURNSTILE_SECRET, request.headers.get('cf-connecting-ip'));
    if (!ok) return reply(request, 400, 'invalid');
  }

  if (!checked.ok) return reply(request, 400, 'invalid');
  if (!env.DB) return reply(request, 503, 'unavailable');

  const cf = (request as Request & { cf?: { country?: string } }).cf;
  const lead = buildLead(checked.input, { userAgent: request.headers.get('user-agent') ?? '', country: cf?.country ?? '' });

  try {
    await saveLead(env.DB, lead);
  } catch (e) {
    console.error(`audit: D1 save failed: ${e instanceof Error ? e.message : String(e)}`);
    return reply(request, 503, 'unavailable');
  }

  waitUntil(runSenders(lead, env));
  return reply(request, 200, 'sent');
}

import type { LeadInput } from './lead.ts';

/** Name of the honeypot field. People never see it; bots tend to fill it in. */
export const HONEYPOT = 'website';

const LIMITS = { name: 200, business: 200, email: 254, week: 5000, source_page: 200 } as const;
const EMAIL = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;

export type Validated = { ok: true; input: LeadInput } | { ok: false; spam?: true };

function field(form: FormData, key: string): string {
  const v = form.get(key);
  return typeof v === 'string' ? v.trim() : '';
}

/** Checks the honeypot and every field, and returns trimmed, normalized values. */
export function validate(form: FormData): Validated {
  if (field(form, HONEYPOT) !== '') return { ok: false, spam: true };
  const name = field(form, 'name');
  const business = field(form, 'business');
  const email = field(form, 'email').toLowerCase();
  const week = field(form, 'week');
  let source_page = field(form, 'source_page') || '/audit/';
  if (!source_page.startsWith('/') || source_page.length > LIMITS.source_page) source_page = '/audit/';
  if (!name || name.length > LIMITS.name) return { ok: false };
  if (!business || business.length > LIMITS.business) return { ok: false };
  if (!email || email.length > LIMITS.email || !EMAIL.test(email)) return { ok: false };
  if (!week || week.length > LIMITS.week) return { ok: false };
  // Reserved: the opt-in checkbox is not on the page yet, so this is always false today.
  const marketing_opt_in = field(form, 'marketing_opt_in') === 'yes';
  return { ok: true, input: { name, business, email, week, source_page, marketing_opt_in } };
}

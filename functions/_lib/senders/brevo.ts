import type { Lead } from '../lead.ts';
import type { Env, Sender } from './types.ts';

const API = 'https://api.brevo.com/v3';
const DEFAULT_FROM = 'hello@runontakt.com';

async function brevo(path: string, env: Env, body: unknown): Promise<void> {
  const res = await fetch(`${API}${path}`, {
    method: 'POST',
    headers: { 'api-key': env.BREVO_API_KEY ?? '', 'content-type': 'application/json', accept: 'application/json' },
    body: JSON.stringify(body),
  });
  // 201 created, 204 updated (contacts), 200/201 for email.
  if (!res.ok) throw new Error(`Brevo ${path} answered ${res.status}`);
}

const from = (env: Env) => ({ email: env.MAIL_FROM || DEFAULT_FROM, name: 'Takt Labs' });

/** Plain-text summary of a lead. Visitor text is never put into HTML. */
function summary(lead: Lead): string {
  return [
    `Name: ${lead.name}`,
    `Business: ${lead.business}`,
    `Email: ${lead.email}`,
    `Page: ${lead.source_page}`,
    `Received: ${lead.created_at}`,
    '',
    'What slows them down:',
    lead.week,
  ].join('\n');
}

/** Emails each new lead to NOTIFY_TO, with reply-to set to the visitor. */
export const notify: Sender = {
  name: 'notify',
  enabled: (env) => Boolean(env.BREVO_API_KEY && env.NOTIFY_TO),
  send: (lead, env) => brevo('/smtp/email', env, {
    sender: from(env),
    to: [{ email: env.NOTIFY_TO }],
    replyTo: { email: lead.email, name: lead.name },
    subject: `Audit request: ${lead.business.replace(/\s+/g, ' ')}`.slice(0, 150),
    textContent: summary(lead),
  }),
};

/**
 * Transactional confirmation to the visitor.
 * It carries no visitor-supplied text (not even the name), so the form can't be used to
 * send someone else an email with a spammer's words in it. Keep it that way.
 */
export const autoReply: Sender = {
  name: 'autoReply',
  enabled: (env) => Boolean(env.BREVO_API_KEY),
  send: (lead, env) => brevo('/smtp/email', env, {
    sender: from(env),
    to: [{ email: lead.email }],
    subject: 'We got your audit request',
    textContent: [
      'Hi,',
      '',
      'Thanks for asking for a free workflow audit. We read every request ourselves and will reply by email to set up a short call.',
      '',
      "If there's anything to add before then, reply to this email.",
      '',
      'Takt Labs',
      'Stop doing manual work.',
    ].join('\n'),
  }),
};

/**
 * Creates or updates the Brevo contact. The attributes must exist in Brevo
 * (see README, "Audit form"). Marketing opt-in is stored as given (the page's
 * unticked checkbox); this sender never adds the contact to a marketing list.
 */
export const crm: Sender = {
  name: 'crm',
  enabled: (env) => Boolean(env.BREVO_API_KEY),
  send: (lead, env) => brevo('/contacts', env, {
    email: lead.email,
    updateEnabled: true,
    attributes: {
      FULL_NAME: lead.name,
      COMPANY: lead.business,
      AUDIT_NOTE: lead.week.slice(0, 2000),
      SOURCE_PAGE: lead.source_page,
      CONSENT_AT: lead.consent_at,
      CONSENT_SOURCE: lead.consent_source,
      MARKETING_OPT_IN: lead.marketing_opt_in,
      LEAD_ID: lead.id,
    },
  }),
};

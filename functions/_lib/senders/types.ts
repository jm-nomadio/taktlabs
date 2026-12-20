import type { Lead } from '../lead.ts';

/** Environment variables the function reads. All optional: each one switches something on. */
export interface Env {
  DB?: import('../store.ts').LeadDB;
  TURNSTILE_SECRET?: string;
  BREVO_API_KEY?: string;
  NOTIFY_TO?: string;
  /** Sender address for both emails. Defaults to hello@runontakt.com. */
  MAIL_FROM?: string;
  /** Brevo template ID for the visitor's confirmation email. Unset: plain text. */
  BREVO_AUTOREPLY_TEMPLATE_ID?: string;
}

/**
 * A sender does one thing with a saved lead (email someone, update a CRM...).
 * To swap vendors, write new senders with this shape and list them in ./index.ts.
 * The page and the function never change.
 */
export interface Sender {
  name: string;
  /** On only when the env vars it needs exist. */
  enabled(env: Env): boolean;
  /** Throw on failure; the caller logs it and the visitor never sees it. */
  send(lead: Lead, env: Env): Promise<void>;
}

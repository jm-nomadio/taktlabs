import type { Lead } from './lead.ts';

/** Minimal slice of the D1 API this module uses (keeps tests free of Cloudflare). */
export interface LeadDB {
  prepare(sql: string): { bind(...values: unknown[]): { run(): Promise<unknown> } };
}

const COLUMNS = ['id', 'created_at', 'name', 'business', 'email', 'week', 'source_page', 'marketing_opt_in',
  'consent_at', 'consent_source', 'user_agent', 'country'] as const;

/** Saves the lead to D1. Matches migrations/0001_leads.sql. Throws if the insert fails. */
export async function saveLead(db: LeadDB, lead: Lead): Promise<void> {
  const sql = `INSERT INTO leads (${COLUMNS.join(', ')}) VALUES (${COLUMNS.map(() => '?').join(', ')})`;
  const values = COLUMNS.map((c) => (c === 'marketing_opt_in' ? (lead.marketing_opt_in ? 1 : 0) : lead[c]));
  await db.prepare(sql).bind(...values).run();
}

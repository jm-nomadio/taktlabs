import type { Lead } from '../lead.ts';
import type { Env, Sender } from './types.ts';
import { autoReply, crm, notify } from './brevo.ts';

/** The active senders. Swapping the email or CRM vendor means changing this list only. */
export const SENDERS: Sender[] = [notify, autoReply, crm];

/** Runs every enabled sender. Failures are logged, never thrown. */
export async function runSenders(lead: Lead, env: Env, senders: Sender[] = SENDERS): Promise<void> {
  const active = senders.filter((s) => s.enabled(env));
  const results = await Promise.allSettled(active.map((s) => s.send(lead, env)));
  results.forEach((r, i) => {
    if (r.status === 'rejected') {
      const reason = r.reason instanceof Error ? r.reason.message : String(r.reason);
      console.error(`audit: sender ${active[i]!.name} failed for lead ${lead.id}: ${reason}`);
    }
  });
}

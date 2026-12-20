/** One normalized lead: what gets stored in D1 and handed to every sender. */
export interface Lead {
  id: string;
  created_at: string; // ISO 8601, UTC
  name: string;
  business: string;
  email: string; // trimmed, lowercased
  week: string;
  source_page: string;
  /** The page's unticked opt-in checkbox: true only when the visitor ticks it. */
  marketing_opt_in: boolean;
  /** When and where the visitor submitted, for the CRM's consent record. */
  consent_at: string;
  consent_source: string;
  user_agent: string;
  /** Two-letter country from Cloudflare, if known. No IP address is stored. */
  country: string;
}

export interface LeadInput {
  name: string;
  business: string;
  email: string;
  week: string;
  source_page: string;
  marketing_opt_in: boolean;
}

export function buildLead(input: LeadInput, meta: { userAgent: string; country: string; now?: Date; id?: string }): Lead {
  const at = (meta.now ?? new Date()).toISOString();
  return {
    id: meta.id ?? crypto.randomUUID(),
    created_at: at,
    name: input.name,
    business: input.business,
    email: input.email,
    week: input.week,
    source_page: input.source_page,
    marketing_opt_in: input.marketing_opt_in,
    consent_at: at,
    consent_source: input.source_page,
    user_agent: meta.userAgent.slice(0, 300),
    country: meta.country.slice(0, 2),
  };
}

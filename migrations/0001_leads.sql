-- Audit form leads. Matches functions/_lib/lead.ts and functions/_lib/store.ts.
-- Apply once in the Cloudflare dashboard (D1 > database > Console), or with wrangler
-- from your own machine. Never from a Claude session.
CREATE TABLE IF NOT EXISTS leads (
  id               TEXT PRIMARY KEY,
  created_at       TEXT NOT NULL,
  name             TEXT NOT NULL,
  business         TEXT NOT NULL,
  email            TEXT NOT NULL,
  week             TEXT NOT NULL,
  source_page      TEXT NOT NULL,
  marketing_opt_in INTEGER NOT NULL DEFAULT 0, -- 1 only when the visitor ticks the opt-in checkbox
  consent_at       TEXT NOT NULL,
  consent_source   TEXT NOT NULL,
  user_agent       TEXT NOT NULL DEFAULT '',
  country          TEXT NOT NULL DEFAULT ''
);
CREATE INDEX IF NOT EXISTS leads_email ON leads (email);
CREATE INDEX IF NOT EXISTS leads_created_at ON leads (created_at);

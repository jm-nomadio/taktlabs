/**
 * Every visitor-facing string for the audit form, in one place. The page, the
 * script, and the function all read from here.
 * `unavailable` shows when nothing could be saved: while the D1 binding is missing,
 * and afterwards only on a real failure.
 */
export const MESSAGES = {
  sent: "Thanks, it's in. We'll reply by email within one business day to set up a 30-minute call.",
  invalid: 'Fill in every field, with a working email, and try again.',
  unavailable: "That didn't send, and nothing was stored. Try again in a minute.",
} as const;

export type MessageKey = keyof typeof MESSAGES;

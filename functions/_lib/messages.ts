/**
 * Every visitor-facing string for the audit form, in one place. The page, the
 * script and the function all read from here.
 * `sent` is provisional: the copy PR replaces it (and adds the opt-in checkbox).
 * `unavailable` repeats the hint the page already shows, so it stays true while
 * the D1 binding is missing.
 */
export const MESSAGES = {
  sent: 'Thanks. We got it and will be in touch.',
  invalid: 'Fill in every field, with a working email, and try again.',
  unavailable: "This form isn't connected yet, so nothing was sent. Nothing you typed was stored.",
} as const;

export type MessageKey = keyof typeof MESSAGES;

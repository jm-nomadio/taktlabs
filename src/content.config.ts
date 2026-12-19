import { defineCollection } from 'astro:content';
import { glob } from 'astro/loaders';
import { z } from 'astro/zod';

/**
 * Proof case studies: one YAML file per page in src/content/proof/, rendered by
 * src/pages/proof/[slug].astro. The proof index, small builds and websites are
 * one-off pages in src/pages/proof/.
 * Fields marked HTML are rendered as is (copy is ported word for word from site-v2).
 */
const proof = defineCollection({
  loader: glob({ pattern: '*.yaml', base: './src/content/proof' }),
  schema: z.object({
    /** Position in the prev/next chain, for reference only. */
    order: z.number().int(),
    title: z.string(),
    description: z.string(),
    /** Hero variant: .ph.A, .ph.B or .ph.C */
    ph: z.enum(['A', 'B', 'C']),
    /** HTML */
    crumb: z.string(),
    /** HTML */
    h1: z.string(),
    /** HTML */
    lede: z.string(),
    /** HTML in both fields */
    facts: z.array(z.object({ dt: z.string(), dd: z.string() })).min(1),
    /** Scene component name, see src/components/scenes/ */
    scene: z.enum([
      'Nomadio', 'FinanceAgents', 'ReportingAgents', 'BusinessRules', 'CashForecast', 'MarketingAgents',
      'QuoteBuilder', 'CommandCenter', 'GameProcessor', 'VideoPipeline', 'AdvantureSeason',
    ]),
    /** Accessible description of the hero scene */
    sceneLabel: z.string(),
    /** HTML: the page's sections between the hero and the closing call to action */
    sections: z.array(z.string()).min(1),
  }),
});

export const collections = { proof };

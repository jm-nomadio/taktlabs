---
name: Takt Labs
description: Stop doing manual work.
colors:
  paper: "#F1ECDF"
  deep-pine: "#1E3D34"
  pine: "#2F5D50"
  copper: "#D9622B"
  dune: "#B58A4F"
  cta: "#BD4F1A"
  cta-hover: "#A94316"
  cta-ink: "#FFFFFF"
  paper-shade: "#E7E3D7"
  paper-tint: "#F6F2E8"
  pine-shade: "#19342C"
  pine-tint: "#244A3F"
  pine-foot: "#12261F"
typography:
  display:
    fontFamily: "Space Grotesk Variable, Space Grotesk, system-ui, sans-serif"
    fontSize: "clamp(38px, 6.6vw, 84px)"
    fontWeight: 700
    lineHeight: 1
    letterSpacing: "-0.04em"
  headline:
    fontFamily: "Space Grotesk Variable, Space Grotesk, system-ui, sans-serif"
    fontSize: "clamp(26px, 3.6vw, 36px)"
    fontWeight: 700
    lineHeight: 1.12
    letterSpacing: "-0.01em"
  title:
    fontFamily: "Space Grotesk Variable, Space Grotesk, system-ui, sans-serif"
    fontSize: "19px"
    fontWeight: 700
    lineHeight: 1.3
  body:
    fontFamily: "Space Grotesk Variable, Space Grotesk, system-ui, sans-serif"
    fontSize: "17px"
    fontWeight: 400
    lineHeight: 1.62
  label:
    fontFamily: "JetBrains Mono Variable, JetBrains Mono, ui-monospace, monospace"
    fontSize: "12px"
    fontWeight: 700
    lineHeight: 1.33
    letterSpacing: "0.08em"
rounded:
  sm: "4px"
  md: "8px"
  lg: "12px"
spacing:
  "1": "4px"
  "2": "8px"
  "3": "12px"
  "4": "16px"
  "6": "24px"
  "8": "32px"
  "12": "48px"
  "16": "64px"
components:
  button-primary:
    backgroundColor: "{colors.cta}"
    textColor: "{colors.cta-ink}"
    rounded: "{rounded.sm}"
    padding: "12px 24px"
    height: "56px"
  button-primary-hover:
    backgroundColor: "{colors.cta-hover}"
  button-secondary:
    backgroundColor: "{colors.deep-pine}"
    textColor: "{colors.paper}"
    rounded: "{rounded.sm}"
    padding: "10px 20px"
    height: "48px"
---

# Design System: Takt Labs

<!-- Recorded 2026-12-21 from src/styles/tokens.css, global.css, and the components.
     tokens.css and CLAUDE.md are the source of truth; this file describes them for
     design tools and must not contradict them. The North Star below is our reading of the
     brand story in CLAUDE.md, not a separate decision. -->

## Overview
**Creative North Star: "The Swiss Timetable"**

Takt is the clock-face timetable: trains leave on the same minutes every hour and every
connection is made, so nothing is carried by hand. The site should feel like that
system: calm, exact, and quietly running. Work moves through it on its own; the owner
watches it arrive.

The incumbent language (site-v2, ported rule for rule) is a survey sheet: Paper and Deep
Pine grounds, topo contour texture fading from the top-right corner, mono labels, and
small animated "scenes" that show a real system doing a job. The signature image (v3) is
a split-flap board of the day's jobs beside the hero headline. A clock in its header runs a
minute every half second; at each quarter hour (every 8 seconds) the board moves up a row,
each letter flipping through a few others before it lands, and halfway on the top job turns
DONE. It is Deep Pine on any ground, with the topo lines behind it.

**Key Characteristics:**
- Two grounds only: Paper in light, Deep Pine in dark, following the device setting.
- One copper button per screen; everything else is Deep Pine on Paper (or the reverse).
- Mono for anything counted, labeled, or timed; grotesk for everything read.
- Motion shows work moving and always stops under reduced motion.

## Colors
A narrow, outdoorsy palette: two greens, a warm paper, one hot copper, and a sandy dune.

### Primary
- **Copper** (#D9622B): brand accent. As a fill only through the CTA, darkened to
  **CTA Copper** (#BD4F1A, hover #A94316) with a white label (4.89:1).

### Neutral
- **Paper** (#F1ECDF): light ground and dark-mode ink. It is the brand's paper, chosen
  in the brand book, not a default cream.
- **Deep Pine** (#1E3D34): light-mode ink and dark ground; secondary buttons.
- **Pine** (#2F5D50): lit parts and highlights inside scenes.
- **Dune** (#B58A4F): decorative hairlines and underlines only, never text.
- Panels, bands, cards, and scene colors are named shades in tokens.css, each with its
  source comment.

### Named Rules
**The One Copper Rule.** One copper call to action per screen, via Cta.astro, never two
side by side. Fake buttons in scenes are Deep Pine with a Paper label.

**The Tokens Only Rule.** No hex, rgb, or named color anywhere in src/ outside tokens.css.

## Typography
**Display and Body Font:** Space Grotesk (variable, self-hosted), a technical grotesk
with a little character in its curves.
**Label and Mono Font:** JetBrains Mono (variable, self-hosted) for labels, numbers,
prices, times, code, nav, breadcrumbs, and form labels.

### Hierarchy
- **Display** (700, clamp 38 to 84px, line-height 1, -0.04em): the hero h1 only.
- **Headline** (700, clamp 26 to 36px, 1.12): section heads.
- **Title** (700, 19px, 1.3): card and tile heads.
- **Body** (400, 17px, 1.62, measure about 62 to 66ch): running copy; ledes 18 to 20px.
- **Label** (mono 700, 12px, 0.08em tracking): eyebrows, chips, and counters.

## Layout
Content width 1180px, centered, with side padding of max(5vw, 16px). Single column on
phones; grids collapse at 980, 860, 760, 620, and 560px. Sections are separated by full
bleed bands (panel and band shades) and hairline rules. Every page works at 360px and
1280px, light and dark.

## Elevation & Depth
Flat. Depth comes from tonal layering (ground, panel, raised, card) and 1px lines in
`--line` (ink at 19%), not from shadows. Shadows appear only inside scenes, tinted with
Pine Shadow at low alpha.

## Shapes
Small, firm corners: 4px on buttons, inputs, and tools; 8 to 12px on scene frames.
Steps and dials use circles. The topo pattern is the one organic form.

## Components
- **Buttons:** primary is the copper CTA (56px tall, mono 19px label); secondary `.btn`
  is Deep Pine with Paper (inverted in dark), 48px tall, mono 16px. Focus is a 3px ink
  outline with a 3px offset.
- **Tiles:** proof cards with a scene thumbnail ("mini"), a title, and a short line, on
  the raised surface with a 1px line border; the border darkens on hover.
- **Scenes:** small animated UI plates (one per proof) that show the finished state
  without JavaScript and have a pause button.
- **Belt:** the hero's moving lanes of everyday jobs passing through a gate.
- **Dial:** the hands-on level selector (three levels).
- **Form:** 48px fields on Paper Input with a 1.5px Deep Pine border; Turnstile below.

## Do's and Don'ts
### Do:
- **Do** use only kit logos through `<Logo>`: `onlight` on Paper, `ondark` on Deep Pine or Pine.
- **Do** keep scenes still under prefers-reduced-motion and readable without JavaScript.
- **Do** keep touch targets at least 44px.
- **Do** use the topo pattern only through `--topo`, faded from the top-right corner at 55%.

### Don't:
- **Don't** use copper on anything but the one CTA.
- **Don't** use Dune for text.
- **Don't** redraw, recolor, or retype a logo, or use the retired "Run on rhythm" lockups.
- **Don't** load fonts or scripts from outside hosts without adding them to the CSP.

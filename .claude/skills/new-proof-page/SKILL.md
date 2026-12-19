---
name: new-proof-page
description: Add or update a Takt proof page from the proof inventory. Use when asked to add a proof page or case study.
disable-model-invocation: true
---
1. Ask which project it is. Only Nomadio, Advanture Season, AchieveIt (generic),
   Polk Wild Game or the Command Center qualify. Stop for anything else.
2. Read reference/build-sources/proof-inventory.md (or inventory-b2b.md for
   AchieveIt) and use only facts listed there. No new numbers, names or quotes.
3. Create src/content/proof/<slug>.yaml with the fields in src/content.config.ts
   (copy an existing file for the layout; HTML fields are rendered as is).
4. Reuse an existing scene or stub a new one in src/components/scenes/.
5. Run /preflight.
6. Open a pull request. Do not merge.

# Reference material (read-only)

Exported on 2026-12-17 from the Takt Labs project. Never built or served. Edited only when
Jonathan directs a change (brand-book/ tagline and meaning, 2026-12-19).

| Folder | From | Use |
| --- | --- | --- |
| site-v2/ | "Takt Labs site draft v2" artifact (29 files, version 1797380800-2628) | Source of truth for copy, layout and visuals. Port pages to match it. |
| build-sources/ | "Takt site build sources" artifact (tools/*.py and notes, version 1797053444-1d91) | Structure and data: page functions, scene definitions, proof inventories, reviews. |
| brand-book/ | Brand book artifact (tokens, design system, notes, JetBrains Mono fonts) | Tokens and usage rules. |
| logo-kit/svg/ | Takt_Labs_Logo_Kit.zip, svg folder (31 files) | The only logo files allowed. Phase 2 copies the confirmed set to src/assets/brand/. |

Known gaps:
- build-sources/ is older than site-v2/. Running tools/build3.py makes 17 pages and
  differs from site-v2 in every page: v2 adds the theme toggle, proof/small-builds.html
  and proof/websites.html, the _v2 logo files and screenshots, and copy edits
  (for example "We find" in place of "I find"). When the two disagree, site-v2 wins.
  Decided 2026-12-17: the site speaks as "we" everywhere.
- The logo kit has 31 SVGs; the brand rules say 29. The site uses _v2 versions of the
  favicon and horizontal lockup. Confirm the canonical set before Phase 2.
- build-sources/ notes name the employer behind the generic B2B proof and list banned
  terms. That is fine only while this repo is private. Never copy these notes into
  src/ or public/, and remove or redact them before the repo is ever made public.

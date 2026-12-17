# Phase 1 kickoff (paste into a Claude Code cloud session on this repo)

Switch to plan mode first, then paste:

Read CLAUDE.md and reference/README.md. Plan phase 1 only:
1. Scaffold a minimal Astro project in this repo root (TypeScript strict,
   static output, no adapter, no integrations yet). Keep the existing
   CLAUDE.md, README.md, .gitignore, .claude/ and reference/ as they are.
2. Make sure reference/ is never part of the build output.
3. Add npm scripts: dev, build, check (astro check), preview.
4. Add a placeholder home page that loads nothing from reference/ yet.
5. Run npm install, npm run check and npm run build, and show me the result.
6. Commit on a branch named phase-1-scaffold and open a pull request.
List the files you will create and the packages you will install.
Do not change anything until I approve the plan.

When the PR is open, check it on GitHub. Phase 2 (tokens, fonts, logo kit)
starts after you confirm the canonical logo files.

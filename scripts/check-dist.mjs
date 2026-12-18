// Fails the build if reference material ends up in dist/: any path with a
// "reference" folder, or source-only file types (notes, Python tools, zips).
import { readdirSync, statSync, existsSync } from 'node:fs';
import { join, relative } from 'node:path';

const dist = new URL('../dist', import.meta.url).pathname;

/** @param {string} dir @returns {string[]} */
function walk(dir) {
  return readdirSync(dir).flatMap((name) => {
    const p = join(dir, name);
    return statSync(p).isDirectory() ? walk(p) : [p];
  });
}

if (!existsSync(dist)) {
  console.error('check-dist: dist/ not found. Run astro build first.');
  process.exit(1);
}

const problems = walk(dist)
  .map((p) => relative(dist, p))
  .filter((p) => /(^|\/)reference(\/|$)/i.test(p) || /\.(md|py|zip)$/i.test(p));

if (problems.length) {
  console.error('check-dist: reference material found in dist/:');
  for (const p of problems) console.error('  ' + p);
  process.exit(1);
}
console.log('check-dist: dist/ has nothing from reference/.');

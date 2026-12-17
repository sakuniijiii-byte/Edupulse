#!/usr/bin/env node
// Stable, local listing of browser-schema banks. Keep Practice independent of
// GitHub's directory API on the critical chapter-open path.
import { readdir, readFile, writeFile } from 'node:fs/promises';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
export async function practiceBankIndex(dataDir = path.join(root, 'data')) {
  const files = [];
  for (const file of (await readdir(dataDir)).sort()) {
    if (!/^(biology|chemistry|physics)-[a-z0-9-]+\.json$/.test(file)) continue;
    const bank = JSON.parse(await readFile(path.join(dataDir, file), 'utf8'));
    if (bank?.document_metadata) continue; // archival PDF extraction, not a Practice bank
    const questions = Array.isArray(bank) ? bank : bank?.questions || bank?.qs;
    if (Array.isArray(questions) && questions.length) files.push(file);
  }
  return { version: 1, files };
}

if (process.argv[1] && path.resolve(process.argv[1]) === fileURLToPath(import.meta.url)) {
  const mode = process.argv[2];
  if (!['--write', '--check'].includes(mode) || process.argv.length !== 3)
    throw Error('Usage: node scripts/generate-practice-bank-index.mjs --write|--check');
  const file = path.join(root, 'data/practice-bank-index.json');
  const expected = JSON.stringify(await practiceBankIndex(), null, 2) + '\n';
  if (mode === '--write') await writeFile(file, expected);
  else if (await readFile(file, 'utf8') !== expected) throw Error(`${file} is stale; run with --write`);
  console.log(`PASS local Practice index: ${JSON.parse(expected).files.length} published banks`);
}

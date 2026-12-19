import { cp, mkdir, readdir, rm, stat, writeFile } from "node:fs/promises";
import path from "node:path";
import { fileURLToPath } from "node:url";
import { practiceBankIndex } from "./generate-practice-bank-index.mjs";

const root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "..");
const output = path.join(root, "dist");
const pdfLib = path.join(root, "node_modules/pdf-lib/dist/pdf-lib.min.js");
const excluded = new Set([
  ".git", ".github", ".cache", ".venv", "node_modules", "dist", "android", ".vercel",
  "coverage", "scripts", "source-pdfs", "package.json", "package-lock.json",
  "capacitor.config.json", "README.md", ".gitignore"
]);

// Copy each top-level project entry separately. Copying the project root
// into its own dist/ child causes Node.js ERR_FS_CP_EINVAL.
await rm(output, { recursive: true, force: true });
await mkdir(output, { recursive: true });

for (const entry of await readdir(root, { withFileTypes: true })) {
  if (excluded.has(entry.name) || entry.name.startsWith('.env')) continue;
  await cp(
    path.join(root, entry.name),
    path.join(output, entry.name),
    { recursive: true, force: true }
  );
}

// Keep the private-PDF splitter self-hosted: no external CDN or PDF upload endpoint.
await cp(pdfLib, path.join(output, "pdf-lib.min.js"));

try {
  await stat(path.join(output, "index.html"));
} catch {
  throw new Error("Build failed: root index.html was not copied into dist/.");
}

// Always reflect the banks in this exact deployment, including a bank added by
// direct upload without regenerating the checked-in development index first.
await writeFile(path.join(output, "data/practice-bank-index.json"),
  JSON.stringify(await practiceBankIndex(path.join(output, "data")), null, 2) + "\n");

console.log("EduPulse PRO web assets copied to dist/.");

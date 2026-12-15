import { cp, mkdir, readdir, rm, stat } from "node:fs/promises";
import path from "node:path";
import { fileURLToPath } from "node:url";

const root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "..");
const output = path.join(root, "dist");
const excluded = new Set([
  ".git", ".github", ".cache", ".venv", "node_modules", "dist", "android", ".vercel",
  "coverage", "scripts", "package.json", "package-lock.json",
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

try {
  await stat(path.join(output, "index.html"));
} catch {
  throw new Error("Build failed: root index.html was not copied into dist/.");
}

console.log("EduPulse PRO web assets copied to dist/.");

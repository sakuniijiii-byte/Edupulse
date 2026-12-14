import { cp, mkdir, rm, stat } from "node:fs/promises";
import path from "node:path";
import { fileURLToPath } from "node:url";

const root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "..");
const output = path.join(root, "dist");
const excluded = new Set([
  ".git", ".github", "node_modules", "dist", "android", ".vercel",
  "coverage", "scripts", "package.json", "package-lock.json",
  "capacitor.config.json", "README.md", ".gitignore"
]);

await rm(output, { recursive: true, force: true });
await mkdir(output, { recursive: true });

await cp(root, output, {
  recursive: true,
  filter(source) {
    if (source === root) return true;
    const relative = path.relative(root, source);
    const firstSegment = relative.split(path.sep)[0];
    return !excluded.has(firstSegment);
  }
});

try {
  await stat(path.join(output, "index.html"));
} catch {
  throw new Error("Build failed: root index.html was not copied into dist/.");
}

console.log("EduPulse PRO web assets copied to dist/.");

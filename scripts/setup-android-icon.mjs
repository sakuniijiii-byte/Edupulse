import { copyFile, mkdir, rm } from "node:fs/promises";
import path from "node:path";
import { fileURLToPath } from "node:url";

const root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "..");
const app = path.join(root, "android/app");
const densities = [
  ["mdpi", "icon-48.png"],
  ["hdpi", "icon-72.png"],
  ["xhdpi", "icon-96.png"],
  ["xxhdpi", "icon-144.png"],
  ["xxxhdpi", "icon-192.png"],
];

for (const [density, filename] of densities) {
  const directory = path.join(app, `src/main/res/mipmap-${density}`);
  await mkdir(directory, { recursive: true });
  const source = path.join(root, "icons", filename);
  await copyFile(source, path.join(directory, "ic_launcher.png"));
  await copyFile(source, path.join(directory, "ic_launcher_round.png"));
}

for (const name of ["ic_launcher.xml", "ic_launcher_round.xml"]) {
  await rm(path.join(app, "src/main/res/mipmap-anydpi-v26", name), { force: true });
}

console.log("EduPulse launcher icons installed into android/.");

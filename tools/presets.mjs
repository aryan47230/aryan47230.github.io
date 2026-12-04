// The five preset resumes, built from data/resume.json by compiler/engine.mjs.
//   node tools/presets.mjs                -> resumes/tex/*.tex + resumes/html/*.html, sized by resumes/presets.json
//   node tools/presets.mjs --emit ROLE N  -> print the LaTeX for ROLE with N units (used by tools/fit_presets.py)
//   node tools/presets.mjs --units ROLE   -> print the number of available units and a starting guess
// tools/fit_presets.py compiles candidates and records the largest N that fills exactly one page.
import { readFileSync, writeFileSync, mkdirSync, existsSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";
import { presetPlan, presetCtx, buildResume, toTex, toHtml, guessUnits } from "../compiler/engine.mjs";

const root = join(dirname(fileURLToPath(import.meta.url)), "..");
const data = JSON.parse(readFileSync(join(root, "data/resume.json"), "utf8"));
const arg = process.argv.slice(2);
const build = (role, n) => buildResume(data, presetPlan(data, role), n, presetCtx(data, role));
const note = (role) => `Preset: ${data.roles[role].label}`;

if (arg[0] === "--emit") {
  process.stdout.write(toTex(build(arg[1], +arg[2]), note(arg[1])));
} else if (arg[0] === "--units") {
  const p = presetPlan(data, arg[1]);
  console.log(JSON.stringify({ total: p.units.length, guess: guessUnits(data, p, presetCtx(data, arg[1])) }));
} else {
  const sizesFile = join(root, "resumes/presets.json");
  const sizes = existsSync(sizesFile) ? JSON.parse(readFileSync(sizesFile, "utf8")) : {};
  mkdirSync(join(root, "resumes/tex"), { recursive: true });
  mkdirSync(join(root, "resumes/html"), { recursive: true });
  for (const role of data.role_order) {
    const p = presetPlan(data, role);
    const n = sizes[role]?.n ?? guessUnits(data, p, presetCtx(data, role));
    const r = build(role, n);
    const name = `Aryan-Aryan-${data.roles[role].pdf}-Resume`;
    writeFileSync(join(root, `resumes/tex/${name}.tex`), toTex(r, note(role)));
    writeFileSync(join(root, `resumes/html/${role}.html`), toHtml(r) + "\n");
    console.log(role, `n=${n}${sizes[role] ? "" : " (estimated; run tools/fit_presets.py)"}`);
  }
}

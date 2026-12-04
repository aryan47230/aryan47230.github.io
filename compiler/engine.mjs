/* Resume compiler engine. One module, two hosts:
   - Node (tools/presets.mjs, tools/fit_presets.py, GitHub Actions) builds the five preset resumes.
   - The browser (compiler/app.mjs) builds a resume for a recruiter's job description.
   Input: data/resume.json (+ data/keywords.json for postings). The engine only selects,
   orders and fits existing lines; it never writes new ones. Output: LaTeX in Aryan's own
   variant of Jake Gutierrez's template (MIT), plus matching HTML for the on-page preview.

   How a resume is assembled
   1. Every line variant gets a relevance score (preset: role scores; posting: keywords +
      sentence embeddings). A line shows its best-scoring variant.
   2. The resume grows in "units", best first: adding a position or project (with its two
      best lines), or adding one more line to something already on the page.
   3. buildResume(plan, n) takes the first n units. The caller compiles, checks the page
      count, and picks the largest n that still fits one page, so every page is full. */

/* ------------------------------------------------------------------ text helpers */

export const plain = (s) => s.replace(/<[^>]+>/g, "");
const esc = (s) => String(s).replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));

const UNI = { "–": "--", "—": "---", "·": "$\\cdot$", "≈": "approx.", "²": "2", "→": "$\\rightarrow$", "×": "$\\times$", "’": "'", "“": "``", "”": "''" };
export function texEscape(s) {
  return String(s)
    .replace(/[\\&%$#_{}~^<>|]/g, (c) => ({ "\\": "\\textbackslash{}", "~": "\\textasciitilde{}", "^": "\\textasciicircum{}", "<": "$<$", ">": "$>$", "|": "$|$" }[c] || "\\" + c))
    .replace(/[–—·≈²→×’“”]/g, (c) => UNI[c]);
}
// <b>…</b> and <i>…</i> only
export function richToTex(s) {
  return s.split(/(<[bi]>.*?<\/[bi]>)/g).map((p) => {
    const m = p.match(/^<([bi])>(.*)<\/\1>$/);
    return m ? `\\${m[1] === "b" ? "textbf" : "textit"}{${texEscape(m[2])}}` : texEscape(p);
  }).join("");
}
const richToHtml = (s) => s.split(/(<[bi]>.*?<\/[bi]>)/g).map((p) => {
  const m = p.match(/^<([bi])>(.*)<\/\1>$/);
  return m ? `<${m[1]}>${esc(m[2])}</${m[1]}>` : esc(p);
}).join("");

/* ------------------------------------------------------------------ the candidate pool */

// Flatten data into entries (positions + projects) and lines, with stable ids.
export function pool(data) {
  const entries = [];
  data.experience.forEach((org, oi) => org.positions.forEach((p, pi) =>
    entries.push({ kind: "position", id: p.id, org, orgIndex: oi, posIndex: pi, title: p.title, when: p.when, lines: p.lines })));
  data.projects.forEach((p, i) => entries.push({ kind: "project", id: p.id, projIndex: i, name: p.name, when: p.when, stack: p.stack, lines: p.lines, roles: p.roles }));
  const lines = [];
  for (const e of entries) for (const l of e.lines) for (const [vi, v] of l.variants.entries())
    lines.push({ entry: e, line: l, vi, v, text: plain(v.text), context: e.kind === "project" ? e.stack.join(", ") : "" });
  return { entries, lines };
}

/* ------------------------------------------------------------------ planning */

const MIN_LINES = 2, MAX_LINES = 4;

/* score(lineVariant) -> number (higher = more relevant). Returns an ordered list of units. */
export function plan(data, score, opts = {}) {
  const { entries, lines } = pool(data);
  // best variant per line
  const best = new Map();
  for (const x of lines) {
    const s = score(x);
    const cur = best.get(x.line);
    if (!cur || s > cur.s) best.set(x.line, { ...x, s });
  }
  const ranked = (e) => e.lines.map((l) => best.get(l)).sort((a, b) => b.s - a.s);

  // greedy: repeatedly take the most valuable available unit
  const units = [];
  const taken = new Map(); // entry -> chosen line ids
  const excluded = new Set();
  const avail = () => {
    const out = [];
    for (const e of entries) {
      const r = ranked(e).filter((x) => !excluded.has(x.line.id));
      const have = taken.get(e);
      if (!have) {
        if (r.length < MIN_LINES) continue;
        if (opts.maxProjects && e.kind === "project" && [...taken.keys()].filter((k) => k.kind === "project").length >= opts.maxProjects) continue;
        const two = pickNonConflicting(r, MIN_LINES);
        if (two.length < MIN_LINES) continue;
        out.push({ type: "entry", e, add: two, value: (two[0].s + two[1].s) / 2 });
      } else if (have.length < MAX_LINES) {
        const next = r.find((x) => !have.includes(x.line.id) && !conflicts(x, have));
        if (next) out.push({ type: "line", e, add: [next], value: next.s - 0.6 * (have.length - 1) });
      }
    }
    return out.sort((a, b) => b.value - a.value);
  };
  for (let guard = 0; guard < 60; guard++) {
    const a = avail();
    if (!a.length) break;
    const u = a[0];
    units.push(u);
    taken.set(u.e, [...(taken.get(u.e) || []), ...u.add.map((x) => x.line.id)]);
    for (const x of u.add) for (const id of x.line.excludes || []) excluded.add(id);
  }
  return { units, best, score };
}
function conflicts(x, haveIds) {
  return (x.line.excludes || []).some((id) => haveIds.includes(id));
}
function pickNonConflicting(r, n) {
  const out = [];
  for (const x of r) {
    if (out.some((y) => (y.line.excludes || []).includes(x.line.id) || (x.line.excludes || []).includes(y.line.id))) continue;
    out.push(x);
    if (out.length === n) break;
  }
  return out;
}

/* ------------------------------------------------------------------ assembling */

// ctx: { skillScore(group) -> number, itemHit(item) -> bool, courseScore(course) -> number }
export function buildResume(data, p, n, ctx) {
  const chosen = new Map();
  for (const u of p.units.slice(0, n)) chosen.set(u.e, [...(chosen.get(u.e) || []), ...u.add]);

  // experience: organizations in data order (most recent first), positions in data order
  const orgs = [];
  for (const [oi, org] of data.experience.entries()) {
    const positions = org.positions
      .map((pos) => [...chosen.entries()].find(([e]) => e.kind === "position" && e.id === pos.id))
      .filter(Boolean)
      .map(([e, ls]) => ({ title: e.title, when: e.when, lines: ls.slice().sort((a, b) => b.s - a.s).map((x) => x.v.text) }));
    if (positions.length) orgs.push({ org: org.org, where: org.where, positions });
  }
  // projects: by relevance
  const projects = [...chosen.entries()]
    .filter(([e]) => e.kind === "project")
    .map(([e, ls]) => ({ e, ls, s: ls.reduce((a, x) => a + x.s, 0) / ls.length }))
    .sort((a, b) => b.s - a.s)
    .map(({ e, ls }) => ({
      name: e.name, when: e.when,
      stack: e.stack.slice().sort((a, b) => (ctx.itemHit?.(b) ? 1 : 0) - (ctx.itemHit?.(a) ? 1 : 0)),
      lines: ls.slice().sort((a, b) => b.s - a.s).map((x) => x.v.text),
    }));

  // skills: four best groups, kept in data order; matching items first
  const groups = data.skills.groups
    .map((g, i) => ({ g, i, s: ctx.skillScore(g) }))
    .sort((a, b) => b.s - a.s)
    .slice(0, 4)
    .sort((a, b) => a.i - b.i)
    .map(({ g }) => ({ label: g.label, items: g.items.slice().sort((a, b) => (ctx.itemHit?.(b) ? 1 : 0) - (ctx.itemHit?.(a) ? 1 : 0)) }));

  const E = data.education;
  const coursework = E.coursework.slice().sort((a, b) => ctx.courseScore(b) - ctx.courseScore(a)).map((c) => c.name);
  return { header: data.header, education: { ...E, coursework }, experience: orgs, projects, skills: groups, units: n };
}

/* ------------------------------------------------------------------ presets */

export function presetPlan(data, role) {
  const score = (x) => (x.line.roles[role] ?? 0) + (x.v.prefer?.includes(role) ? 0.01 : 0) - x.vi * 0.001;
  return plan(data, score, { maxProjects: 3 });
}
export function presetCtx(data, role) {
  return { skillScore: (g) => g.roles[role] ?? 0, itemHit: () => false, courseScore: (c) => c.roles[role] ?? 0 };
}

/* ------------------------------------------------------------------ LaTeX (Aryan's template) */

export const PREAMBLE = String.raw`%-------------------------
% Resume in Latex
% Author : Jake Gutierrez
% Based off of: https://github.com/sb2nov/resume
% License : MIT
% Compiled from data/resume.json by the resume compiler at aryan47230.github.io/resume.html
%------------------------

\documentclass[letterpaper,11pt]{article}

\usepackage{latexsym}
\usepackage[empty]{fullpage}
\usepackage{titlesec}
\usepackage{marvosym}
\usepackage[usenames,dvipsnames]{color}
\usepackage{verbatim}
\usepackage{enumitem}
\usepackage[hidelinks]{hyperref}
\usepackage{fancyhdr}
\usepackage[english]{babel}
\usepackage{tabularx}
\input{glyphtounicode}

\pagestyle{fancy}
\fancyhf{}
\fancyfoot{}
\renewcommand{\headrulewidth}{0pt}
\renewcommand{\footrulewidth}{0pt}

\addtolength{\oddsidemargin}{-0.5in}
\addtolength{\evensidemargin}{-0.5in}
\addtolength{\textwidth}{1in}
\addtolength{\topmargin}{-.7in}
\addtolength{\textheight}{1.3in}

\urlstyle{same}
\raggedbottom
\raggedright
\setlength{\tabcolsep}{0in}

\titleformat{\section}{
  \vspace{-4pt}\scshape\raggedright\large
}{}{0em}{}[\color{black}\titlerule \vspace{-5pt}]

\pdfgentounicode=1

\newcommand{\resumeItem}[1]{
  \item\small{
    {#1 \vspace{-2pt}}
  }
}

\newcommand{\resumeSubheading}[4]{
  \vspace{-2pt}\item
    \begin{tabular*}{0.97\textwidth}[t]{l@{\extracolsep{\fill}}r}
      \textbf{#1} & #2 \\
      \textit{\small#3} & \textit{\small #4} \\
    \end{tabular*}\vspace{-7pt}
}

\newcommand{\resumeSubSubheading}[2]{
    \item
    \begin{tabular*}{0.97\textwidth}{l@{\extracolsep{\fill}}r}
      \textit{\small#1} & \textit{\small #2} \\
    \end{tabular*}\vspace{-7pt}
}

\newcommand{\resumeProjectHeading}[2]{
    \item
    \begin{tabular*}{0.97\textwidth}{l@{\extracolsep{\fill}}r}
      \small#1 & \small#2 \\
    \end{tabular*}\vspace{-7pt}
}

\newcommand{\resumeSubItem}[1]{\resumeItem{#1}\vspace{-4pt}}
\renewcommand\labelitemii{$\vcenter{\hbox{\tiny$\bullet$}}$}

\newcommand{\resumeSubHeadingListStart}{\begin{itemize}[leftmargin=0.15in, label={}]}
\newcommand{\resumeSubHeadingListEnd}{\end{itemize}}
\newcommand{\resumeItemListStart}{\begin{itemize}}
\newcommand{\resumeItemListEnd}{\end{itemize}\vspace{-5pt}}
`;

export function toTex(r, note = "") {
  const h = r.header, E = r.education;
  const items = (ls, pad = "      ") => `${pad}\\resumeItemListStart\n${ls.map((t) => `${pad}  \\resumeItem{${richToTex(t)}}`).join("\n")}\n${pad}\\resumeItemListEnd`;
  const exp = r.experience.map((o) => o.positions.map((p, i) => i === 0
    ? `    \\resumeSubheading\n      {${texEscape(o.org)}}{${texEscape(o.where)}}\n      {${texEscape(p.title)}}{${texEscape(p.when)}}\n${items(p.lines)}`
    : `    \\resumeSubSubheading\n      {${texEscape(p.title)}}{${texEscape(p.when)}}\n${items(p.lines)}`).join("\n\n")).join("\n\n");
  const proj = r.projects.map((p) =>
    `      \\resumeProjectHeading\n          {\\textbf{${texEscape(p.name)}} $|$ \\emph{${texEscape(p.stack.join(", "))}}}{${texEscape(p.when)}}\n${items(p.lines, "          ")}`).join("\n\n");
  const skills = r.skills.map((g) => `     \\textbf{${texEscape(g.label)}}{: ${texEscape(g.items.join(", "))}}`).join(" \\\\\n");
  const links = h.links.map((l) => `    \\href{${l.url}}{\\underline{${texEscape(l.label)}}}`).join(" $|$\n");
  return `${PREAMBLE}${note ? `% ${note}\n` : ""}
%-------------------------------------------
\\begin{document}

%----------HEADING----------
\\begin{center}
    \\textbf{\\Huge \\scshape ${texEscape(h.name)}} \\\\ \\vspace{1pt}
    \\small \\href{mailto:${h.email}}{\\underline{${texEscape(h.email)}}} $|$
${links} \\\\ \\vspace{2pt}
\\end{center}


%-----------EDUCATION-----------
\\section{Education}
  \\resumeSubHeadingListStart
    \\resumeSubheading
      {${texEscape(E.school)}}{${texEscape(E.where)}}
      {${texEscape(E.degree)}}{${texEscape(E.when)}}
      \\resumeItemListStart
        \\resumeItem{Coursework: ${texEscape(E.coursework.join(", "))}}
      \\resumeItemListEnd
  \\resumeSubHeadingListEnd


%-----------EXPERIENCE-----------
\\section{Experience}
  \\resumeSubHeadingListStart

${exp}

  \\resumeSubHeadingListEnd
${r.projects.length ? `
%-----------PROJECTS-----------
\\section{Projects}
    \\resumeSubHeadingListStart
${proj}
    \\resumeSubHeadingListEnd
` : ""}
%-----------TECHNICAL SKILLS-----------
\\section{Technical Skills}
 \\begin{itemize}[leftmargin=0.15in, label={}]
    \\small{\\item{
${skills}
    }}
 \\end{itemize}

%-------------------------------------------
\\end{document}
`;
}

/* ------------------------------------------------------------------ HTML preview (same content) */

export function toHtml(r) {
  const h = r.header, E = r.education;
  const ul = (ls) => `<ul>${ls.map((t) => `<li>${richToHtml(t)}</li>`).join("")}</ul>`;
  const exp = r.experience.map((o) => `<div class="r-item">${o.positions.map((p, i) => (i === 0
    ? `<div class="r-row"><b>${esc(o.org)}</b><span>${esc(o.where)}</span></div><div class="r-row sub"><i>${esc(p.title)}</i><span>${esc(p.when)}</span></div>`
    : `<div class="r-row sub r-subsub"><i>${esc(p.title)}</i><span>${esc(p.when)}</span></div>`) + ul(p.lines)).join("")}</div>`).join("");
  const proj = r.projects.map((p) => `<div class="r-item"><div class="r-row"><span><b>${esc(p.name)}</b> | <i>${esc(p.stack.join(", "))}</i></span><span>${esc(p.when)}</span></div>${ul(p.lines)}</div>`).join("");
  const skills = r.skills.map((g) => `<p><b>${esc(g.label)}:</b> ${esc(g.items.join(", "))}</p>`).join("");
  return `<header><h1>${esc(h.name)}</h1><p><a href="mailto:${esc(h.email)}">${esc(h.email)}</a>${h.links.map((l) => ` | <a href="${esc(l.url)}">${esc(l.label)}</a>`).join("")}</p></header>
<h2>Education</h2><div class="r-item"><div class="r-row"><b>${esc(E.school)}</b><span>${esc(E.where)}</span></div><div class="r-row sub"><i>${esc(E.degree)}</i><span>${esc(E.when)}</span></div><ul><li>Coursework: ${esc(E.coursework.join(", "))}</li></ul></div>
<h2>Experience</h2>${exp}
${r.projects.length ? `<h2>Projects</h2>${proj}` : ""}
<h2>Technical Skills</h2><div class="r-skills">${skills}</div>`;
}

/* ------------------------------------------------------------------ page fitting */

/* Rough line estimate, only used to pick a starting n; the compile loop decides.
   Template text width is 7.5in: about 108 characters of \small per line. */
export function estimateLines(r) {
  const L = (t) => Math.ceil(plain(t).length / 108);
  let n = 5 + L("Coursework: " + r.education.coursework.join(", "));
  for (const o of r.experience) for (const [i, p] of o.positions.entries()) { n += i === 0 ? 2.1 : 1.1; for (const t of p.lines) n += L(t); }
  if (r.projects.length) n += 1.6;
  for (const p of r.projects) { n += 1.1; for (const t of p.lines) n += L(t); }
  n += 1.6 + r.skills.reduce((a, g) => a + Math.ceil((g.label.length + g.items.join(", ").length + 2) / 118), 0);
  return n;
}
export const LINE_TARGET = 52;
export function guessUnits(data, p, ctx) {
  let n = 1;
  while (n < p.units.length && estimateLines(buildResume(data, p, n + 1, ctx)) <= LINE_TARGET) n++;
  return n;
}

/* Find the largest n whose compiled PDF is one page. compile(n) -> Promise<pages>. */
export async function fitUnits(p, start, compile) {
  let lo = 0, hi = p.units.length + 1; // lo fits, hi doesn't
  let n = Math.max(1, Math.min(start, p.units.length));
  const cache = new Map();
  const pages = async (k) => { if (!cache.has(k)) cache.set(k, await compile(k)); return cache.get(k); };
  if ((await pages(n)) === 1) {
    lo = n;
    while (lo + 1 < hi && (await pages(lo + 1)) === 1) lo++;
    if (lo + 1 < hi) hi = lo + 1;
  } else {
    hi = n;
    while (hi - 1 > 0 && (await pages(hi - 1)) > 1) hi--;
    lo = hi - 1;
  }
  return { n: lo, tried: [...cache.entries()] };
}

/* ------------------------------------------------------------------ job descriptions */

const reEsc = (s) => s.replace(/[.*+?^${}()|[\]\\]/g, "\\$&");
export function termRegex(alias) {
  // word-ish boundaries that also work for "C++", "I2C", "Next.js"; "=X" means case-sensitive
  if (alias.startsWith("=")) return new RegExp(`(^|[^A-Za-z0-9+#])${reEsc(alias.slice(1))}(?=$|[^A-Za-z0-9+#])`);
  return new RegExp(`(^|[^a-z0-9+#])${reEsc(alias.toLowerCase())}(?=$|[^a-z0-9+#])`, "i");
}

export function requirements(jd) {
  const lines = jd.replace(/\r/g, "").split(/\n+/).map((l) => l.trim()).filter(Boolean);
  let section = "body";
  const out = [];
  for (const l of lines) {
    const low = l.toLowerCase();
    if (l.length < 80 && /^(minimum|basic|required|must[- ]have|requirements|qualifications|what you('|’)ll need|you have)/.test(low)) { section = "required"; continue; }
    if (l.length < 80 && /^(preferred|nice[- ]to[- ]have|bonus|desired|plus(es)?|additional)/.test(low)) { section = "preferred"; continue; }
    if (l.length < 80 && /^(responsibilities|what you('|’)ll do|the role|about the (role|team)|duties)/.test(low)) { section = "duties"; continue; }
    if (l.length < 80 && /^(about us|benefits|perks|compensation|equal opportunity|eeo|salary|pay range)/.test(low)) { section = "skip"; continue; }
    if (section === "skip") continue;
    for (const s of l.replace(/^[-•*·\d.)\s]+/, "").split(/(?<=[.;])\s+(?=[A-Z])/)) {
      if (/\b(pursuing|degree|bachelor|master'?s|ph\.?d|b\.?s\.?|m\.?s\.?|gpa|graduat|authoriz|sponsor|citizen|clearance|relocat|start date|summer 20\d\d)\b/i.test(s)) continue;
      if (s.split(/\s+/).length >= 3) out.push({ text: s, section });
    }
  }
  return out;
}

export function jdTerms(jd, taxonomy) {
  const reqs = requirements(jd);
  const terms = [];
  for (const t of taxonomy.terms) {
    const res = [t.term_match || t.term, ...(t.aliases || [])].map(termRegex);
    const hits = reqs.filter((r) => res.some((re) => re.test(r.text)));
    if (!hits.length && !res.some((re) => re.test(jd))) continue;
    const weight = hits.some((h) => h.section === "required") ? 2 : hits.some((h) => h.section === "duties") ? 1.6 : hits.some((h) => h.section === "preferred") ? 1 : 1.3;
    terms.push({ ...t, weight, res });
  }
  return { reqs, terms };
}
const hitTerms = (text, terms) => terms.filter((t) => t.res.some((re) => re.test(text)));

/* Posting-driven plan. sim(lineIndex, reqIndex) is cosine similarity from the in-browser
   embedding model (optional). Line index refers to pool(data).lines. */
export function postingPlan(data, taxonomy, jd, sim) {
  const { reqs, terms } = jdTerms(jd, taxonomy);
  const { lines } = pool(data);
  const roleKw = Object.fromEntries(data.role_order.map((r) => [r, terms.filter((t) => t.roles?.includes(r)).reduce((a, t) => a + t.weight, 0)]));
  const role = data.role_order.slice().sort((a, b) => roleKw[b] - roleKw[a])[0];
  const idx = new Map(lines.map((x, k) => [x, k]));
  const lineKey = (x) => lines.findIndex((y) => y.line === x.line && y.vi === x.vi);
  const semOf = (k) => (sim && reqs.length ? Math.max(...reqs.map((_, q) => sim(k, q))) : null);
  const cache = new Map();
  const score = (x) => {
    const k = idx.has(x) ? idx.get(x) : lineKey(x);
    if (cache.has(k)) return cache.get(k);
    const kw = Math.min(1, hitTerms(`${x.text}\n${x.context}`, terms).reduce((a, t) => a + t.weight, 0) / 4);
    const sem = semOf(k);
    const semN = sem === null ? null : Math.max(0, Math.min(1, (sem - 0.15) / 0.45));
    const prior = (x.line.roles[role] ?? 0) / 10;
    const s = 10 * (semN === null ? 0.65 * kw + 0.35 * prior : 0.45 * semN + 0.35 * kw + 0.2 * prior);
    cache.set(k, s);
    return s;
  };
  const p = plan(data, score, { maxProjects: 3 });
  const itemHit = (item) => terms.some((t) => t.res.some((re) => re.test(item)));
  const ctx = {
    itemHit,
    skillScore: (g) => g.items.filter(itemHit).length * 3 + (g.roles[role] ?? 0) / 2,
    courseScore: (c) => (c.roles[role] ?? 0) + 4 * terms.filter((t) => [c.name, ...(c.aliases || [])].some((a) => t.res.some((re) => re.test(a)))).length,
  };
  return { plan: p, ctx, role, reqs, terms };
}

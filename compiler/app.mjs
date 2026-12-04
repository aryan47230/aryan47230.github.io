/* Resume compiler UI (resume.html). Engine: ./engine.mjs. Data: ../data/*.json.
   The job description never leaves the browser: parsing, keyword extraction, embeddings
   (transformers.js, all-MiniLM-L6-v2) and ranking all run here. Only the finished LaTeX
   source is POSTed to LaTeX-on-HTTP to produce the PDF. */
// engine and data carry the same ?v= cache-buster as this file
const V = new URL(import.meta.url).search;
const { presetPlan, presetCtx, buildResume, postingPlan, pool, requirements, guessUnits, fitUnits, toTex, toHtml } = await import(`./engine.mjs${V}`);

const $ = (s) => document.querySelector(s);
const $$ = (s) => [...document.querySelectorAll(s)];
const esc = (s) => String(s).replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));
const LATEX_API = "https://latex.ytotech.com/builds/sync";
const TF_URL = "https://cdn.jsdelivr.net/npm/@huggingface/transformers@3";
const PDFJS = "https://cdn.jsdelivr.net/npm/pdfjs-dist@4.10.38/build/pdf.min.mjs";
const MODEL = "Xenova/all-MiniLM-L6-v2";

const [data, taxonomy, sizes] = await Promise.all([
  fetch(`data/resume.json${V}`).then((r) => r.json()),
  fetch(`data/keywords.json${V}`).then((r) => r.json()),
  fetch(`resumes/presets.json${V}`).then((r) => (r.ok ? r.json() : {})).catch(() => ({})),
]);
function presetResume(role) {
  const p = presetPlan(data, role), ctx = presetCtx(data, role);
  return buildResume(data, p, sizes[role]?.n ?? guessUnits(data, p, ctx), ctx);
}
let pdfjsLib = null;
async function pdfjs() {
  if (!pdfjsLib) {
    pdfjsLib = await import(PDFJS);
    pdfjsLib.GlobalWorkerOptions.workerSrc = PDFJS.replace("pdf.min.mjs", "pdf.worker.min.mjs");
  }
  return pdfjsLib;
}
const PDF = (r) => `resumes/Aryan-Aryan-${data.roles[r].pdf}-Resume.pdf`;
const TEX = (r) => `resumes/tex/Aryan-Aryan-${data.roles[r].pdf}-Resume.tex`;

/* ---------- view: web preview vs compiled PDF ---------- */
let current = { kind: "preset", role: null, pdfUrl: null };
function setView(v) {
  $$(".rc-seg button").forEach((b) => b.setAttribute("aria-pressed", String(b.dataset.view === v)));
  $("#paper").hidden = v !== "web";
  $("#pdf").hidden = v !== "pdf";
  if (v === "pdf" && current.pdfUrl && $("#pdf").dataset.src !== current.pdfUrl) {
    $("#pdf").src = current.pdfUrl + "#view=FitH&toolbar=0";
    $("#pdf").dataset.src = current.pdfUrl;
  }
}
$$(".rc-seg button").forEach((b) => b.addEventListener("click", () => {
  if (b.dataset.view === "pdf" && !current.pdfUrl) return;
  setView(b.dataset.view);
}));

/* ---------- tabs ---------- */
function tab(which) {
  for (const t of ["preset", "jd"]) {
    $(`#tab-${t}`).setAttribute("aria-selected", String(t === which));
    $(`#panel-${t}`).hidden = t !== which;
  }
  if (which === "preset") { $("#metrics").hidden = true; showPreset(current.role || startRole()); }
  else if (current.tailored) showTailored(current.tailored);
  else { $("#metrics").hidden = true; }
}
$("#tab-preset").addEventListener("click", () => tab("preset"));
$("#tab-jd").addEventListener("click", () => tab("jd"));

/* ---------- presets ---------- */
function startRole() {
  const r = document.documentElement.dataset.role;
  return data.role_order.includes(r) ? r : "hw";
}
function showPreset(role) {
  current = { ...current, kind: "preset", role, pdfUrl: PDF(role) };
  $$(".rc-role").forEach((b) => b.setAttribute("aria-pressed", String(b.dataset.role === role)));
  $("#paper").innerHTML = toHtml(presetResume(role));
  $("#viewtitle").textContent = `${data.roles[role].label} preset`;
  $("#preset-acts").innerHTML = `<a class="btn solid" href="${PDF(role)}" target="_blank" rel="noopener">Open LaTeX PDF</a><a class="btn" href="${TEX(role)}" download>.tex source</a><a class="rc-link" href="resume-${role}.html">Web version</a>`;
  $("#pdf").dataset.src = ""; setView($("#pdf").hidden ? "web" : "pdf");
}
$$(".rc-role").forEach((b) => b.addEventListener("click", () => showPreset(b.dataset.role)));

/* ---------- job description input ---------- */
$("#jdfile").addEventListener("change", async (e) => {
  const f = e.target.files[0];
  if (!f) return;
  if (/\.pdf$/i.test(f.name) || f.type === "application/pdf") {
    $("#jd").value = "Reading PDF…";
    try {
      const doc = await (await pdfjs()).getDocument({ data: await f.arrayBuffer() }).promise;
      const pages = [];
      for (let i = 1; i <= doc.numPages; i++) {
        const c = await (await doc.getPage(i)).getTextContent();
        let line = "", out = [], lastY = null;
        for (const it of c.items) { if (lastY !== null && Math.abs(it.transform[5] - lastY) > 2) { out.push(line); line = ""; } line += it.str; lastY = it.transform[5]; }
        out.push(line); pages.push(out.join("\n"));
      }
      $("#jd").value = pages.join("\n");
    } catch (err) { $("#jd").value = ""; alert("Couldn't read that PDF. Paste the text instead."); }
  } else $("#jd").value = await f.text();
});

const SAMPLE = `FPGA Design Engineering Intern (Summer 2027)

About the role
Join our hardware team building FPGA-based control and data systems for next-generation vehicles. You will write and verify RTL, bring designs up on real boards, and help debug timing and integration issues with firmware engineers.

Responsibilities
- Design and implement digital logic in SystemVerilog or VHDL for Xilinx/AMD FPGAs
- Write testbenches and run simulation to verify RTL against a reference model
- Close timing and analyze utilization reports in Vivado
- Integrate FPGA logic with embedded processors over AXI, I2C, SPI and UART
- Bring up hardware in the lab using oscilloscopes and logic analyzers
- Write Python scripts to automate testing and analyze results

Required qualifications
- Pursuing a BS or MS in Electrical or Computer Engineering
- Coursework or project experience in digital design and computer architecture
- Experience with Verilog or SystemVerilog
- Familiarity with C or C++ for embedded systems

Preferred qualifications
- Experience with UVM or formal verification
- Knowledge of fixed-point arithmetic and DSP
- Experience with CAN or automotive networks
- Linux and Git`;
$("#sample").addEventListener("click", () => { $("#jd").value = SAMPLE; $("#jd").focus(); });

/* ---------- pipeline ---------- */
const step = (k, state, note) => {
  const li = $(`#pipe [data-step="${k}"]`);
  li.dataset.state = state;
  if (note !== undefined) li.querySelector("span").textContent = note;
};
const tick = () => new Promise((r) => requestAnimationFrame(() => setTimeout(r, 140)));

let extractor = null;
async function embed(texts) {
  if (!extractor) {
    const { pipeline, env } = await import(TF_URL);
    env.allowLocalModels = false;
    extractor = await pipeline("feature-extraction", MODEL, { dtype: "q8" });
  }
  const out = await extractor(texts, { pooling: "mean", normalize: true });
  return out.tolist();
}
const dot = (a, b) => a.reduce((s, x, i) => s + x * b[i], 0);

let running = false;
$("#run").addEventListener("click", async () => {
  const jd = $("#jd").value.trim();
  if (running) return;
  if (jd.split(/\s+/).length < 25) { $("#jd").focus(); $("#jd").setAttribute("aria-invalid", "true"); return; }
  $("#jd").removeAttribute("aria-invalid");
  running = true; $("#run").disabled = true;
  $$("#pipe li").forEach((li) => (li.dataset.state = "wait"));
  $("#pipe").classList.add("on");
  try {
    step("parse", "run"); await tick();
    const reqs = requirements(jd);
    step("parse", "ok", "Posting read");

    step("extract", "run"); await tick();
    const lines = pool(data).lines;
    step("extract", "ok", "Done");

    step("embed", "run", "Loading the MiniLM model (about 25 MB, first time only)…");
    let sim = null;
    try {
      const vecs = await embed([...lines.map((l) => l.context ? `${l.text} (${l.context})` : l.text), ...reqs.map((r) => r.text)]);
      const L = vecs.slice(0, lines.length), Q = vecs.slice(lines.length);
      sim = (k, q) => dot(L[k], Q[q]);
      step("embed", "ok", "Done, in your browser");
    } catch (err) {
      console.warn(err);
      step("embed", "skip", "Skipped; using keyword matching");
    }

    step("rank", "run"); await tick();
    const t = postingPlan(data, taxonomy, jd, sim);
    step("rank", "ok", "Done");

    // Fit: start from the line estimate, then let the real compiler decide.
    step("fit", "run"); await tick();
    const build = (n) => buildResume(data, t.plan, n, t.ctx);
    const texOf = (n) => toTex(build(n), "Tailored to a job description by the resume compiler");
    const start = guessUnits(data, t.plan, t.ctx);
    show(build(start), texOf(start), null);
    step("fit", "ok", "Estimated");

    step("typeset", "run"); await tick();
    step("typeset", "ok", "LaTeX written");

    step("compile", "run", "pdflatex on LaTeX-on-HTTP…");
    const pdfs = new Map();
    let compiles = 0;
    try {
      const { n } = await fitUnits(t.plan, start, async (k) => {
        if (++compiles > 5) throw new Error("too many compiles");
        step("compile", "run", compiles === 1 ? "pdflatex on LaTeX-on-HTTP…" : "Filling the page…");
        const res = await fetch(LATEX_API, { method: "POST", headers: { "content-type": "application/json" }, body: JSON.stringify({ compiler: "pdflatex", resources: [{ main: true, content: texOf(k) }] }) });
        if (!res.ok) throw new Error(`HTTP ${res.status}`);
        const buf = await res.arrayBuffer();
        pdfs.set(k, buf);
        const doc = await (await pdfjs()).getDocument({ data: buf.slice(0) }).promise;
        return doc.numPages;
      });
      if (n < 1 || !pdfs.has(n)) throw new Error("no one-page fit");
      show(build(n), texOf(n), URL.createObjectURL(new Blob([pdfs.get(n)], { type: "application/pdf" })));
      step("fit", "ok", "One full page");
      step("compile", "ok", "PDF ready");
      setView("pdf");
    } catch (err) {
      console.warn(err);
      step("compile", "fail", "The online compiler is busy. Download the .tex or open it in Overleaf.");
    }
  } finally {
    running = false; $("#run").disabled = false;
  }
});

/* ---------- tailored result ---------- */
function overleafForm(tex) {
  return `<form action="https://www.overleaf.com/docs" method="post" target="_blank" class="rc-inline"><input type="hidden" name="encoded_snip" value="${esc(encodeURIComponent(tex))}"><input type="hidden" name="snip_name" value="Aryan-Aryan-Resume.tex"><button type="submit" class="rc-link">Open in Overleaf</button></form>`;
}
function show(resume, tex, pdfUrl) {
  const texUrl = URL.createObjectURL(new Blob([tex], { type: "application/x-tex" }));
  current = { ...current, kind: "jd", tailored: { resume, tex, texUrl, pdfUrl }, pdfUrl };
  showTailored(current.tailored);
}
function showTailored({ resume, tex, texUrl, pdfUrl }) {
  $("#paper").innerHTML = toHtml(resume);
  $("#viewtitle").textContent = "Your resume";
  $("#jd-acts").innerHTML = (pdfUrl ? `<a class="btn solid" href="${pdfUrl}" download="Aryan-Aryan-Resume.pdf">Download PDF</a>` : "") +
    `<a class="btn" href="${texUrl}" download="Aryan-Aryan-Resume.tex">.tex source</a>${overleafForm(tex)}`;
  $("#metrics").hidden = true;
  if (!pdfUrl) setView("web");
}

/* ---------- start ---------- */
showPreset(startRole());
if (location.hash === "#tailor") tab("jd");

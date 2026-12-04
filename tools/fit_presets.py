"""Size each preset resume to fill exactly one page.

For every role, compile the LaTeX at growing sizes (units = entries or extra lines, best first)
and keep the largest one that is still a single page. Writes resumes/presets.json and the PDFs.

    python tools/fit_presets.py            # all roles, via LaTeX-on-HTTP
    python tools/fit_presets.py hw ai      # some roles

Needs: node, pypdf (pip install pypdf). Without network, run pdflatex locally with --local.
"""
import io, json, subprocess, sys, tempfile, time, urllib.error, urllib.request
from pathlib import Path
from pypdf import PdfReader

ROOT = Path(__file__).resolve().parent.parent
API = "https://latex.ytotech.com/builds/sync"
LOCAL = "--local" in sys.argv


def node(*a):
    return subprocess.run(["node", str(ROOT / "tools" / "presets.mjs"), *a], check=True,
                          capture_output=True, text=True, encoding="utf-8").stdout


def compile_tex(tex):
    if LOCAL:
        with tempfile.TemporaryDirectory() as d:
            (Path(d) / "r.tex").write_text(tex, encoding="utf-8")
            subprocess.run(["pdflatex", "-interaction=nonstopmode", "r.tex"], cwd=d, check=True, capture_output=True)
            return (Path(d) / "r.pdf").read_bytes()
    body = json.dumps({"compiler": "pdflatex", "resources": [{"main": True, "content": tex}]}).encode()
    for wait in (0, 20, 40, 80, 160):
        time.sleep(wait)
        try:
            req = urllib.request.Request(API, body, {"content-type": "application/json"})
            with urllib.request.urlopen(req, timeout=120) as r:
                return r.read()
        except urllib.error.HTTPError as e:
            if e.code != 429:
                raise
            print("  rate limited, waiting", flush=True)
    raise RuntimeError("LaTeX API kept refusing (429)")


def pages(pdf):
    return len(PdfReader(io.BytesIO(pdf)).pages)


def fit(role):
    info = json.loads(node("--units", role))
    total, n = info["total"], max(1, min(info["guess"], info["total"]))
    cache = {}

    def get(k):
        if k not in cache:
            pdf = compile_tex(node("--emit", role, str(k)))
            cache[k] = (pages(pdf), pdf)
            print(f"  {role} n={k}: {cache[k][0]} page(s)", flush=True)
        return cache[k]

    if get(n)[0] == 1:
        while n < total and get(n + 1)[0] == 1:
            n += 1
    else:
        while n > 1 and get(n)[0] > 1:
            n -= 1
    return n, total, get(n)[1]


def main():
    data = json.loads((ROOT / "data" / "resume.json").read_text(encoding="utf-8"))
    roles = [a for a in sys.argv[1:] if not a.startswith("--")] or data["role_order"]
    out_file = ROOT / "resumes" / "presets.json"
    sizes = json.loads(out_file.read_text()) if out_file.exists() else {}
    for role in roles:
        n, total, pdf = fit(role)
        name = f"Aryan-Aryan-{data['roles'][role]['pdf']}-Resume.pdf"
        (ROOT / "resumes" / name).write_bytes(pdf)
        sizes[role] = {"n": n, "of": total}
        print(f"{role}: n={n} of {total} -> resumes/{name}")
    out_file.write_text(json.dumps(sizes, indent=2) + "\n")
    node()  # rewrite tex + html at the fitted sizes


if __name__ == "__main__":
    main()

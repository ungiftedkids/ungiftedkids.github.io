#!/usr/bin/env python3
"""The fonts inside the pages, in the block marked <style id="fonts">, and nothing drawn before they are ready: no other font shows first.

  tools/fonts.py      after a change in fonts/, and after tools/manual.py"""
import base64, re
from pathlib import Path
HERE = Path(__file__).resolve().parents[1]
def face(family, weight, f): return f'@font-face {{ font-family: {family}; font-weight: {weight}; font-display: block; src: url(data:font/woff2;base64,{base64.b64encode((HERE / "fonts" / (f + ".woff2")).read_bytes()).decode()}) format("woff2"); }}\n'
text = face("Barlow", 400, "Barlow-400") + face("Barlow", "600 700", "Barlow-600"); all_ = text + face("BarlowSC", 700, "BarlowSemiCondensed-700") + face("Chalk", 400, "ReenieBeanie")
WAIT = '<script>(d => { const c = d.documentElement.classList, go = () => c.remove("wait"); c.add("wait"); setTimeout(go, 1000); Promise.all([...d.fonts].map(f => f.load())).then(go, go); })(document);</script>'
for page, faces in (("index.html", all_), ("bitey/manual/index.html", text), ("tape-four/manual/index.html", text), ("flippin-clams/manual/index.html", text)):
    p = HERE / page; s = p.read_text(encoding="utf-8")
    s, n = re.subn(r'<style id="fonts">.*?</style>(\n<script>.*?</script>)?', lambda m: '<style id="fonts">\n' + faces + ".wait body { visibility: hidden; }\n</style>\n" + WAIT, s, count=1, flags=re.S); assert n == 1, page
    p.write_text(s, encoding="utf-8")

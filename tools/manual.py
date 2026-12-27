#!/usr/bin/env python3
"""The manuals of the three apps, out of their own repositories: docs/MANUAL.md and its pictures become a page here.

  tools/manual.py FM1_BASE TAPE_FOUR BITEY FLIPPIN_CLAMS      the four checkouts; fm1-base's tools/manual_html.py turns the text into HTML

MPL-2.0, as fm1-base."""
import html, re, shutil, subprocess, sys, tempfile
from pathlib import Path
HERE = Path(__file__).resolve().parents[1]; base, four, bitey, clams = map(Path, sys.argv[1:5])
LOOK = {"tape-four": ("Tape Four", four, "#tape-four", "a four-track cassette recorder for Android and the M-VAVE FM-1", "--paper: #f6efe0; --sheet: #e9dfca; --rule: #cdbfa3; --ink: #1f2a27; --muted: #55605a;", "--hot: #ef5a3c; --hot-t: #f4cfc4; --cool: #2e857f; --cool-t: #c3d8d2;", "--hot-ink: #a5341c;", "light"),
        "bitey": ("Bitey", bitey, "#bitey", "chords, drums and a sampler for an Android phone", "--paper: #fff6e6; --sheet: #f6e8d2; --rule: #dccbb4; --ink: #423649; --muted: #70576b;", "--hot: #df6c92; --hot-t: #fbd9e3; --cool: #94ddc4; --cool-t: #d6f0e6;", "--hot-ink: #a24166;", "light"),
        "flippin-clams": ("Flippin Clams", clams, "#flippin-clams", "a sampler for an Android phone", "--paper: #f3eff1; --sheet: #e5dde2; --rule: #c9bdc5; --ink: #2a2632; --muted: #645a69;", "--hot: #df6a34; --hot-t: #f8d9c9; --cool: #6d6270; --cool-t: #ddd6de;", "--hot-ink: #a2441b;", "light")}
OWNER = {"flippin-clams": "fresh10160-png"}
CSS = """body { font-family: Barlow, "Helvetica Neue", Helvetica, Arial, sans-serif; }
/* the pictures as in the manuals of the other five */
figure.shot { flex-basis: 100%; } figure.shot img { width: 100%; image-rendering: auto; border-radius: 8px; box-shadow: none; } figcaption { max-width: none; }
td:first-child { font-weight: 600; padding-right: 1.2rem; }
"""
PHONE = {"bitey": "", "tape-four": ".figs { flex-wrap: nowrap; gap: 14px; } figure.shot { flex: 0 1 300px; min-width: 0; }\n"}; PHONE["flippin-clams"] = PHONE["tape-four"]   # two phones held upright, side by side
for d, (name, repo, at, what, paper, hot, hotink, scheme) in LOOK.items():
    out = HERE / d / "manual"; shutil.rmtree(out, ignore_errors=True); out.mkdir(parents=True); src = repo / "docs/MANUAL.md"; md = src.read_text(encoding="utf-8")
    with tempfile.TemporaryDirectory() as t:
        subprocess.run([sys.executable, str(base / "tools/manual_html.py"), str(src), str(Path(t) / "m.html"), "--name", name, "--repo", f"https://github.com/{OWNER.get(d, "ungiftedkids")}/{d}"], check=True, stdout=subprocess.DEVNULL); s = (Path(t) / "m.html").read_text(encoding="utf-8")
    for f in sorted(set(re.findall(r"!\[[^\]]*\]\(([^)\s]+)", md))): shutil.copy(repo / "docs" / f, out / f)
    def one(p, r):
        global s
        s, n = re.subn(p, lambda m: r, s, count=1, flags=re.S); assert n == 1, p
    one(r"--paper: #\w+; --sheet: #\w+; --rule: #\w+; --ink: #\w+; --muted: #\w+;", paper); one(r"--hot: #\w+; --hot-t: #\w+; --cool: #\w+; --cool-t: #\w+;", hot); one(r"--hot-ink: #\w+;", hotink); one(r"color-scheme: light;", f"color-scheme: {scheme};")
    one(r"</style>", CSS + PHONE[d] + "</style>")
    one(r'<meta name="description"[^>]*>', f'<meta name="description" content="{html.escape("The manual for " + name + ", " + what + ".", quote=True)}">\n<link rel="icon" href="../../img/icon.svg">\n<style id="fonts"></style>')
    one(r'<header class="site">.*?</header>', f'<header class="site"><a class="home" href="../../{at}">{name}</a><nav><a href="../../">Playground</a><a href="./" aria-current="page">Manual</a><a href="https://github.com/{OWNER.get(d, "ungiftedkids")}/{d}">Source</a></nav></header>')
    heads = re.findall(r'<h2 id="([^"]+)">(.*?)</h2>', s); assert heads[0][0] == "install", heads
    one(r'<h2 id="install">', '<nav class="contents" aria-label="Contents"><h2 id="contents">Contents</h2><ol>' + "".join(f'<li><a href="#{i}">{t}</a></li>' for i, t in heads) + '</ol></nav>\n<h2 id="install">')
    (out / "index.html").write_text(s, encoding="utf-8"); print(d, len(s), "bytes,", len(heads), "chapters")

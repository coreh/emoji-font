#!/usr/bin/env python3
"""Contact sheet of what SF Symbols names depict, from the local, git-ignored reference/sf/shapes.json. Only for looking.

  sf_sheet.py out.png name name ...      or names on standard input
"""
import html, json, subprocess, sys, tempfile
from pathlib import Path

ref = json.loads((Path(__file__).resolve().parent.parent/"reference/sf/shapes.json").read_text())
names = sys.argv[2:] or sys.stdin.read().split()
cells = "".join(f'<div><svg viewBox="{ref[n][0]}">{ref[n][1]}</svg><p>{html.escape(n)}</p></div>' if n in ref else f"<div><i>?</i><p>{html.escape(n)}</p></div>" for n in names)
page = f"""<style>body{{margin:6px;font:10px sans-serif;display:grid;grid-template-columns:repeat(14,100px)}}div{{height:92px;text-align:center}}
svg{{height:52px;max-width:88px;color:#222}}p{{margin:2px;overflow-wrap:anywhere;line-height:1}}i{{font-size:40px;color:#c00}}</style>{cells}"""
with tempfile.TemporaryDirectory() as d:
    (Path(d)/"p.html").write_text(page)
    js = f"""const {{chromium}}=require('playwright');(async()=>{{const b=await chromium.launch();const p=await b.newPage({{viewport:{{width:1420,height:200}}}});
await p.goto('file://{d}/p.html');await p.screenshot({{path:{json.dumps(str(Path(sys.argv[1]).resolve()))},fullPage:true}});await b.close()}})()"""
    subprocess.run(["node", "-e", js], check=True)

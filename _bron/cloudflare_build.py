"""Bouwstap voor Cloudflare Pages.

Kopieert enkel de publieke site naar dist/, zodat de bouwcode (_bron),
de GitHub-instellingen en de formuliercode niet online komen.
In Cloudflare Pages: Build command  python3 _bron/cloudflare_build.py
                     Output directory  dist
"""
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DIST = ROOT / "dist"
SKIP = {".git", ".github", "_bron", "dist", "CNAME", "README.md", ".gitignore", "wrangler.jsonc", "node_modules", ".wrangler"}

if DIST.exists():
    shutil.rmtree(DIST)
DIST.mkdir()
for item in ROOT.iterdir():
    if item.name in SKIP:
        continue
    if item.is_dir():
        shutil.copytree(item, DIST / item.name)
    else:
        shutil.copy2(item, DIST / item.name)

# Controle: deze mogen nooit online staan
for bad in ("_bron", ".github", ".git"):
    assert not (DIST / bad).exists(), bad
assert (DIST / "index.html").exists() and (DIST / "_headers").exists()
print("dist klaar:", sum(1 for _ in DIST.rglob("*") if _.is_file()), "bestanden")

#!/usr/bin/env python3
"""Gumawa ng release: rbz + version.json para sa mak3dplugins/kitchen-updates.
Gamit: python3 make_release.py <rbz path> <repo dir> "note en 1" "note en 2" ...
"""
import hashlib, json, os, re, shutil, subprocess, sys
if sys.argv[1] == "--pin":
    repo = sys.argv[2]
    c = subprocess.check_output(["git", "-C", repo, "rev-parse", "HEAD"], text=True).strip()
    p = os.path.join(repo, "version.json"); d = json.load(open(p))
    d["rbz_mirrors"] = [f"https://cdn.jsdelivr.net/gh/mak3dplugins/kitchen-updates@{c}/releases/Kusina_v{d['version']}.rbz"]
    json.dump(d, open(p, "w"), indent=2); print(d["rbz_mirrors"][0]); sys.exit(0)
rbz, repo = sys.argv[1], sys.argv[2]
notes = sys.argv[3:] or ["Bug fixes and improvements"]
ver = re.search(r"v(\d+\.\d+\.\d+)", os.path.basename(rbz)).group(1)
data = open(rbz, "rb").read()
os.makedirs(os.path.join(repo, "releases"), exist_ok=True)
name = f"Kusina_v{ver}.rbz"
shutil.copy(rbz, os.path.join(repo, "releases", name))
info = {
    "version": ver,
    "min_sketchup": 22,
    "notes": {"en": notes},
    "rbz": f"https://raw.githubusercontent.com/mak3dplugins/kitchen-updates/main/releases/{name}",
    # CDN muna (jsDelivr), GitHub raw ang backup. Pagkatapos i-commit at i-push ang release, patakbuhin:
    #   python3 make_release.py --pin .   (ipi-pin ang CDN link sa commit ng release, tapos commit + push ulit)
    "rbz_mirrors": [],
    "sha256": hashlib.sha256(data).hexdigest(),
    "size": len(data),
    "page": "https://mak3dplugins.gumroad.com/l/kusina",
}
json.dump(info, open(os.path.join(repo, "version.json"), "w"), indent=2)
print(json.dumps(info, indent=2))

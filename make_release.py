#!/usr/bin/env python3
"""Gumawa ng release: rbz + version.json para sa mak3dplugins/kitchen-updates.
Gamit: python3 make_release.py <rbz path> <repo dir> "note en 1" "note en 2" ...
"""
import hashlib, json, os, re, shutil, sys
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
    # CDN muna (jsDelivr, naka-pin sa git tag na v<version>); GitHub raw ang backup. Itulak ang tag pagkatapos ng commit:
    #   git tag v<version> && git push -q origin v<version>
    "rbz_mirrors": [f"https://cdn.jsdelivr.net/gh/mak3dplugins/kitchen-updates@v{ver}/releases/{name}"],
    "sha256": hashlib.sha256(data).hexdigest(),
    "size": len(data),
    "page": "https://mak3dplugins.gumroad.com/l/kusina",
}
json.dump(info, open(os.path.join(repo, "version.json"), "w"), indent=2)
print(json.dumps(info, indent=2))

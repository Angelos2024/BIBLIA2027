# -*- coding: utf-8 -*-
import json
from pathlib import Path

root = Path(__file__).resolve().parent
d = json.loads((root / "genesis_1_30.json").read_text(encoding="utf-8"))
caps = sorted(int(k) for k in d["chapters"])
print("caps", caps[0], caps[-1], "n", len(caps), "build", d.get("_buildId"))
print("30 verses", len(d["chapters"]["30"]))
print("legacy29", (root / "genesis_1_29.json").exists())
ap = json.loads((root / "aparato_sp.json").read_text(encoding="utf-8"))
vers = ap.get("versos") or {}
acaps = sorted(int(k) for k in vers if str(k).isdigit())
print("aparato caps", acaps[0] if acaps else None, acaps[-1] if acaps else None, "has30", "30" in vers)
h = (root / "index.html").read_text(encoding="utf-8")
print("title30", "1–30" in h)
print("data", "genesis_1_30.json" in h)
print("panel", 'id="panel"' in h)
print("publicar", "publicar-pages" in h)
print("defaults sp", 'id="lay-sp" checked' in h)
print("defaults morph off", 'id="lay-morph">' in h or 'id="lay-morph" >' in h)
print("morph checked leftover", 'id="lay-morph" checked' in h)
print("files", sorted(p.name for p in root.iterdir() if p.is_file()))
assert caps == list(range(1, 31))
print("OK")

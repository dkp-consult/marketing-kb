#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Vérifie les liens entre couches, remplit les concepts des sources, régénère pratique/matrice.md."""
import re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

def fm(path):
    t = path.read_text(encoding="utf-8")
    m = re.match(r"---\n(.*?)\n---\n", t, re.S)
    d = {}
    if m:
        for line in m.group(1).splitlines():
            if ":" in line:
                k, v = line.split(":", 1)
                v = v.strip()
                d[k.strip()] = [x.strip() for x in v[1:-1].split(",") if x.strip()] if v.startswith("[") else v
    return d, t

errors = []
concepts = {p.stem: p for p in (ROOT / "theorie").glob("*.md")}
methodes = {str(p.relative_to(ROOT / "pratique"))[:-3]: p for p in (ROOT / "pratique").rglob("*.md") if p.name != "matrice.md"}

# Méthodes -> concepts
rows = []
for key, p in sorted(methodes.items()):
    d, _ = fm(p)
    for c in d.get("concepts", []):
        if c not in concepts:
            errors.append(f"{key}: concept inconnu {c}")
    rows.append((d.get("levier", "?"), key, d.get("titre", key), d.get("fronts", []), d.get("chiffre_a_suivre", "")))

# Concepts -> méthodes
src_concepts = {}
for c, p in concepts.items():
    d, t = fm(p)
    for m in d.get("methodes", []):
        if m not in methodes:
            errors.append(f"theorie/{c}: méthode inconnue {m}")
    for link in re.findall(r"\]\((\.\./sources/[^)]+)\)", t):
        target = (p.parent / link).resolve()
        if not target.exists():
            errors.append(f"theorie/{c}: lien cassé {link}")
        else:
            src_concepts.setdefault(target, set()).add(c)

# Remplir le champ concepts des sources
for target, cs in src_concepts.items():
    t = target.read_text(encoding="utf-8")
    m = re.search(r"^concepts: \[(.*?)\]$", t, re.M)
    if m:
        cs = cs | {x.strip() for x in m.group(1).split(",") if x.strip() in concepts}
    t = re.sub(r"^concepts: \[.*?\]$", "concepts: [" + ", ".join(sorted(cs)) + "]", t, count=1, flags=re.M)
    target.write_text(t, encoding="utf-8")

# Tirets cadratins interdits
for p in ROOT.rglob("*.md"):
    if "—" in p.read_text(encoding="utf-8"):
        errors.append(f"tiret cadratin dans {p.relative_to(ROOT)}")

# Matrice
FRONTS = ["agence-base", "agence-acquisition", "saas"]
ORDER = ["offre", "positionnement", "copywriting", "acquisition", "conversion", "retention", "pilotage"]
out = ["# Matrice des méthodes\n", "Générée par `scripts/verifier.py`. Ne pas éditer à la main.\n",
       "| Levier | Méthode | Base clients | Acquisition PME | SaaS | Chiffre à suivre |",
       "| --- | --- | :---: | :---: | :---: | --- |"]
rows.sort(key=lambda r: (ORDER.index(r[0]) if r[0] in ORDER else 99, r[1]))
for lev, key, titre, fronts, chiffre in rows:
    marks = ["●" if f in fronts else "" for f in FRONTS]
    out.append(f"| {lev} | [{titre}]({key}.md) | " + " | ".join(marks) + f" | {chiffre} |")
(ROOT / "pratique" / "matrice.md").write_text("\n".join(out) + "\n", encoding="utf-8")

print(f"{len(concepts)} concepts, {len(methodes)} méthodes, {len(src_concepts)} sources reliées")
if errors:
    print("\n".join(errors)); sys.exit(1)
print("OK")

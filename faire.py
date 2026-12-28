#!/usr/bin/env python3
"""Fabrique un épisode « Et si… » à partir d'un fichier JSON.

  python faire.py episodes/01.json --images               une image par temps, pour contrôler avant le rendu
  python faire.py episodes/01.json -o videos/01.mp4       rendu complet (reprend où il s'est arrêté)

Format d'un épisode : voir episodes/README.md.
"""
import argparse
import hashlib
import json
import math
import os
import subprocess
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import cairo
import numpy as np

ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI))
from moteur import dessin as D, son as S  # noqa: E402

# la police des textes est fournie avec le dépôt (Poppins, licence OFL)
if "Poppins" not in subprocess.run(["fc-match", "Poppins:bold"], capture_output=True, text=True).stdout:
    (Path.home() / ".fonts").mkdir(exist_ok=True)
    (Path.home() / ".fonts" / "Poppins-Bold.ttf").write_bytes((ICI / "fonts" / "Poppins-Bold.ttf").read_bytes())
    subprocess.run(["fc-cache", "-f"])

IPS = 30
Y_SOUS_TITRES = 1468
VERSION = hashlib.sha1(b"".join((ICI / f).read_bytes() for f in ("faire.py", "moteur/dessin.py", "moteur/son.py"))).hexdigest()


def doux(t):
    t = min(max(t, 0), 1)
    return t * t * (3 - 2 * t)


DECORS = ("classe", "couloir", "cuisine", "chambre", "salon", "rue")


def verifier_episode(ep):
    """Toutes les fautes d'un épisode d'un coup, avec l'endroit, avant de calculer quoi que ce soit."""
    f = []
    P = ep.get("personnages", {})
    for c in ("titre", "voix_narrateur", "scenes"):
        if c not in ep:
            f.append(f"en-tête : « {c} » manque")
    voix = [("narrateur", ep.get("voix_narrateur", {}))] + [(n, p.get("voix", {})) for n, p in P.items()]
    for n, v in voix:
        if v.get("nom") not in S.VOIX:
            f.append(f"{n} : voix « {v.get('nom')} » inconnue ({', '.join(S.VOIX)})")

    def acteur(ou, nom, a, entree):
        if nom not in P or P[nom].get("type") == "telephone":
            f.append(f"{ou} : « {nom} » n'est pas un personnage à placer")
        if a.get("expression", "neutre") not in D.EXPR:
            f.append(f"{ou} : expression « {a['expression']} » inconnue ({', '.join(D.EXPR)})")
        if a.get("geste", "repos") not in D.GESTES:
            f.append(f"{ou} : geste « {a['geste']} » inconnu ({', '.join(D.GESTES)})")
        t = a.get("tient")
        if t and t not in P and all(ord(c) < 0x2000 for c in t):
            f.append(f"{ou} : « {t} » tenu n'est ni un personnage téléphone ni un emoji")
    for n, sc in enumerate(ep.get("scenes", []), 1):
        ou = f"scène {n}"
        if sc.get("decor") not in DECORS:
            f.append(f"{ou} : décor « {sc.get('decor')} » inconnu ({', '.join(DECORS)})")
        presents = sc.setdefault("acteurs", {})
        for nom, a in presents.items():
            acteur(ou, nom, a, True)
        if not sc.get("temps"):
            f.append(f"{ou} : aucun temps")
        for k, b in enumerate(sc.get("temps", []), 1):
            ici = f"{ou}, temps {k}"
            for nom, a in b.get("acteurs", {}).items():
                if nom not in presents:
                    f.append(f"{ici} : « {nom} » n'est pas dans les acteurs de la scène")
                else:
                    acteur(ici, nom, a, False)
            if "dit" in b:
                if not any(c.isalnum() for c in b["dit"]):
                    f.append(f"{ici} : réplique sans aucun mot")
                if b.get("qui", "narrateur") != "narrateur" and b["qui"] not in P:
                    f.append(f"{ici} : « {b['qui']} » inconnu")
            for s in ([b["son"]] if isinstance(b.get("son"), str) else b.get("son", [])):
                if s not in S.BRUITS:
                    f.append(f"{ici} : bruitage « {s} » inconnu ({', '.join(S.BRUITS)})")
            if len(b.get("bandeau", "")) > 45:
                f.append(f"{ici} : bandeau trop long, 45 caractères au maximum")
            c = b.get("camera", sc.get("camera", "large"))
            if c not in ("large", "moyen") and not (c.split(":")[0] in ("plan", "gros") and c.partition(":")[2] in presents):
                f.append(f"{ici} : caméra « {c} » impossible (large, moyen, plan:nom ou gros:nom d'un acteur présent)")
    if f:
        raise SystemExit("ÉPISODE À CORRIGER\n- " + "\n- ".join(f))


def preparer(ep):
    """Calcule les voix et le minutage : chaque temps reçoit son début, sa durée, sa bouche et ses mots."""
    t = 0
    for sc in ep["scenes"]:
        sc["debut"] = t
        for b in sc["temps"]:
            b["debut"] = t
            if b.get("dit"):
                qui = b.get("qui", "narrateur")
                voix = ep["voix_narrateur"] if qui == "narrateur" else ep["personnages"][qui]["voix"]
                b["son_voix"] = S.lire(b["audio"]) if b.get("audio") else S.dire(b["dit"], voix)
                n = len(b["son_voix"]) / S.SR
                b["avance"] = b.get("avant", 0)
                b["mots"] = S.mots(b.get("ecrit", b["dit"]), n)
                b["bouche"] = S.bouche(b["son_voix"], IPS)
                b["duree"] = max(b.get("duree", 0), b["avance"] + n + b.get("apres", .14))
            else:
                b.setdefault("duree", .6)
            b["duree"] = round(b["duree"] * IPS) / IPS
            t += b["duree"]
        sc["duree"] = t - sc["debut"]
    ep["duree"] = t


def bande_son(ep, sortie):
    s = S.fond(ep["duree"], ep.get("graine", 1)) * ep.get("volume_fond", .8)

    def poser(x, t, vol=1.0):
        d = int(t * S.SR)
        x = x[:max(len(s) - d, 0)]
        s[d:d + len(x)] += x * vol
    for k, sc in enumerate(ep["scenes"]):
        if k:
            poser(S.bruit("whoosh"), sc["debut"] - .12, .35)
        for b in sc["temps"]:
            if "son_voix" in b:
                poser(b["son_voix"], b["debut"] + b["avance"])
            for n in ([b["son"]] if isinstance(b.get("son"), str) else b.get("son", [])):
                poser(S.bruit(n), b["debut"], .6)
    S.finaliser(s, sortie)


def etats(sc, i, t):
    """Position et humeur de chaque acteur au temps i de la scène, à t secondes du début de ce temps."""
    res = {}
    for nom, base in sc["acteurs"].items():
        a = {"x": 540, "phase": len(nom) * 1.3, **base}
        for k in range(i + 1):
            ch = sc["temps"][k].get("acteurs", {}).get(nom, {})
            ecoule = t if k == i else 99
            for cle, v in ch.items():
                if cle == "x":
                    av = a["x"]
                    d = max(abs(v - av) / 620, .25)
                    f = doux(ecoule / d)
                    a["x"] = av + (v - av) * f
                    a["marche"] = f * d * 3.4 if 0 < f < 1 else 0
                elif cle != "tremble" or k == i:
                    a[cle] = v
        res[nom] = a
    return res


def cadre(sc, i, t, acteurs):
    """Caméra : (zoom, centre x, centre y), avec un passage rapide d'un cadrage à l'autre."""
    def vise(k):
        c = "large"
        for m in range(k + 1):
            c = sc["temps"][m].get("camera", c if m else sc.get("camera", "large"))
        if c == "large":
            return 1.0, 540, 960
        if c == "moyen":
            return 1.08, 540, 1010
        mode, _, qui = c.partition(":")
        a = acteurs[qui]
        zoom = {"plan": 1.28, "gros": 1.75}[mode]
        # la tête se place un peu au-dessus du milieu de l'image
        return zoom, a["x"], a.get("y", D.SOL) - 560 * D.GRAND * a.get("taille", 1) * a.get("ech", 1) + 130 / zoom
    z, x, y = vise(i)
    if i and t < .22:
        f = doux(t / .22)
        z0, x0, y0 = vise(i - 1)
        z, x, y = z0 + (z - z0) * f, x0 + (x - x0) * f, y0 + (y - y0) * f
    z *= 1 + .012 * t                                    # très léger mouvement : jamais d'image figée
    mx, my = D.L / 2 / z, D.H / 2 / z
    return z, min(max(x, mx), D.L - mx), min(max(y, my), D.H - my)


def dessiner(ep, sc, i, t, fond, zone):
    b = sc["temps"][i]
    surf = cairo.ImageSurface(cairo.FORMAT_RGB24, D.L, D.H)
    g = cairo.Context(surf)
    acteurs = etats(sc, i, t)
    for nom, a in acteurs.items():
        a["ech"] = ep["personnages"][nom].get("taille", 1)
    z, cx, cy = cadre(sc, i, t, acteurs)
    sec = b.get("secousse", 0) * max(0, 1 - t / .45)
    glob = sc["debut"] + (b["debut"] - sc["debut"]) + t
    g.save()
    g.translate(D.L / 2 + math.sin(t * 90) * sec, D.H / 2 + math.cos(t * 77) * sec)
    g.scale(z, z)
    g.translate(-cx, -cy)
    g.save(); g.scale(1 / 1.5, 1 / 1.5); g.set_source_surface(fond, -90, -90)
    g.get_source().set_filter(cairo.FILTER_BILINEAR); g.paint(); g.restore()

    k = int((t - b.get("avance", 0)) * IPS)
    ouvre = float(b["bouche"][k]) if "bouche" in b and 0 <= k < len(b["bouche"]) else 0
    qui = b.get("qui")
    # en plan serré, seul le personnage visé est dessiné : son voisin serait coupé au milieu du visage
    camera = [sc["temps"][m]["camera"] for m in range(i + 1) if "camera" in sc["temps"][m]] or [sc.get("camera", "large")]
    seul = camera[-1].partition(":")[2]
    for nom, a in sorted(acteurs.items(), key=lambda v: v[1].get("plan", 0)):
        if seul and nom != seul:
            continue
        a["cligne"] = (glob + a["phase"]) % 3.1 < .11
        p = {**ep["personnages"][nom], "_miroir": a.get("tourne")}
        mx, my = D.personnage(g, p, a, glob, ouvre if nom == qui else 0)
        tenu = a.get("tient")
        if tenu in ep["personnages"]:
            D.telephone(g, mx, my - 74, 1.12 * a.get("taille", 1), glob, ouvre if tenu == qui else 0)
        elif tenu:
            D.objet(g, tenu, mx, my - 40, 150)
    for o in ([] if seul else sc.get("objets", [])) + b.get("objets", []):
        neuf = o in b.get("objets", [])
        e = 1 + .35 * math.exp(-t * 9) * math.cos(t * 26) if neuf else 1
        D.objet(g, o["emoji"], o["x"], o["y"] + math.sin(glob * 3) * o.get("flotte", 0), o.get("taille", 160) * e,
                o.get("angle", 0))
    g.restore()

    # le bandeau de la règle est déjà là à la première image : elle sert de couverture
    # il s'efface en plan serré, où il cacherait le visage
    texte, age = None, 0
    for m in range(i + 1):
        if "bandeau" in sc["temps"][m]:
            texte, age = sc["temps"][m]["bandeau"], b["debut"] + t - sc["temps"][m]["debut"]
    if texte and z < 1.25:
        D.bandeau(g, texte, 190, 1 + .12 * math.exp(-age * 7) * math.cos(age * 24) if sc["debut"] else 1)
    if b.get("mots"):
        tv = t - b["avance"]
        groupes, cour = [], []
        for m in b["mots"]:
            if cour and (len(cour) == 3 or sum(len(x[0]) for x in cour) + len(m[0]) > 15 or cour[-1][0][-1] in ".?!…,"):
                groupes.append(cour); cour = []
            cour.append(m)
        groupes.append(cour)
        for n, gr in enumerate(groupes):
            fin = groupes[n + 1][0][1] if n + 1 < len(groupes) else b["duree"]
            if (gr[0][1] <= tv or n == 0) and tv < fin:
                actif = max([j for j, m in enumerate(gr) if m[1] <= tv], default=0)
                h, ba, ga, dr = D.sous_titre(g, [m[0] for m in gr], actif, Y_SOUS_TITRES)
                zone[:] = [min(zone[0], h), max(zone[1], ba), min(zone[2], ga), max(zone[3], dr)]
                break
    return surf


def fond_de(sc):
    f = cairo.ImageSurface(cairo.FORMAT_RGB24, int((D.L + 120) * 1.5), int((D.H + 120) * 1.5))
    g = cairo.Context(f)
    g.scale(1.5, 1.5); g.translate(60, 60)
    D.decor(g, sc["decor"])
    return f


def rendre_scene(args):
    ep, n, sortie = args
    sc = ep["scenes"][n]
    if sortie.exists():
        return json.loads(sortie.with_suffix(".zone").read_text())
    fond, zone = fond_de(sc), [9999, 0, 9999, 0]
    tmp = sortie.with_name(f"tmp-{os.getpid()}-{sortie.name}")
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr0", "-s", f"{D.L}x{D.H}",
                          "-r", str(IPS), "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "19",
                          "-pix_fmt", "yuv420p", "-threads", "1", str(tmp)], stdin=subprocess.PIPE)
    for i, b in enumerate(sc["temps"]):
        for k in range(round(b["duree"] * IPS)):
            p.stdin.write(dessiner(ep, sc, i, k / IPS, fond, zone).get_data())
    p.stdin.close()
    if p.wait():
        raise SystemExit(f"Rendu de la scène {n + 1} raté")
    sortie.with_suffix(".zone").write_text(json.dumps(zone))
    tmp.rename(sortie)
    return zone


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("episode", type=Path)
    ap.add_argument("-o", "--sortie", type=Path)
    ap.add_argument("--images", nargs="*", type=float, help="planche sans rendu : une image par temps, ou aux secondes données")
    x = ap.parse_args()
    texte = x.episode.read_text(encoding="utf-8")
    ep = json.loads(texte)
    verifier_episode(ep)
    preparer(ep)
    print(f"Durée {ep['duree']:.1f} s ; " + " | ".join(f"scène {k + 1} : {s['debut']:.1f} s" for k, s in enumerate(ep["scenes"])))
    if x.images is not None:
        x.images = x.images or [b["debut"] + b["duree"] * .6 for s in ep["scenes"] for b in s["temps"]]
        if max(x.images) >= ep["duree"]:
            raise SystemExit(f"L'épisode s'arrête à {ep['duree']:.1f} s")
        from PIL import Image
        vues = []
        for t in x.images:
            sc = [s for s in ep["scenes"] if s["debut"] <= t][-1]
            i = [k for k, b in enumerate(sc["temps"]) if b["debut"] <= t][-1]
            s = dessiner(ep, sc, i, t - sc["temps"][i]["debut"], fond_de(sc), [9999, 0, 9999, 0])
            im = Image.frombuffer("RGB", (D.L, D.H), bytes(s.get_data()), "raw", "BGRX", s.get_stride(), 1)
            vues.append(im.resize((306, 544), Image.LANCZOS))
        cols = min(6, len(vues))
        pl = Image.new("RGB", (cols * 312, -(-len(vues) // cols) * 550), "#777")
        for k, v in enumerate(vues):
            pl.paste(v, (k % cols * 312, k // cols * 550))
        f = Path(f"apercu-{x.episode.stem}.jpg"); pl.save(f, quality=90)
        print(f)
        return
    sortie = x.sortie or Path("videos") / f"{x.episode.stem}.mp4"
    sortie.parent.mkdir(parents=True, exist_ok=True)
    cle = hashlib.sha1((texte + VERSION).encode()).hexdigest()[:10]
    dossier = S.CACHE / "scenes" / cle
    dossier.mkdir(parents=True, exist_ok=True)
    fichiers = [dossier / f"{n:02d}.mp4" for n in range(len(ep["scenes"]))]
    with ProcessPoolExecutor(2) as pool:
        zones = list(pool.map(rendre_scene, [(ep, n, f) for n, f in enumerate(fichiers)]))
    bande_son(ep, dossier / "son.wav")
    (dossier / "liste.txt").write_text("".join(f"file '{f}'\n" for f in fichiers))
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(dossier / "liste.txt"), "-i",
                    str(dossier / "son.wav"), "-c:v", "copy", "-c:a", "aac", "-b:a", "160k", "-shortest", "-movflags",
                    "+faststart", str(sortie)], check=True)
    voix = {ep["voix_narrateur"]["nom"]} | {p["voix"]["nom"] for p in ep["personnages"].values()}
    zone = [round(f(z[k] for z in zones)) for k, f in enumerate((min, max, min, max))]
    credit = "Voix : " + ", ".join(sorted({S.CREDITS[v] for v in voix}))
    fiche = {"titre": ep["titre"], "description": (ep.get("description", "") + "\n\n" + credit).strip(), "hashtags": ep.get("hashtags", []),
             "duree": round(ep["duree"], 1), "zone_sous_titres": zone,
             "voix": {v: S.VOIX[v][2] for v in sorted(voix)}, "episode": str(x.episode)}
    sortie.with_suffix(".json").write_text(json.dumps(fiche, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"{sortie} ({sortie.stat().st_size / 1e6:.1f} Mo) et {sortie.with_suffix('.json')}")


if __name__ == "__main__":
    main()

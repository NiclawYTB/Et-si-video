"""Dessin vectoriel : personnages, décors, objets, textes. Repère : 1080 × 1920, sol à y = SOL."""
import math
from functools import lru_cache

import cairo

L, H, SOL = 1080, 1920, 1640
TRAIT = "#2b1e3f"
GRAND = 1.22          # taille des personnages à l'écran


def rvb(c):
    c = c.lstrip("#")
    return tuple(int(c[k:k + 2], 16) / 255 for k in (0, 2, 4))


def melange(c, d, t):
    return "#" + "".join(f"{round((a + (b - a) * t) * 255):02x}" for a, b in zip(rvb(c), rvb(d)))


def fonce(c, t=.2):
    return melange(c, "#2b1e3f", t)


def clair(c, t=.3):
    return melange(c, "#ffffff", t)


def remplir(g, couleur, trait=None, ep=9):
    g.set_source_rgb(*rvb(couleur))
    if trait:
        g.fill_preserve()
        g.set_source_rgb(*rvb(trait))
        g.set_line_width(ep)
        g.set_line_join(cairo.LINE_JOIN_ROUND)
        g.stroke()
    else:
        g.fill()


def rond(g, x, y, rx, ry=None):
    ry = rx if ry is None else ry
    g.save()
    g.translate(x, y)
    g.scale(max(rx, .01), max(ry, .01))
    g.new_sub_path()
    g.arc(0, 0, 1, 0, 2 * math.pi)
    g.restore()


def boite(g, x, y, l, h, r=0):
    r = min(r, l / 2, h / 2)
    if r <= 0:
        g.rectangle(x, y, l, h)
        return
    g.new_sub_path()
    for cx, cy, a in ((x + l - r, y + r, -90), (x + l - r, y + h - r, 0), (x + r, y + h - r, 90), (x + r, y + r, 180)):
        g.arc(cx, cy, r, math.radians(a), math.radians(a + 90))
    g.close_path()


def trait(g, pts, couleur, ep):
    g.set_line_cap(cairo.LINE_CAP_ROUND)
    g.set_line_join(cairo.LINE_JOIN_ROUND)
    g.move_to(*pts[0])
    if len(pts) == 3:
        (x0, y0), (x1, y1), (x2, y2) = pts
        g.curve_to(x0 + (x1 - x0) * .67, y0 + (y1 - y0) * .67, x2 + (x1 - x2) * .67, y2 + (y1 - y2) * .67, x2, y2)
    else:
        for p in pts[1:]:
            g.line_to(*p)
    g.set_source_rgb(*rvb(couleur))
    g.set_line_width(ep)
    g.stroke()


# ------------------------------------------------------------------ personnages

# expression : (sourcils hauteur, sourcils inclinaison, ouverture des yeux, pupille, bouche au repos)
EXPR = {
    "neutre": (0, 0, 1, 1, "plat"), "content": (6, 0, 1, 1.05, "sourire"), "fier": (4, -.12, .72, 1, "sourire"),
    "surpris": (24, .05, 1.28, .72, "o"), "panique": (22, .32, 1.32, .55, "grimace"), "gene": (10, .28, .95, .9, "vague"),
    "triste": (4, .38, .8, 1, "triste"), "colere": (-10, -.42, .85, .85, "triste"), "amoureux": (12, .1, 1.12, 1.3, "sourire"),
    "rire": (14, .05, .1, 1, "rire"), "blase": (-4, 0, .5, 1, "plat"),
}


def cheveux(g, p, arriere):
    style, c, t = p.get("cheveux", "court"), p.get("couleur_cheveux", "#4a2c2a"), TRAIT
    if arriere:
        if style == "long":
            boite(g, -178, -190, 356, 400, 150); remplir(g, fonce(c, .12), t)
        elif style == "carre":
            boite(g, -186, -180, 372, 300, 110); remplir(g, fonce(c, .12), t)
        elif style == "chignon":
            rond(g, 0, -212, 74); remplir(g, c, t)
        elif style == "queue":
            g.move_to(90, -120); g.curve_to(270, -170, 290, 40, 210, 130); g.curve_to(200, 40, 170, -10, 90, -30)
            g.close_path(); remplir(g, fonce(c, .12), t)
        return
    if style == "chauve":
        return
    if style == "boucle":
        for x, y, r in ((-128, -78, 56), (-92, -138, 62), (-22, -168, 68), (54, -158, 64), (118, -108, 58), (146, -52, 44)):
            rond(g, x, y, r + 5); remplir(g, t)
        for x, y, r in ((-128, -78, 56), (-92, -138, 62), (-22, -168, 68), (54, -158, 64), (118, -108, 58), (146, -52, 44)):
            rond(g, x, y, r - 4); remplir(g, c)
        return
    g.move_to(-166, -20)
    if style == "meche":
        g.curve_to(-190, -190, -40, -230, 60, -196); g.curve_to(170, -170, 186, -80, 166, -20)
        g.curve_to(150, -70, 120, -96, 84, -104); g.curve_to(30, -60, -60, -66, -108, -96)
        g.curve_to(-140, -76, -154, -50, -166, -20)
    elif style == "pics":
        for x, y in ((-176, -110), (-140, -120), (-130, -214), (-70, -168), (-30, -240), (30, -172), (86, -226), (112, -146),
                     (184, -150), (166, -20), (110, -92), (0, -104), (-110, -92)):
            g.line_to(x, y)
    else:   # court, long, carre, chignon, queue : frange simple
        g.curve_to(-186, -196, -60, -206, 0, -204); g.curve_to(70, -206, 186, -190, 166, -20)
        g.curve_to(140, -90, 70, -112, 20, -118); g.curve_to(-50, -112, -130, -96, -166, -20)
    g.close_path()
    remplir(g, c, t)


def visage(g, p, expr, regard, ouvre, cligne, t):
    sh, si, oy, pu, repos = EXPR[expr]
    peau = p.get("peau", "#f2c19b")
    for s in (-1, 1):
        rond(g, s * 164, 14, 30, 36); remplir(g, peau, TRAIT)
    # tête : un galet un peu plus large en bas
    g.move_to(0, -172)
    g.curve_to(120, -172, 166, -90, 166, 0); g.curve_to(166, 110, 100, 158, 0, 158)
    g.curve_to(-100, 158, -166, 110, -166, 0); g.curve_to(-166, -90, -120, -172, 0, -172)
    remplir(g, peau, TRAIT)
    for s in (-1, 1):
        rond(g, s * 104, 62, 30, 19)
        g.set_source_rgba(1, .35, .4, .55 if expr in ("gene", "amoureux") else .22); g.fill()
    dx = {"gauche": -15, "droite": 15}.get(regard, 0) * (-1 if p.get("_miroir") else 1)
    dy = {"haut": -13, "bas": 13}.get(regard, 0)
    for s in (-1, 1):
        x, h = s * 62, 50 * oy * (0.06 if cligne else 1)
        if expr == "rire" or cligne:
            trait(g, [(x - 34, 6), (x, -26 if expr == "rire" else 12), (x + 34, 6)], TRAIT, 10)
        else:
            rond(g, x, 0, 42, h); remplir(g, "#ffffff", TRAIT, 8)
            g.save(); rond(g, x, 0, 38, max(h - 4, 1)); g.clip()
            rond(g, x + dx, dy, 23 * pu, 27 * pu); remplir(g, "#22163a")
            rond(g, x + dx + 8, dy - 10, 8 * pu); remplir(g, "#ffffff")
            g.restore()
            if expr == "amoureux":
                rond(g, x + dx - 7, dy + 9, 5); remplir(g, "#ff8fb0")
        y = -72 - sh
        trait(g, [(x - 36, y - s * si * 34), (x, y - 10), (x + 36, y + s * si * 34)],
              fonce(p.get("couleur_cheveux", "#4a2c2a"), .25), 13)
    trait(g, [(-5, 40), (8, 48), (-4, 54)], fonce(peau, .35), 7)
    y = 98
    if ouvre > .1:
        l, h = 34 + 14 * ouvre, 9 + 34 * ouvre
        rond(g, 0, y, l, h); remplir(g, "#6b1f35", TRAIT, 8)
        g.save(); rond(g, 0, y, l - 4, h - 4); g.clip()
        rond(g, 0, y + h * .75, l * .7, h * .55); remplir(g, "#ff7a8a")
        if ouvre > .35:
            boite(g, -l, y - h - 4, 2 * l, 12, 0); remplir(g, "#ffffff")
        g.restore()
    elif repos == "sourire":
        trait(g, [(-42, y - 10), (0, y + 34), (42, y - 10)], TRAIT, 10)
    elif repos == "rire":
        g.move_to(-52, y - 14); g.curve_to(-44, y + 60, 44, y + 60, 52, y - 14); g.close_path(); remplir(g, "#6b1f35", TRAIT, 8)
    elif repos == "triste":
        trait(g, [(-34, y + 14), (0, y - 22), (34, y + 14)], TRAIT, 10)
    elif repos == "o":
        rond(g, 0, y + 4, 19, 25); remplir(g, "#6b1f35", TRAIT, 8)
    elif repos == "grimace":
        boite(g, -46, y - 16, 92, 34, 14); remplir(g, "#ffffff", TRAIT, 8)
        for x in (-22, 0, 22):
            trait(g, [(x, y - 14), (x, y + 16)], TRAIT, 4)
    elif repos == "vague":
        trait(g, [(-34, y + 6), (-12, y - 5), (12, y + 8), (34, y - 3)], TRAIT, 9)
    else:
        trait(g, [(-28, y), (28, y)], TRAIT, 10)
    if p.get("lunettes"):
        for s in (-1, 1):
            rond(g, s * 62, 2, 56, 54); g.set_source_rgb(*rvb(p["lunettes"])); g.set_line_width(11); g.stroke()
        trait(g, [(-8, -4), (8, -4)], p["lunettes"], 11)
    if p.get("barbe"):
        g.move_to(-150, 40); g.curve_to(-120, 200, 120, 200, 150, 40); g.curve_to(100, 62, 60, 52, 50, 70)
        g.curve_to(70, 130, -70, 130, -50, 70); g.curve_to(-60, 52, -100, 62, -150, 40)
        remplir(g, p.get("couleur_cheveux", "#4a2c2a"), TRAIT, 7)
    if expr in ("panique", "gene"):
        c = (t * .8) % 1
        g.move_to(138, -128 + 60 * c); g.curve_to(166, -90 + 60 * c, 158, -66 + 60 * c, 138, -66 + 60 * c)
        g.curve_to(118, -66 + 60 * c, 112, -90 + 60 * c, 138, -128 + 60 * c); remplir(g, "#7fd3ff", TRAIT, 5)


# geste : coude et main de chaque bras (gauche puis droite), par rapport à l'épaule
GESTES = {
    "repos": ((-34, 95), (-20, 185), (34, 95), (20, 185)),
    "montre": ((-34, 95), (-20, 185), (110, 30), (215, -30)),
    "leve": ((-95, -10), (-120, -130), (95, -10), (120, -130)),
    "hanches": ((-105, 70), (-22, 130), (105, 70), (22, 130)),
    "tient": ((-34, 110), (42, 176), (34, 110), (-42, 176)),
    "tete": ((-120, -20), (-62, -160), (120, -20), (62, -160)),
    "salut": ((-34, 95), (-20, 185), (92, 10), (112, -110)),
    "reflechit": ((-34, 100), (40, 120), (62, 90), (-62, -40)),
}


def personnage(g, p, a, t, ouvre):
    """Dessine un personnage. a = état : x, y, taille, expression, regard, geste, tourne, tremble."""
    pas = a.get("marche", 0)
    sautille = abs(math.sin(pas * math.pi)) * 16
    resp = math.sin(t * 2.4 + a.get("phase", 0)) * 4
    parle = -9 * ouvre
    trem = math.sin(t * 55) * a.get("tremble", 0)
    g.save()
    g.translate(a["x"] + trem, a.get("y", SOL) - sautille)
    s = a.get("taille", 1) * p.get("taille", 1) * GRAND
    g.scale(-s if a.get("tourne") else s, s)
    haut, bas, peau = p.get("haut", "#3c8dff"), p.get("bas", "#38406b"), p.get("peau", "#f2c19b")
    rond(g, 0, 8, 170, 24); g.set_source_rgba(.15, .08, .3, .22); g.fill()
    for c in (-1, 1):       # jambes
        d = math.sin(pas * math.pi) * 34 * c
        trait(g, [(c * 48, -170), (c * 50 + d, -24)], TRAIT, 76)
        trait(g, [(c * 48, -170), (c * 50 + d, -30)], bas, 58)
        boite(g, c * 50 + d - 46 + c * 8, -42, 92, 46, 22); remplir(g, p.get("chaussures", "#ffffff"), TRAIT, 8)
    ep_y = -400 + resp
    ges = GESTES[a.get("geste", "repos")]

    def bras(cote):
        (cx, cy), (mx, my) = ges[0:2] if cote < 0 else ges[2:4]
        x, y = cote * 100, ep_y + 34
        bal = math.sin(t * 2.4 + cote) * 5
        m = (x + mx, y + my + bal)
        trait(g, [(x, y), (x + cx, y + cy), m], TRAIT, 70)
        trait(g, [(x, y), (x + cx, y + cy), m], fonce(haut, .1), 53)
        rond(g, m[0], m[1], 31); remplir(g, peau, TRAIT, 8)
        return m

    devant = a.get("geste", "repos") in ("tient", "tete", "reflechit", "leve", "salut", "montre")
    mains = {} if devant else {c: bras(c) for c in (-1, 1)}
    boite(g, -118, ep_y, 236, 300 - resp, 74); remplir(g, haut, TRAIT)
    motif = p.get("motif")
    if motif == "bande":
        g.save(); boite(g, -113, ep_y + 5, 226, 290, 70); g.clip()
        boite(g, -130, ep_y + 118, 260, 52); remplir(g, p.get("couleur_motif", "#ffffff")); g.restore()
    elif motif == "capuche":
        trait(g, [(-34, ep_y + 34), (-36, ep_y + 110)], "#ffffff", 9)
        trait(g, [(34, ep_y + 34), (36, ep_y + 96)], "#ffffff", 9)
        boite(g, -66, ep_y + 188, 132, 74, 26); remplir(g, fonce(haut, .12), TRAIT, 7)
    elif motif == "tablier":
        boite(g, -78, ep_y + 70, 156, 232, 26); remplir(g, p.get("couleur_motif", "#ffffff"), TRAIT, 7)
    boite(g, -36, ep_y - 34, 72, 66, 24); remplir(g, fonce(peau, .12), TRAIT, 8)
    g.save()
    g.translate(0, ep_y - 160 + resp * .6 + parle)
    g.rotate(a.get("penche", 0) + math.sin(t * 1.7 + a.get("phase", 0)) * .018 + ouvre * .02)
    cheveux(g, p, True)
    visage(g, p, a.get("expression", "neutre"), a.get("regard"), ouvre, a.get("cligne", False), t)
    cheveux(g, p, False)
    g.restore()
    if devant:
        mains = {c: bras(c) for c in (-1, 1)}
    g.restore()
    m = mains[1] if a.get("geste") != "tient" else ((mains[1][0] + mains[-1][0]) / 2, mains[1][1])
    return a["x"] + m[0] * (-s if a.get("tourne") else s), a.get("y", SOL) - sautille + m[1] * s


def telephone(g, x, y, ech, t, parle):
    g.save(); g.translate(x, y); g.scale(ech, ech); g.rotate(math.sin(t * 50) * .05 * parle)
    boite(g, -52, -96, 104, 192, 22); remplir(g, "#2b2f4a", TRAIT, 8)
    boite(g, -41, -80, 82, 154, 10); remplir(g, "#7df0ff" if parle > .05 else "#bfe9ff")
    for s in (-1, 1):
        rond(g, s * 18, -24, 9, 12); remplir(g, TRAIT)
    if parle > .05:
        rond(g, 0, 22, 17, 5 + 18 * parle); remplir(g, TRAIT)
    else:
        trait(g, [(-14, 18), (0, 30), (14, 18)], TRAIT, 6)
    for k in range(3 if parle > .05 else 0):
        r = 100 + 34 * k + (t * 90) % 34
        g.set_source_rgba(1, 1, 1, .75 - .22 * k); g.set_line_width(9)
        for a in (0, math.pi):
            g.new_sub_path(); g.arc(0, -10, r, a - .5, a + .5); g.stroke()
    g.restore()


# ------------------------------------------------------------------ décors (clairs, dessinés une fois par scène)

def sol(g, mur, sol_c, y=1330):
    d = cairo.LinearGradient(0, 0, 0, y)
    d.add_color_stop_rgb(0, *rvb(clair(mur, .35))); d.add_color_stop_rgb(1, *rvb(mur))
    g.rectangle(-300, -300, L + 600, y + 300); g.set_source(d); g.fill()
    g.rectangle(-300, y, L + 600, H - y + 300); remplir(g, sol_c)
    g.rectangle(-300, y - 26, L + 600, 26); remplir(g, clair(mur, .6))


def fenetre(g, x, y, l, h, ciel="#8fdcff"):
    boite(g, x - 16, y - 16, l + 32, h + 32, 18); remplir(g, "#ffffff", TRAIT, 8)
    boite(g, x, y, l, h, 8); remplir(g, ciel)
    g.save(); boite(g, x, y, l, h, 8); g.clip()
    for cx, cy, r in ((x + l * .3, y + h * .35, 34), (x + l * .42, y + h * .3, 44), (x + l * .56, y + h * .36, 32)):
        rond(g, cx, cy, r); remplir(g, "#ffffff")
    rond(g, x + l * .8, y + h + 30, l * .5, h * .4); remplir(g, "#7ccf6b"); g.restore()
    trait(g, [(x + l / 2, y), (x + l / 2, y + h)], "#ffffff", 14)


def decor(g, nom):
    if nom == "classe":
        sol(g, "#ffd98a", "#d9945a")
        boite(g, 130, 330, 640, 350, 14); remplir(g, "#b9753f", TRAIT, 8)
        boite(g, 152, 352, 596, 306, 6); remplir(g, "#2f7d62")
        for k, (a, b) in enumerate(((200, 520), (200, 420), (200, 600))):
            trait(g, [(a, 430 + k * 74), (b, 430 + k * 74)], "#d8f0e4", 9)
        fenetre(g, 850, 330, 260, 380)
        for x in (-40, 420, 880):
            boite(g, x, 1130, 300, 34, 12); remplir(g, "#f0a860", TRAIT, 8)
            for d in (30, 256):
                trait(g, [(x + d, 1168), (x + d, 1330)], "#8a93b8", 16)
    elif nom == "couloir":
        sol(g, "#a8d8f0", "#e9e2d0")
        for k in range(-1, 6):
            x = k * 214 - 20
            boite(g, x, 420, 200, 880, 12); remplir(g, ("#ff8a5c", "#ffb84d")[k % 2], TRAIT, 8)
            for j in range(3):
                trait(g, [(x + 50, 500 + j * 30), (x + 150, 500 + j * 30)], TRAIT, 7)
            rond(g, x + 162, 860, 13); remplir(g, "#ffffff", TRAIT, 6)
    elif nom == "cuisine":
        sol(g, "#bfead2", "#f1ede4")
        for x in (40, 330, 760):
            boite(g, x, 330, 270, 260, 16); remplir(g, "#ffffff", TRAIT, 8)
            rond(g, x + 235, 545, 11); remplir(g, "#ff9a4d")
        boite(g, -40, 1010, 1180, 320, 0); remplir(g, "#ff9f6b", TRAIT, 8)
        boite(g, -60, 975, 1220, 50, 10); remplir(g, "#fff4e4", TRAIT, 8)
        for k in range(4):
            boite(g, 20 + k * 270, 1060, 230, 230, 14); remplir(g, "#ffb58a", TRAIT, 7)
        boite(g, 90, 850, 190, 124, 20); remplir(g, "#e8504f", TRAIT, 8)
        trait(g, [(60, 890), (310, 890)], TRAIT, 14)
    elif nom == "chambre":
        sol(g, "#c9b8ff", "#f0c79c")
        fenetre(g, 660, 320, 300, 400)
        boite(g, 110, 380, 210, 280, 8); remplir(g, "#ff7d9c", TRAIT, 8)
        rond(g, 215, 510, 62); remplir(g, "#ffe066", TRAIT, 7)
        boite(g, -60, 1070, 660, 270, 40); remplir(g, "#5b8dff", TRAIT, 9)
        boite(g, -60, 1020, 230, 130, 44); remplir(g, "#ffffff", TRAIT, 8)
        boite(g, 800, 960, 220, 370, 14); remplir(g, "#d98a4f", TRAIT, 8)
    elif nom == "salon":
        sol(g, "#ffc9b0", "#c98d62")
        fenetre(g, 90, 330, 300, 380)
        boite(g, 610, 420, 340, 230, 14); remplir(g, "#ffffff", TRAIT, 8)
        boite(g, 634, 444, 292, 182, 6); remplir(g, "#8fd3c8")
        boite(g, 120, 960, 840, 300, 70); remplir(g, "#3fb7a5", TRAIT, 9)
        boite(g, 90, 1090, 900, 220, 56); remplir(g, "#4fcab7", TRAIT, 9)
    elif nom == "rue":
        d = cairo.LinearGradient(0, 0, 0, 1200)
        d.add_color_stop_rgb(0, *rvb("#7fd4ff")); d.add_color_stop_rgb(1, *rvb("#e3f8ff"))
        g.rectangle(-300, -300, L + 600, 1700); g.set_source(d); g.fill()
        rond(g, 880, 330, 90); remplir(g, "#ffe066")
        for x, y, l, c in ((-80, 560, 330, "#ff9f7a"), (260, 430, 300, "#ffd36b"), (570, 610, 280, "#9ad0ff"), (860, 500, 330, "#ffa9c6")):
            boite(g, x, y, l, 900, 10); remplir(g, c, TRAIT, 8)
            for i in range(2):
                for j in range(4):
                    boite(g, x + 44 + i * (l / 2 - 10), y + 60 + j * 150, 80, 96, 10); remplir(g, "#e8fbff", TRAIT, 6)
        g.rectangle(-300, 1290, L + 600, 1000); remplir(g, "#d9d4e6")
        g.rectangle(-300, 1640, L + 600, 700); remplir(g, "#8b88a6")
        trait(g, [(-300, 1290), (L + 300, 1290)], TRAIT, 8)
    else:
        raise SystemExit(f"Décor inconnu : {nom}")


# ------------------------------------------------------------------ textes et objets

@lru_cache(None)
def emoji(car):
    """Objet dessiné depuis la police Noto Color Emoji (licence OFL), en surface cairo."""
    import subprocess
    from PIL import Image, ImageDraw, ImageFont
    f = subprocess.run(["fc-match", "-f", "%{file}", "Noto Color Emoji"], capture_output=True, text=True).stdout
    img = Image.new("RGBA", (160, 160))
    ImageDraw.Draw(img).text((12, 12), car, font=ImageFont.truetype(f, 109), embedded_color=True)
    if not img.getbbox():
        raise SystemExit(f"Emoji absent de la police : {car}")
    img = img.crop(img.getbbox())
    # agrandir couleurs et transparence déjà multipliées, sinon le contour se remplit de points clairs
    r, v, b, a = img.split()
    from PIL import ImageChops
    pre = Image.merge("RGBA", [ImageChops.multiply(c, a) for c in (b, v, r)] + [a])
    pre = Image.merge("RGBA", [c.resize([4 * v for v in img.size], Image.BILINEAR) for c in pre.split()])
    donnees = bytearray(pre.tobytes())
    return cairo.ImageSurface.create_for_data(donnees, cairo.FORMAT_ARGB32, *pre.size, pre.width * 4)


def objet(g, car, x, y, taille, angle=0):
    if y + taille / 2 > SOL - 110:         # posé par terre : une ombre
        rond(g, x, y + taille * .46, taille * .5, taille * .08); g.set_source_rgba(.15, .08, .3, .22); g.fill()
    s = emoji(car)
    k = taille / s.get_height()
    g.save(); g.translate(x, y); g.rotate(angle); g.scale(k, k)
    g.set_source_surface(s, -s.get_width() / 2, -s.get_height() / 2); g.paint(); g.restore()


def police(g, taille):
    g.select_font_face("Poppins", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
    g.set_font_size(taille)


def lignes(g, texte, largeur):
    res, cour = [], ""
    for m in texte.split(" "):
        if cour and g.text_extents(cour + " " + m).x_advance > largeur:
            res.append(cour); cour = m
        else:
            cour = (cour + " " + m).strip()
    return res + [cour]


def bandeau(g, texte, y, force=1, couleur="#ffe14d"):
    """Texte de la règle, en haut de l'image."""
    police(g, 74)
    ls = lignes(g, texte, 860)
    h = 92 * len(ls) + 44
    l = max(g.text_extents(x).x_advance for x in ls) + 80
    g.save(); g.translate(L / 2, y + h / 2); g.scale(force, force); g.rotate(-.018)
    boite(g, -l / 2 + 9, -h / 2 + 12, l, h, 30); g.set_source_rgba(.17, .12, .25, .9); g.fill()
    boite(g, -l / 2, -h / 2, l, h, 30); remplir(g, couleur, TRAIT, 9)
    g.set_source_rgb(*rvb(TRAIT))
    for k, x in enumerate(ls):
        e = g.text_extents(x)
        g.move_to(-e.x_advance / 2, -h / 2 + 90 + k * 92); g.show_text(x)
    g.restore()


def sous_titre(g, mots, actif, y):
    """Quelques mots, celui qui est dit en jaune. Renvoie (haut, bas, gauche, droite)."""
    taille = 84
    police(g, taille)
    espace = g.text_extents("n n").x_advance - 2 * g.text_extents("n").x_advance
    larg = [g.text_extents(m).x_advance for m in mots]
    tot = sum(larg) + espace * (len(mots) - 1)
    k = min(1, 900 / tot)
    x = (L - tot * k) / 2
    g.save(); g.translate(x, y); g.scale(k, k); g.set_line_join(cairo.LINE_JOIN_ROUND)
    cx = 0
    for n, (m, l) in enumerate(zip(mots, larg)):
        g.move_to(cx, 0); g.text_path(m)
        g.set_source_rgb(*rvb(TRAIT)); g.set_line_width(24); g.stroke_preserve()
        g.set_source_rgb(*rvb("#ffe14d" if n == actif else "#ffffff")); g.fill()
        cx += l + espace
    g.restore()
    return y - taille * k, y + 26 * k, x - 12, x + tot * k + 12

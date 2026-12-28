"""Voix, minutage des mots, bruitages et mixage. Tout est en mono 44,1 kHz, en flottants."""
import hashlib
import os
import shutil
import subprocess
import tarfile
import urllib.request
import wave
from pathlib import Path

import numpy as np

SR = 44100
CACHE = Path.home() / ".cache" / "et-si"
# nom : (fichier, locuteur, licence des enregistrements d'origine) ; siwis est la plus nette
# « gilles » (CC0) est écartée : son modèle ne connaît pas les sons an, on, in.
VOIX = {
    "siwis": ("fr_FR-siwis-medium", None, "CC-BY 4.0, à créditer : SIWIS French Speech Synthesis Database"),
    "jessica": ("fr_FR-upmc-medium", 0, "CC-BY-SA 4.0"),
    "pierre": ("fr_FR-upmc-medium", 1, "CC-BY-SA 4.0"),
}
_modeles = {}


def ffmpeg_son(entree, filtres):
    """Fait passer un son (tableau) dans des filtres ffmpeg."""
    p = subprocess.run(["ffmpeg", "-v", "error", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", "-af", filtres,
                        "-f", "f32le", "-ar", str(SR), "-ac", "1", "-"],
                       input=entree.astype(np.float32).tobytes(), capture_output=True, check=True)
    return np.frombuffer(p.stdout, np.float32).copy()


def lire(fichier):
    p = subprocess.run(["ffmpeg", "-v", "error", "-i", str(fichier), "-f", "f32le", "-ar", str(SR), "-ac", "1", "-"],
                       capture_output=True, check=True)
    return np.frombuffer(p.stdout, np.float32).copy()


def ecrire(fichier, son):
    with wave.open(str(fichier), "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes((np.clip(son, -1, 1) * 32767).astype(np.int16).tobytes())


def modele(nom):
    fichier = VOIX[nom][0]
    if fichier not in _modeles:
        from piper import PiperVoice
        dossier = CACHE / "voix" / f"vits-piper-{fichier}"
        if not (dossier / f"{fichier}.onnx").exists():
            dossier.parent.mkdir(parents=True, exist_ok=True)
            arch = dossier.parent / f"{fichier}-{os.getpid()}.tar.bz2"
            urllib.request.urlretrieve("https://github.com/k2-fsa/sherpa-onnx/releases/download/tts-models/"
                                       f"vits-piper-{fichier}.tar.bz2", arch)
            # extraire à côté puis renommer : un arrêt en plein milieu ne laisse pas un modèle abîmé
            prov = dossier.parent / f"prov-{os.getpid()}"
            with tarfile.open(arch) as t:
                t.extractall(prov, filter="data")
            shutil.rmtree(dossier, ignore_errors=True)
            (prov / dossier.name).rename(dossier)
            shutil.rmtree(prov, ignore_errors=True)
            arch.unlink()
        _modeles[fichier] = PiperVoice.load(dossier / f"{fichier}.onnx")
    return _modeles[fichier]


def dire(texte, voix):
    """Voix d'une réplique. voix = {"nom", "hauteur" en demi-tons, "vitesse", "effet": "telephone"}."""
    cle = hashlib.sha1(repr((texte, sorted(voix.items()), 3)).encode()).hexdigest()[:16]
    fichier = CACHE / "repliques" / f"{cle}.wav"
    if not fichier.exists():
        from piper import SynthesisConfig
        m = modele(voix["nom"])
        reglage = SynthesisConfig(speaker_id=VOIX[voix["nom"]][1], length_scale=1 / voix.get("vitesse", 1.1))
        blocs = list(m.synthesize(texte, syn_config=reglage))
        x = np.concatenate([b.audio_float_array for b in blocs])
        p = subprocess.run(["ffmpeg", "-v", "error", "-f", "f32le", "-ar", str(blocs[0].sample_rate), "-ac", "1",
                            "-i", "-", "-f", "f32le", "-ar", str(SR), "-"],
                           input=x.astype(np.float32).tobytes(), capture_output=True, check=True)
        x = np.frombuffer(p.stdout, np.float32).copy()
        h = voix.get("hauteur", 0)
        if h:
            r = 2 ** (h / 12)
            x = ffmpeg_son(x, f"asetrate={int(SR * r)},aresample={SR},atempo={1 / r:.5f}")
        if voix.get("effet") == "telephone":
            t = np.arange(len(x)) / SR
            x = ffmpeg_son(x * (0.72 + 0.28 * np.sign(np.sin(2 * np.pi * 62 * t))), "highpass=f=450,lowpass=f=3400")
        # enlever les blancs du début et de la fin
        fort = np.flatnonzero(np.abs(x) > 0.02 * np.abs(x).max())
        x = x[max(fort[0] - 400, 0):fort[-1] + 1500]
        x = x / (np.sqrt(np.mean(x ** 2)) + 1e-9) * 0.13
        fichier.parent.mkdir(parents=True, exist_ok=True)
        ecrire(fichier, np.tanh(x * 1.1) / 1.1)
    return lire(fichier)


def bouche(son, ips=30):
    """Ouverture de la bouche (0 à 1) pour chaque image."""
    pas = SR // ips
    n = -(-len(son) // pas)
    e = np.array([np.sqrt(np.mean(son[k * pas:(k + 1) * pas] ** 2)) for k in range(n)])
    e = np.clip((e - 0.02) / 0.17, 0, 1) ** 0.7
    return np.convolve(np.pad(e, 1), [0.2, 0.6, 0.2], "valid")


def mots(texte, duree):
    """[(mot, début, fin)] : durée répartie selon la longueur des mots, avec une pause après la ponctuation."""
    liste = []
    # la police des sous-titres n'a pas les emojis
    texte = "".join(c for c in texte if ord(c) < 0x2190 or c in "€…")
    for m in texte.replace("\u00a0", " ").split():
        if liste and not any(c.isalnum() for c in m):
            liste[-1] += "\u00a0" + m          # « ? » et « ! » restent collés au mot
        else:
            liste.append(m)
    poids = [sum(c.isalnum() for c in m) + 1.6 for m in liste]
    pause = [3.5 if m[-1] in ".?!…:" else 2 if m[-1] in ",;" else 0 for m in liste]
    if pause:
        pause[-1] = 0
    unite, t, res = duree / (sum(poids) + sum(pause)), 0, []
    for m, p, q in zip(liste, poids, pause):
        res.append((m, t, t + p * unite))
        t += (p + q) * unite
    return res


# ------------------------------------------------------------------ bruitages, fabriqués ici donc libres de droits

def _env(n, attaque, chute):
    t = np.arange(n) / SR
    return np.minimum(t / attaque, 1) * np.exp(-t / chute)


BRUITS = ("pop", "whoosh", "ding", "boum", "bip", "gling", "aie")
CREDITS = {"siwis": "SIWIS (CC BY 4.0)", "jessica": "UPMC (CC BY-SA 4.0)", "pierre": "UPMC (CC BY-SA 4.0)"}


def bruit(nom):
    al = np.random.default_rng(7)
    if nom == "pop":
        n = int(.14 * SR); f = np.linspace(320, 900, n)
        return np.sin(2 * np.pi * np.cumsum(f) / SR) * _env(n, .003, .04) * .5
    if nom == "whoosh":
        n = int(.38 * SR); x = np.convolve(al.normal(0, 1, n), np.ones(24) / 24, "same")
        return x * np.sin(np.linspace(0, np.pi, n)) ** 2 * .9
    if nom == "ding":
        n = int(.7 * SR); t = np.arange(n) / SR
        return (np.sin(2 * np.pi * 784 * t) + .5 * np.sin(2 * np.pi * 1175 * t)) * _env(n, .002, .18) * .28
    if nom == "boum":
        n = int(.7 * SR); f = 38 + 90 * np.exp(-np.arange(n) / SR * 14)
        return np.sin(2 * np.pi * np.cumsum(f) / SR) * _env(n, .002, .22) * .95
    if nom == "bip":
        n = int(.22 * SR); t = np.arange(n) / SR
        return np.sin(2 * np.pi * np.where(t < .09, 660, 880) * t) * np.minimum(1, (n - np.arange(n)) / 1500) * .22
    if nom == "gling":
        s = np.zeros(int(1.1 * SR))
        for k, f in enumerate((523, 659, 784, 1047)):
            n = int(.6 * SR); d = int(k * .075 * SR)
            s[d:d + n] += np.sin(2 * np.pi * f * np.arange(n) / SR) * _env(n, .003, .2) * .2
        return s
    if nom == "aie":        # descente comique
        n = int(.6 * SR); f = np.linspace(520, 170, n) + 18 * np.sin(np.arange(n) / SR * 2 * np.pi * 9)
        return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.sin(np.linspace(0, np.pi, n)) ** .5 * .28
    raise SystemExit(f"Bruitage inconnu : {nom}")


def fond(duree, graine=0):
    """Petit fond de cordes pincées, très bas : évite les blancs sans reprendre aucune musique."""
    al = np.random.default_rng(graine)
    s = np.zeros(int((duree + 2) * SR))
    accords = [(262, 330, 392), (220, 262, 330), (175, 220, 262), (196, 247, 294)]
    pas, k = .27, 0
    while k * pas < duree:
        acc = accords[(k // 8) % 4]
        f = acc[[0, 1, 2, 1][k % 4]] * (1 if al.random() < .75 else 2)
        n = int(.9 * SR); t = np.arange(n) / SR
        d = int(k * pas * SR)
        s[d:d + n] += (np.sin(2 * np.pi * f * t) + .35 * np.sin(4 * np.pi * f * t)) * _env(n, .004, .17) * .1
        if k % 8 == 0:
            s[d:d + n] += np.sin(np.pi * acc[0] * t) * _env(n, .01, .4) * .16
        k += 1
    return s[:int(duree * SR)]


def finaliser(son, sortie):
    """Volume final à -14 LUFS, sans saturation (deux passes)."""
    import json
    import re
    brut = Path(sortie).with_suffix(".brut.wav")
    ecrire(brut, son / max(1, np.abs(son).max() * 1.02))
    regle = "loudnorm=I=-14:TP=-1.5:LRA=11"
    t = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(brut), "-af", "acompressor=threshold=-20dB:ratio=3:attack=5:"
                        f"release=80:makeup=4dB,{regle}:print_format=json", "-f", "null", "-"],
                       capture_output=True, text=True).stderr
    m = json.loads(re.search(r"\{[^{}]*\}\s*$", t).group())
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(brut), "-af",
                    "acompressor=threshold=-20dB:ratio=3:attack=5:release=80:makeup=4dB,"
                    f"{regle}:measured_I={m['input_i']}:measured_TP={m['input_tp']}:measured_LRA={m['input_lra']}:"
                    f"measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true,"
                    "alimiter=limit=0.84:level=false", "-ar", str(SR), str(sortie)], check=True)
    brut.unlink()

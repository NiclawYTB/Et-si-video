# Le Canapé (3D)

Sofiane, Enzo et le poisson. Un épisode = un fichier JSON, la vidéo sort en 1080×1920 avec voix, bouches, sous-titres et bruitages.

## Préparer (nouvelle session)
1. Les personnages 3D sont privés, ce dépôt est public : **ne jamais les pousser ici**. Les prendre dans l'artifact privé
   « Le Canapé » (slug `0eb24602-5177-4ddb-905a-e27f560bd6b7`) avec `read_file` et `paths`, un appel par fichier
   (`sofiane.glb`, `enzo.glb`), puis les copier dans `canape/`.
2. `cd canape && mkdir -p nm && cd nm && npm init -y && npm i three@0.180.0`
3. `pip install -r ../requirements.txt sherpa-onnx playwright opencv-python-headless --break-system-packages`
4. Voix Supertonic 3, dans `~/.cache/et-si/voix/` :
   `https://github.com/k2-fsa/sherpa-onnx/releases/download/tts-models/sherpa-onnx-supertonic-3-tts-int8-2026-05-11.tar.bz2`
5. La relecture utilise le modèle de transcription du skill : lancer une fois `radar.py voir` sur une vidéo le télécharge.

## Fabriquer
```
python3 ecrire.py                                              # écrit episodes/*.json depuis les scripts
python3 faire.py episodes/03-vingt-balles.json --son           # voix + relecture, signale les répliques mal comprises
python3 faire.py episodes/03-vingt-balles.json --images        # planche /tmp/planche-….jpg, à regarder
python3 faire.py episodes/03-vingt-balles.json -o ../videos/03-vingt-balles.mp4   # 2 à 3 min
```
`--bande -o ../videos/X.mp4` remplace seulement le son d'une vidéo déjà faite, en 15 s environ : image copiée telle quelle (empreinte vérifiée),
refus si la durée ou les voix ne correspondent pas à l'épisode. `--musique` / `--sans-musique` : pour une fois ; `"musique": false` dans le JSON : pour l’épisode.
`--debut -o ../videos/X.mp4` refait seulement la première phrase (30 s) et recolle le reste, son compris. La durée de la phrase ne doit pas changer.
Une vidéo occupe les 2 processeurs (deux Chrome se partagent les images, `CHROMES` dans `faire.py`) : une seule à la fois, en lancer deux ensemble ne va pas plus vite.

## Écrire un épisode (`ecrire.py`)
- `D(qui, texte, plans, [geste, regard] de celui qui parle, [geste, regard] de l'autre)` ; `P(durée, …)` = silence.
- Texte : `|` coupe le sous-titre, `*mot` = mot fort. `dit=` si le texte lu est différent de l'écrit (chiffres).
- Plans : large, deux, S, E, Sg, Eg (gros plans), Eb, profil, mid, pizza, pov (vue du poisson), poisson.
- Gestes : Repos, Parle, Explique, Reflechit, Hausse, Pointe, Penche, Un, Compte, Soupir, Facepalm.
- Regards : S, E, T (télé), F (poisson), H (haut), B (bas).
- Instants : secondes, `w3` (4e mot), `50%`.
- Cartes : titre, compteur, duo, gros, pense, tele, perdu. Bruitages : pop, whoosh, ding, boum, bip, gling, aie, tic, tampon, gong, faux.

## L'image (`page.html`, automatique)
- Objets de la blague : `objets=['telephone']` ou `['chargeur']` sur la première réplique. Le téléphone est dans le bocal et sonne quand le poisson parle ; le chargeur est sur la table. En ajouter un = un groupe de plus dans `OBJ`.
- La caméra descend seule pour garder les têtes sous les cartes (`BAS` = bas de chaque carte). Nouvelle carte : ajouter sa ligne dans `BAS`.
- Sous-titres : 760 de large et 2 lignes au plus, la police rétrécit si besoin. Un `*mot` fort fait bouger sourcils et buste, et réagir l'autre.
- Le poisson n'a pas de paupières, c'est sa chute dans le 04.
- `--debut` recolle l'ancienne image : après un changement de `page.html`, refaire la vidéo entière.

## L'ouverture (table `OUV` de `ecrire.py`)
Recette du #2, appliquée d'office : gros plan, titre en deux temps (0 et 0,36 s), coupe vers 1 s, « boum » sur le mot fort.
`OUV[n]=(P ou F, instant de la coupe, plan suivant, instant du mot fort)`. P = le poisson bondit devant la caméra, F = très gros plan qui recule d'un coup.
Les cartes `ACC[n]` (« 2 colocs. 0 ticket. 3 000 € gagnés. ») ajoutent une blague : ne jamais y répéter la question, elle est déjà dite et sous-titrée.
Test en cours, voir `data/strategy.md`. Tout nouvel épisode doit avoir sa ligne dans `OUV`.

## Ce qui marche
- La question est écrite dès la première image et dite par Enzo tout de suite. 20 à 26 s, un plan toutes les 1 à 1,5 s.
- Sofiane a toujours tort avec assurance, Enzo prend tout au pied de la lettre, **le poisson a le dernier mot**.
- Repère du 28/12/2026 : Le Canapé #2 = 3 900 vues, médiane de la chaîne = 1 300.

- Une nouveauté visible entre 4,5 et 7 s (carte, compteur, objet, pause drôle) : le #4 n'en avait pas et a perdu 30 points entre 5 et 8 s.
- La carte de fin pose un choix en deux boutons (`VOTE[n]` dans `dsl.py`, ou `vote=[question, a, b]`), repris dans le premier commentaire. Il doit parler de la blague.

## Voix
Supertonic 3 : Enzo 5, Sofiane 9, poisson 8 (plus aigu, effet « sous l'eau »). Licence OpenRAIL-M : usage commercial possible,
à condition de dire que la voix est synthétique. Le crédit « Voix : » est mis dans la description, le garder.
Les épisodes 1 et 2 utilisaient ElevenLabs gratuit, qui exclut l'usage commercial.

## Son (`mixage.py`)
Tout est calculé en numpy, rien n'est échantillonné ailleurs. Le cache des voix reste brut : le traitement se fait après, sans changer la longueur
d'une réplique ni l'instant d'un mot (filtres à phase nulle). Régler pour le téléphone d'abord : sous 300 Hz, un haut-parleur de téléphone ne rend presque rien.
- `EGAL` : égalisation par personnage. `VOIX` : volume commun des répliques, mesuré pour deux tiers à travers un téléphone simulé.
- `NIV` : volume de chaque bruitage par rapport à la voix. « boum » ne doit pas dépasser +3 dB.
- `SOUS`, `SEUL` : volume de la musique pendant une réplique, puis dans les trous. Éteinte par défaut tant que Nicolas ne l’a pas écoutée (`MUSIQUE` dans `faire.py`).
- Une étape sans texte coupe la musique net. Elle ne revient qu'après la phrase du poisson, pour deux notes sur la carte de fin.

# Écrire un épisode

Copier `001-telephone.json` et changer l'histoire. Le moteur ne change pas d'une vidéo à l'autre.

## En-tête
- `titre` (100 caractères max), `description`, `hashtags` (3 à 5), `voix_narrateur`.
- `personnages` : pour chacun
  - `peau`, `couleur_cheveux`, `haut`, `bas`, `chaussures` : couleurs `#rrggbb`
  - `cheveux` : court, long, carre, chignon, queue, meche, pics, boucle, chauve
  - facultatif : `motif` (bande, capuche, tablier) et `couleur_motif`, `lunettes` (couleur), `barbe` (true), `taille` (1 = normal)
  - `voix` : `nom` (siwis, la plus nette ; jessica ; pierre), `hauteur` en demi-tons (-3 à +5), `vitesse` (0,95 à 1,1), `effet` : telephone
  - `"type": "telephone"` : un téléphone qui parle ; il apparaît quand un acteur a `"tient": "<son nom>"`

## Scènes
- `decor` : classe, couloir, cuisine, chambre, salon, rue.
- `acteurs` : position `x` (0 à 1080, 540 = milieu ; hors de l'image pour entrer ensuite), `expression`, `regard`
  (gauche, droite, haut, bas), `geste`, `tient` (un téléphone ou un emoji), `tourne`.
  Deux personnages côte à côte : x = 290 et 780. À trois, `taille` 0,75 et x = 190, 540, 890.
  `tourne: true` retourne le dessin (pour montrer vers la gauche) ; `regard` reste celui qui est écrit.
  `montre`, `leve` et `salut` prennent de la place : à éviter quand deux personnages sont côte à côte.
- `objets` : `{"emoji": "🐶", "x": 950, "y": 1560, "taille": 210}`. Le sol est à y = 1640 : un objet posé a son centre à
  1640 moins la moitié de sa taille. Entre y = 750 et 1150 il cacherait les visages. Dans un plan serré, seuls le personnage
  visé et les objets du temps en cours sont dessinés.
- expressions : neutre, content, fier, surpris, panique, gene, triste, colere, amoureux, rire, blase
- gestes : repos, montre, leve, hanches, tient, tete, salut, reflechit

## Temps d'une scène (`temps`, dans l'ordre)
- `qui` + `dit` : une réplique. Sans `qui`, c'est le narrateur. `ecrit` : sous-titre différent de ce qui est dit.
- `audio` : fichier son à utiliser à la place de la voix fabriquée.
- `duree` : temps sans parole (0,6 s par défaut). `avant`, `apres` : silence autour de la réplique, en secondes.
- `camera` : large, moyen, `plan:nom`, `gros:nom`.
- `acteurs` : ce qui change (expression, geste, `x` pour marcher, `tremble`).
- `son` : pop, whoosh, ding, boum, bip, gling, aie. `secousse` : 10 à 16.
- `bandeau` : la règle, en majuscules, 6 mots max (45 caractères). Dans le premier temps de la première scène.

## Ce qui marche
- La règle est visible dès la première image et dite dans les 2 premières secondes.
- Une réplique = 8 mots au plus. Chaque scène finit sur une chute. La dernière renverse la règle.
- 35 à 50 secondes (le contrôle accepte de 20 à 60). Histoires, personnages et titres originaux.

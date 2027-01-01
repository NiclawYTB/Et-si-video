# Bilans, un par semaine, le plus récent en haut

Règles de décision :
- Plus de 3 fois la médiane de la chaîne : 2 variantes la semaine suivante.
- Moins de la moitié de la médiane : noter pourquoi, ne pas refaire ce sujet.
- Après 30 vidéos sans une seule à plus de 10 000 vues : proposer un autre format à Nicolas.
- Changer une seule chose à la fois.

## 01/01/2027, 12 h 20 : le #8 est sorti
- Publié à 12 h 10 par Metricool : le blocage de décembre ne s'applique plus. Sans doute un compteur remis à zéro le 1er du mois, mais la limite a aussi pu être levée : pas vérifié.
- Si elle est toujours de 4 par mois : #8, #10, #11 et #12 passent, tout est bloqué à partir du #13 (03/01, 12 h 10). Nicolas doit choisir avant : Buffer payant, Metricool payant, ou programmer lui-même dans YouTube.

## 01/01/2027, 1 h : Metricool bloque après 4 vidéos YouTube par mois
- #7 (31/12, 12 h 10) et #8 (31/12, 18 h 10) refusés : « Metricool Free accounts can temporarily publish 4 YouTube videos a month ». Les 20 publications par mois ne valent plus pour YouTube. Personne ne sait si le compteur repart le 1er du mois : réponse avec le #8, remis au 01/01 à 12 h 10 (#9 déplacé au 09/01).
- **Toujours relire l'état dans Metricool 10 minutes après chaque heure de sortie** : « PENDING » la veille ne garantit rien.
- Buffer gratuit ne publie plus les Shorts tout seul non plus (quota Google partagé). Buffer payant : 5 $ par mois et par chaîne, essai de 14 jours. Metricool Starter : 20 € HT par mois.
- Sans solution payante : Nicolas programme lui-même dans l'appli YouTube, avec les fichiers et les textes préparés.

## 31/12/2026, 2 h : premiers chiffres de Studio sur #4, #5, #6
Sur les 7 premières heures (relevé par Nicolas) :

| # | ouverture | vues | ont continué de regarder | regardé en moyenne | abonnés |
|---|---|---|---|---|---|
| 3 | ancienne | 957 à 4 h | 47,7 % | 91,3 % | |
| 4 | P, ancienne image | 1 068 | 55,5 % | 66,0 % | |
| 5 | F, nouvelle image | 1 525 | 60,5 % | 89,3 % | |
| 6 | P, nouvelle image | 1 397 | 59,2 % | 84,5 % | +4 |

- Le début monte à chaque version. P et F sont à égalité pour l'instant (1 point d'écart, 1 vidéo chacun).
- #4 : 96,9 % à 5 s, 67,3 % à 8 s. À cet endroit la conversation change de sujet et rien de neuf ne s'affiche entre 2 s et 10,5 s. Le #6 a une carte à 5,9 s, le #5 un jeu de répétition. Hypothèse, pas une preuve.
- 3 commentaires en tout, un par vidéo : le nôtre. Aucun spectateur n'a répondu.
- **Règle à partir du #7 : une nouveauté visible entre 4,5 et 7 s** (carte, compteur, pause drôle). Ajoutée aux 8 épisodes qui n'en avaient pas (#8, 9, 11 à 14, 18, 19).
- **Règle à partir du #7 : la carte de fin pose un choix en deux boutons**, repris dans le premier commentaire (`VOTE` dans `canape/dsl.py`). Le choix doit parler de la blague : « Qui a raison ? » ne marche pas quand les deux sont d'accord.
- Studio conseille 24 h entre deux Shorts. Nos chiffres ne le montrent pas : #5 et #6 sont sortis à 6 h d'écart et ont les deux meilleurs débuts depuis le #2. À comparer : 2 par jour du 31/12 au 3/01, 1 par jour du 4 au 8/01.
- À lire à J+2 sur #7 et #8 : la courbe entre 5 et 8 s, et le nombre de commentaires hors le nôtre.
- Encore à faire sur les épisodes 20 à 35 : cartes d'accroche, relance à 5-7 s, vote de fin.

## 30/12/2026, 22 h : bilan des 6 premiers Canapé
| # | En ligne depuis | Vues | Likes | Likes / vues | Image |
|---|---|---|---|---|---|
| 1 | 7 j | 1 500 | 17 | 1,1 % | ancienne |
| 2 | 7 j | 3 900 | 23 | 0,6 % | ancienne, cartes d'accroche |
| 3 | 45 h | 1 600 | 14 | 0,9 % | ancienne |
| 4 | 24 h | 1 100 | 11 | 1,0 % | ancienne, ouverture P |
| 5 | 9 h 30 | 1 500 | 25 | 1,7 % | nouvelle, ouverture F |
| 6 | 3 h 30 | 880 | 18 | 2,0 % | nouvelle, ouverture P |

- Abonnés : 37 → 41 en deux jours.
- Likes par vue : 0,8 % avant la nouvelle image (65 sur 8 100), 1,8 % depuis (43 sur 2 380). À garder.
- Les vues plafonnent entre 1 000 et 1 600 : le frein est l'entrée, pas la suite. Aucun commentaire de spectateur sur les 6 (seulement le nôtre).
- Cause probable trouvée en comparant avec le #2 : ses cartes (« 2 colocs. 1 question. 0 boulot. ») ajoutaient une blague ; depuis le #4, le titre répétait la question déjà dite et sous-titrée.
- **Changé à partir du #7 : cartes d'accroche à la place du titre** (table `ACC` de `canape/dsl.py`), agrandies de 74 à 100 px. Rien d'autre. À comparer avec #4 à #6 sur « ont continué de regarder ». But : 60 %.
- Suite, une chose à la fois : 1) cartes (#7 à #19) ; 2) titres « Quand ton pote… » sans numéro ; 3) un gag visible avant 3 s ; 4) un commentaire qui oblige à choisir un camp.

## 30/12/2026, 1 h
- 16 nouveaux épisodes fabriqués et contrôlés (20 à 35), rien de programmé : attendre l'OK de Nicolas.
- Metricool gratuit : 20 publications par mois. Janvier en a déjà 11, il en reste 9. Les 7 autres épisodes attendent février, une mise en ligne à la main ou un abonnement.
- Question ouverte : titres « Quand ton pote… » sans numéro à partir de ces épisodes (l'ordre de sortie ne suit plus les numéros).

## 29/12/2026, minuit : nouvelle version du moteur
- Image (visages vers la caméra, poisson refait, décor flou en gros plan, objets de la blague), son (91 % des mots compris au téléphone dans la rue, contre 72 %), fabrication 30 % plus rapide.
- **À partir du #5, toutes les vidéos ont la nouvelle image et le nouveau son.** Le #4 est le seul avec la nouvelle ouverture et l'ancienne image. Le test P / F reste valable entre les épisodes 5 à 15, pas contre le #4 ni le #3.
- 16 épisodes de plus (20 à 35), dialogues dans `lot4a.md` et `lot4b.md`. Le 28 (fève) doit sortir du 3 au 6 janvier, le 30 (soldes) du 6 janvier au 9 février, le 29 (résolutions) en janvier.
- Musique de fond prête mais éteinte : à faire écouter à Nicolas.

## 29/12/2026, 22 h
- #4 publié à 21 h 58 au lieu de 18 h 10 : limite d'utilisation atteinte à 16 h, avant la programmation. Leçon : programmer d'abord, améliorer ensuite.
- Nicolas a laissé le choix pour les 10 épisodes en attente (« Fais ce que tu veux ») : tout est programmé jusqu'au 8/01.
- Contrôle à l'œil neuf (`controle-2026-12-29.md`) : le coup de zoom de l'ouverture cachait les yeux de Sofiane derrière le titre. Retiré partout, « boum » baissé de 4 dB. #11 et #13 échangés (téléphone avant salade).
- Radar (`radar-2026-12-29.md`) : les petites chaînes 3D françaises qui percent titrent sur une situation vécue (« Quand… »), pas sur « Et si… ». À tester sur les prochains épisodes, avec l'accord de Nicolas.
- Heures changées : #4 à 22 h, à garder en tête pour comparer P et F.

## 29/12/2026, 5 h : test des ouvertures
- #3 après 4 h (YouTube Studio) : 957 vues, 91,3 % regardé en moyenne (d'habitude 56 à 61 %), mais 47,7 % seulement restent au début (d'habitude 47 à 56 %).
- #2 : 3 927 vues, 69,1 % restent. #1 : 1 511 vues, 75,9 % regardé.
- Différence visible : le #2 montre 3 cartes qui tombent une par une, coupe sur les deux colocs à 1,0 s, « boum » à 1,7 s. Le #3 garde un plan fixe toute la première phrase. Le thème de Noël, en pleine période de Noël, a pu aider aussi : une seule vidéo ne prouve rien.
- Changé sur #4 à #15 : seulement la première phrase (même voix, même durée). Titre en deux temps, coupe vers 1 s, « boum » sur le mot fort.
- Deux premières images comparées, mélangées entre 12 h et 18 h : P = le poisson bondit devant la caméra (#4, 6, 7, 10, 11, 14), F = très gros plan qui recule d'un coup (#5, 8, 9, 12, 13, 15).
- À lire : « ont continué de regarder » dans Studio, à J+2. But : dépasser 60 %. Garder P ou F s'il gagne d'au moins 5 points sur les 6 vidéos.

## 29/12/2026
- 14 Shorts visibles sur et_si?, médiane 1 300 vues. Meilleurs : Le Canapé #2 (3 900), « Il accuse le serveur de vol » (3 300). Pires : Vésuve (34), Lune (249).
- Décision : une semaine de « Et si… » sur Le Canapé, 7 épisodes (#3 à #9), 1 par jour. Moteur 2D gardé en réserve.
- Changé par rapport aux épisodes 1 et 2 : voix Supertonic 3 au lieu d'ElevenLabs. Regarder si ça change la rétention.

# Publier par Metricool : constaté le 29/12/2026

- Marche : `createScheduledPost` avec `providers` youtube, `youtubeData.type` = short, adresse `raw.githubusercontent.com/NiclawYTB/Et-si-video/media/<fichier>.mp4`.
- Une date à +3 min convient : vidéo en ligne à l'heure, premier commentaire posté (`firstCommentText`), mais pas épinglé.
- Metricool copie le fichier dès la programmation (adresse static.metricool.com) : retirer aussitôt les MP4 de la branche `media`.
- La suppression de la branche est refusée depuis ces sessions. La remplacer par un commit orphelin sans vidéo (`push --force` sur `media` seulement).
- L'adresse publique s'obtient avec `getScheduledPosts` (publicUrl). Le navigateur cloud affiche « Video unavailable » même pour les vidéos publiques : vérifier sur la page de la chaîne.
- YouTube a choisi lui-même la couverture (une image du milieu).

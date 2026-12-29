#!/bin/bash
# deposer.sh suffixe fichier… : dépose des vidéos sur la branche publique temporaire « media » ; deposer.sh vider : la vide
set -e; R=/home/claude/et-si-video; rm -rf /tmp/media; git clone -q --no-checkout --shared $R /tmp/media; cd /tmp/media
git remote set-url origin "$(git -C $R remote get-url origin)"; git config user.name "$(git -C $R log -1 --format=%an)"; git config user.email "$(git -C $R log -1 --format=%ae)"
git fetch -q origin media; git checkout -q -B media FETCH_HEAD
if [ "$1" = vider ]; then git checkout -q --orphan vide; git rm -rq --cached .; rm -f *.mp4; git add README.md; git commit -qm "Branche de passage pour les vidéos (vide)"; git push -qf origin vide:media 2>&1 | grep -v "moved\|Et-si-video.git\|acknowledg\|negotiation" || true; git fetch -q origin media; git ls-tree --name-only -r FETCH_HEAD; exit; fi
s=$1; shift; i=0
for n in "$@"; do cp $R/videos/$n.mp4 $n-$s.mp4; git add -A; i=$((i+1)); if [ $((i%3)) = 0 ] || [ $i = $# ]; then git commit -qm "Vidéos à copier par Metricool"; git push -q origin media 2>&1 | grep -v "moved\|Et-si-video.git" || true; fi; done
sleep 4; for n in "$@"; do echo "$n $(curl -sI https://raw.githubusercontent.com/NiclawYTB/Et-si-video/media/$n-$s.mp4 | grep -i '^HTTP/2\|content-length' | tr -d '\r' | tr '\n' ' ') local $(stat -c %s $n-$s.mp4)"; done

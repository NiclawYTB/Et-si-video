"""Le petit langage des épisodes du Canapé. Un lot = un fichier qui commence par `from dsl import *`."""
import json,re
from pathlib import Path
ICI=Path(__file__).resolve().parent
def D(q,x,s,me,autre,**k):
    """réplique : qui, texte, plans, geste+regard de celui qui parle, geste+regard de l'autre"""
    x=re.sub(r'(?<![^\s|])([^\s*|]+)\*',r'*\1',x)   # l’*année -> *l’année
    l=dict(q=q,x=x,s=s); o={'E':'S','S':'E'}.get(q)
    if o: l[q]=me; l[o]=autre
    else: l['S']=me; l['E']=autre; l['f']=1
    l.update(k); return l
def P(d,s,S,E,**k): return dict(p=d,s=s,S=S,E=E,**k)
R=lambda v:['Repos',v]
def fin(a,b): return P(1.7,[[0,'deux',-.12]],R('E'),R('S'),h={'S':{'haut':.9},'E':{'haut':1.2}},hud=[[.2,1.7,'perdu',a,b]],fx=[[.2,'gong']])
def poisson(x,avant=.75,**k): return [P(avant,[[0,'pov',.8]],R('F'),R('F'),f=1,h={'S':{'haut':.8},'E':{'haut':1}}),D('F',x,[[0,'poisson',.10,[.1]]],R('F'),R('F'),g=.25,**k)]
H={}
# Ouverture, recette du #2 (69 % des gens restent, contre 48 % pour le #3) : voix tout de suite, titre en deux temps,
# coupe vers 1 s, « boum » sur le mot fort (sans coup de zoom : il montait les visages derrière le titre). Deux premières images comparées : P = le poisson bondit devant la caméra,
# F = très gros plan qui recule d'un coup. Répartition mélangée entre 12 h et 18 h pour ne pas confondre avec l'horaire.
OUV={10:('P','w4','deux','w7'),11:('F','w4','deux','w7'),4:('P','w5','deux','w7'),12:('P','w4','mid','w5'),5:('F',.95,'deux','55%'),13:('F','w5','deux','w9'),
 6:('P','w5','deux','w5'),14:('P','w4','pizza','w7'),7:('F','w5','large',None),15:('F','w4','deux','w5'),8:('P','w6','deux','w7'),9:('F','w5','mid','w8'),
 16:('F','w4','deux','w5'),17:('P','w5','deux','w7'),18:('F','w4','deux','w6'),19:('P','w4','mid','w5')}
# Cartes d'accroche, comme au #2 : elles AJOUTENT une blague au lieu de répéter la question (déjà dite et sous-titrée).
# Le premier nombre, facultatif, est l'écart entre les cartes (0,42 s par défaut).
ACC={12:[.39,'2 colocs.','0 ticket.','3 000 € gagnés.'],5:['2 colocs.','1 sieste.','1 année ratée.'],13:['2 colocs.','1 douche.','1 idée par an.'],6:['2 colocs.','1 canapé.','365 jours.'],
 15:['2 colocs.','1 téléphone perdu.','0 logique.'],7:['1 télé éteinte.','1 spectateur.'],14:['2 colocs.','1 pizza.','0 en maths.'],8:['2 colocs.','1 frigo.','0 scientifique.'],
 9:['2 colocs.','7 dimanches.','0 boulot.'],16:['2 colocs.','1 boulet.','0 suspect.'],17:['2 colocs.','1 réveil.','0 repos.'],18:['2 colocs.','1 chargeur.','0 preuve.'],19:['2 colocs.','1 voisin.','0 bruit.']}
# Vote à la fin, sous la carte de fin : la question, puis deux réponses (Sofiane / Enzo par défaut), la même que dans le premier commentaire (aucun commentaire de spectateur relevé sur #4, #5 et #6).
VOTE={12:['C’EST LOGIQUE ?','OUI','NON'],5:['IL A RATÉ L’ANNÉE ?','OUI','NON'],13:['TES IDÉES, C’EST OÙ ?','DOUCHE','LIT'],6:['T’ES PLUTÔT QUI ?'],15:['TU PERDS QUOI ?','TÉLÉPHONE','CLÉS'],7:['TON PRÉFÉRÉ ?'],
 14:['ÇA S’ANNULE ?','VRAI','FAUX'],8:['T’AS DÉJÀ ESSAYÉ ?','OUI','NON'],9:['C’EST QUEL JOUR ?','DIMANCHE','LUNDI'],16:['C’EST QUI LE BOULET ?'],17:['T’AS DÉJÀ RÊVÉ DU TAF ?','OUI','NON'],18:['IL EST À QUI ?'],19:['TON VOISIN ENTEND…','TOUT','RIEN']}
def ep(n,nom,titre,desc,tags,com,EP,ouv=None,acc=None,vote=None):
  vote=vote or VOTE.get(n)
  if vote: EP[-1]['hud'].append([.45,1.7,'vote',*vote]); EP[-1]['fx'].append([.45,'pop'])
  ouv=ouv or OUV.get(n)
  if ouv:
    o,coupe,plan,fort=ouv; l=EP[0]; l['ouv']='poisson' if o=='P' else 'face'
    l['s']=[[0,'Eg',.08],[coupe,plan,.05]]
    l['fx']=[[0,'plouf' if o=='P' else 'whoosh'],[.36,'pop'],[coupe,'whoosh'],[fort,'boum'] if fort else [coupe,'bip']]
    if o=='F': l['choc']=[.13]
    acc=acc or ACC.get(n)
    if acc:
      pas=acc[0] if isinstance(acc[0],float) else .42
      l['hud']=[[h[0],h[1],'accroche',*acc] if h[2]=='titre' else h for h in l['hud']]
      l['fx']=[l['fx'][0],[pas,'pop'],[2*pas,'pop']][:len(acc)-(acc[0]==pas)]+l['fx'][2:]
  json.dump(dict(titre=titre,description=desc,hashtags=tags,commentaire=com,EP=EP),open(ICI/f'episodes/{n:02d}-{nom}.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
T=['#shorts','#humour','#coloc','#etsi','#animation']

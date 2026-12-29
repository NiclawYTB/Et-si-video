import json,re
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
# coupe vers 1 s, « boum » sur le mot fort. Deux premières images comparées : P = le poisson bondit devant la caméra,
# F = très gros plan qui recule d'un coup. Répartition mélangée entre 12 h et 18 h pour ne pas confondre avec l'horaire.
OUV={10:('P','w4','deux','w7'),11:('F','w4','deux','w7'),4:('P','w5','deux','w7'),12:('P','w4','mid','w5'),5:('F',.95,'deux','55%'),13:('F','w5','profil','w9'),
 6:('P','w5','large','w5'),14:('P','w4','pizza','w7'),7:('F','w5','large',None),15:('F','w4','deux','w5'),8:('P','w6','deux','w7'),9:('F','w5','mid','w8'),
 16:('F','w4','deux','w5'),17:('P','w5','deux','w7'),18:('F','w4','deux','w6'),19:('P','w4','mid','w5')}
def ep(n,nom,titre,desc,tags,com,EP):
  if n in OUV:
    o,coupe,plan,fort=OUV[n]; l=EP[0]; l['ouv']='poisson' if o=='P' else 'face'
    l['s']=[[0,'Eg',.08],[coupe,plan,.05]+([[fort]] if fort and fort!=coupe else [])]
    l['fx']=[[0,'plouf' if o=='P' else 'whoosh'],[.36,'pop'],[coupe,'whoosh'],[fort,'boum'] if fort else [coupe,'bip']]
    if o=='F': l['choc']=[.13]
  json.dump(dict(titre=titre,description=desc,hashtags=tags,commentaire=com,EP=EP),open(f'episodes/{n:02d}-{nom}.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
T=['#shorts','#humour','#coloc','#etsi','#animation']
cpt=lambda v,neuf=0,c=None:[0,99,'compteur','SOFIANE DOIT',v,c,neuf]

ep(3,'vingt-balles','Et si je te remboursais avec ton argent ? 💸 | Le Canapé #3','Enzo prête vingt balles. Sofiane rembourse. Enfin… en théorie.',T,'On a tous un Sofiane dans sa vie. Tague-le 👀',[
 D('E','Tu me dois|*vingt *balles.',[[0,'Eg',.12]],['Parle','S'],R('T'),h={'E':{'bas':.6},'S':{'las':.2}},hud=[[0,99,'titre',['ET SI JE TE REMBOURSAIS','AVEC TON ARGENT ?']]],fx=[['w3','boum']]),
 D('S','Et si je te remboursais|*maintenant ?',[[0,'Sg',.10]],['Parle','E'],R('S'),h={'S':{'sourire':.4}},hud=[cpt('20 €',1)],fx=[[0,'pop']]),
 D('E','Ah bah *ouais !',[[0,'Eg',.12]],['Hausse','S'],R('E'),h={'E':{'haut':1,'sourire':.6}},hud=[cpt('20 €')]),
 D('S','Prête-moi *vingt *balles.',[[0,'S',.06,['w1']]],['Explique','E'],R('S'),hud=[cpt('20 €')],fx=[['w1','boum']],g=.35),
 D('E','Tiens.',[[0,'deux',.05]],['Penche','S'],R('E'),hud=[cpt('40 €',1,'#ff5a45')],fx=[[.05,'bip']],g=.25),
 D('S','Tiens.|Tes *vingt *balles.',[[0,'profil',.10]],['Penche','E'],['Penche','S'],hud=[[0,'w1','compteur','SOFIANE DOIT','40 €','#ff5a45',0],['w1',99,'compteur','SOFIANE DOIT','20 €',None,1]],fx=[['w1','gling']]),
 D('E','*Nickel.|C’est *réglé.',[[0,'Eg',.12]],['Parle','S'],R('T'),h={'E':{'sourire':.8}},hud=[cpt('20 €')]),
 P(2.0,[[0,'large'],[.8,'Eg',.20]],R('T'),['Reflechit','H'],h={'E':{'bas':.8}},hud=[[.25,1.75,'pense','ENZO RÉFLÉCHIT',3]],fx=[[.25,'pop']]),
 D('E','Attends…|c’était *MON billet.',[[0,'Eg',.14,['w2']]],['Parle','S'],R('T'),h={'E':{'bas':1}},hud=[cpt('20 €')],fx=[['w2','boum']]),
 D('S','Et je te l’ai *rendu.',[[0,'Sg',.10]],['Hausse','E'],R('S'),h={'S':{'las':.18}},hud=[cpt('20 €')],essai=1),
 D('E','Ah ouais.|T’es *honnête, toi.',[[0,'E',.06]],['Parle','S'],R('E'),h={'E':{'sourire':.6,'haut':.5}},hud=[cpt('20 €')]),
 D('S','Toujours.|T’as pas *cinquante ?',[[0,'S',.06,['w3']]],['Explique','E'],R('S'),h={'S':{'sourire':.4}},hud=[cpt('20 €')],fx=[['w3','boum']]),
 D('E','Pour quoi *faire ?',[[0,'Eg',.12]],R('S'),R('E'),h={'E':{'haut':1}},hud=[cpt('20 €')]),
 D('S','Pour te *rembourser.',[[0,'Sg',.16]],['Un','E'],R('S'),hud=[cpt('20 €')],g=.3),
 D('E','Ah bah *vas-y !',[[0,'deux',.08]],['Hausse','S'],R('E'),h={'E':{'sourire':.9}},hud=[cpt('70 €',1,'#ff5a45')],fx=[[.05,'aie']]),
 *poisson('C’était *MON billet.'), fin('ARNAQUE RÉUSSIE','Sofiane doit 70 €')])

ep(4,'demain','Et si tu dors pas, demain c’est quand ? 🛏️ | Le Canapé #6','Enzo n’a pas dormi depuis mardi. Donc on est encore mardi. Logique.',T,'Et toi, t’es quel jour là ? 👇',[
 D('E','Et si je dors *pas…|c’est quand, *demain ?',[[0,'E',.10,['w7']]],['Parle','S'],R('T'),h={'E':{'haut':1}},hud=[[0,99,'titre',['ET SI TU DORS PAS','C’EST QUAND, DEMAIN ?']]],fx=[['w7','boum']]),
 D('S','Demain, ça commence|quand tu te *réveilles.',[[0,'Sg',.08]],['Explique','E'],R('S'),h={'S':{'las':.15}}),
 D('E','Donc si je dors pas…',[[0,'Eg',.12]],['Reflechit','S'],R('E'),h={'E':{'bas':.5}}),
 D('S','T’es encore *hier.',[[0,'S',.06,['w2']]],['Un','E'],R('S'),hud=[['w2',99,'gros','HIER','pour toujours']],fx=[['w2','boum']],g=.35),
 D('E','J’ai pas dormi|depuis *mardi.',[[0,'deux',.06]],['Parle','S'],R('E'),h={'E':{'las':.35}}),
 D('S','Alors t’es *mardi.',[[0,'Sg',.12]],['Hausse','E'],R('S')),
 D('E','Et toi,|t’as *dormi ?',[[0,'Eg',.12]],['Penche','S'],R('E'),h={'E':{'haut':1}}),
 D('S','Toute la *journée.',[[0,'S',.05]],['Parle','E'],R('S'),h={'S':{'sourire':.5}}),
 D('E','Donc t’es *jeudi ?',[[0,'E',.08,['w2']]],['Pointe','S'],R('E'),h={'E':{'haut':1}},fx=[['w2','pop']],g=.4),
 D('S','On vit pas|le *même *jour, frérot.',[[0,'profil',.10]],['Penche','E'],['Penche','S'],hud=[[.1,99,'duo','CALENDRIER DU CANAPÉ',['Enzo','MARDI','#ff5a45'],['Sofiane','JEUDI','#58c46a']]],fx=[[.1,'whoosh']],g=.7),
 P(1.1,[[0,'large']],R('T'),['Reflechit','H']),
 D('E','Du coup, le *loyer,|c’est quand ?',[[0,'Eg',.12]],['Parle','S'],R('T'),h={'E':{'bas':.5}}),
 D('S','Pour toi ? *Jamais.',[[0,'Sg',.14,['w2']]],['Un','E'],R('S'),h={'S':{'sourire':.3}},fx=[['w2','boum']],g=.3),
 D('E','Je dors plus *jamais.',[[0,'deux',.08]],['Explique','T'],R('E'),h={'E':{'sourire':.9}},fx=[['w3','gling']]),
 *poisson('Moi, j’ai pas de *paupières.'), fin('LOYER : JAMAIS','Enzo 1 – 0 Propriétaire')])

ep(5,'minuit','Et si tu t’endors à 23 h 59, tu rates l’année ? 🎆 | Le Canapé #8','31 décembre. Deux colocs, un canapé, et une question qui change tout.',['#shorts','#humour','#nouvelan','#etsi','#animation'],'T’as déjà raté une année, toi ? 😴',[
 D('E','Et si je m’endors|à *23 h 59 ?',[[0,'deux',.06],['50%','Eg',.10]],['Parle','S'],R('T'),dit="Et si je m'endors à vingt-trois heures cinquante-neuf ?",h={'E':{'haut':1}},hud=[[0,99,'titre',['ET SI TU T’ENDORS','À 23 H 59 ?']]],fx=[['50%','boum']]),
 D('S','Tu rates l’*année.',[[0,'Sg',.12]],['Hausse','E'],R('S'),h={'S':{'las':.18}}),
 D('E','*TOUTE l’année ?',[[0,'Eg',.16]],['Penche','S'],R('E'),h={'E':{'haut':1.2}},fx=[[.05,'boum']]),
 D('S','Elle arrive à *minuit.|Si t’es pas là, elle *repart.',[[0,'S',.06],['w4','profil',.10]],['Explique','E'],R('S')),
 D('E','Elle repart *où ?',[[0,'Eg',.12]],['Parle','S'],R('E'),h={'E':{'bas':.7}}),
 D('S','Chez quelqu’un|de *réveillé.',[[0,'Sg',.10]],['Parle','E'],R('S')),
 D('E','L’an dernier,|je *dormais.',[[0,'E',.06]],['Reflechit','T'],R('E'),h={'E':{'bas':.4}},g=.3),
 D('S','Ben voilà.|Ça explique ta *vie.',[[0,'Sg',.12,['w5']]],['Hausse','E'],R('S'),fx=[['w5','boum']]),
 D('E','Donc j’ai pas eu|*2026 ?',[[0,'Eg',.14]],['Parle','S'],R('E'),dit="Donc j'ai pas eu deux mille vingt-six ?",h={'E':{'haut':1.1}}),
 D('S','T’as quel *âge ?',[[0,'S',.06]],['Penche','E'],R('S')),
 D('E','*Vingt-trois.',[[0,'Eg',.08]],['Parle','S'],R('E')),
 D('S','Vingt-*DEUX.',[[0,'Sg',.14]],['Un','E'],R('S'),dit='Vingt-deux.',hud=[[.1,99,'gros','22 ANS','une année remboursée','#58c46a']],fx=[[.1,'boum']],g=.7),
 P(1.2,[[0,'large']],R('T'),R('T'),h={'E':{'haut':.6}}),
 D('E','Je me sens plus *jeune.',[[0,'deux',.08]],['Parle','T'],['Facepalm','T'],h={'E':{'sourire':.9}},fx=[['w4','gling']]),
 *poisson('Moi, je l’ai vue *passer.'), fin('ANNÉE RATÉE','Bonne année quand même')])

ep(6,'un-an','Et si ça faisait un an qu’on est sur ce canapé ? 🛋️ | Le Canapé #10','1er janvier, premier débat de l’année. Et la pizza est toujours là.',['#shorts','#humour','#bonneannee','#etsi','#animation'],'T’as pas mangé depuis combien de temps ? Depuis l’année dernière ? 🍕',[
 D('E','Et si ça faisait|un *AN qu’on est là ?',[[0,'large',.08],['w5','Eg',.12]],['Parle','S'],R('T'),dit="Et si ça faisait un an qu'on est là ?",h={'E':{'haut':1}},hud=[[0,99,'titre',['ET SI ÇA FAISAIT UN AN','QU’ON EST SUR CE CANAPÉ ?']]],fx=[['w5','boum']]),
 D('S','On s’est assis *hier.',[[0,'Sg',.10]],['Hausse','E'],R('S'),h={'S':{'las':.18}}),
 D('E','Hier, c’était|l’année *dernière.',[[0,'Eg',.14,['w3']]],['Un','S'],R('E'),h={'E':{'haut':1}},fx=[['w3','boum']],g=.5),
 D('S','Ah *ouais…',[[0,'Sg',.12]],R('T'),R('S'),h={'S':{'haut':.8}},hud=[[0,99,'duo','TEMPS SUR LE CANAPÉ',['En vrai','1 JOUR','#58c46a'],['Selon Enzo','1 AN','#ff5a45']]],fx=[[0,'whoosh']],g=.6),
 D('E','T’as mangé *quand ?',[[0,'E',.06]],['Penche','S'],R('E')),
 D('S','L’année *dernière.',[[0,'S',.06]],['Reflechit','T'],R('S'),h={'S':{'bas':.6}}),
 D('E','Frérot,|ça fait un *AN !',[[0,'Eg',.16]],['Hausse','S'],R('E'),dit='Frérot, ça fait un an !',h={'E':{'haut':1.2}},fx=[['w4','boum']]),
 D('S','C’est pour ça|que j’ai *faim.',[[0,'Sg',.12]],['Parle','E'],R('S')),
 P(1.0,[[0,'large']],R('B'),R('B')),
 D('E','Et la *pizza,|elle date de quand ?',[[0,'pizza',.12],['55%','Eg',.08]],['Parle','B'],R('B'),fx=[[0,'whoosh']]),
 D('S','L’année *dernière.',[[0,'Sg',.12]],['Hausse','E'],R('S'),g=.35),
 D('E','C’est une pizza|de *collection.',[[0,'deux',.08]],['Explique','S'],['Facepalm','T'],h={'E':{'sourire':.8}},fx=[['w4','gling']]),
 D('S','On la *goûte ?',[[0,'Sg',.10]],['Penche','E'],R('S')),
 D('E','T’es fou ?|Elle prend de la *valeur.',[[0,'Eg',.14,['w6']]],['Parle','S'],R('E'),h={'E':{'haut':1.1}},fx=[['w6','boum']]),
 *poisson('Moi, on m’a pas nourri|depuis l’année *dernière.'), fin('POISSON OUBLIÉ','365 jours, zéro granulé')])

ep(7,'tele','Et si c’était la télé qui nous regarde ? 📺 | Le Canapé #12','La télé est éteinte. Enfin, c’est ce qu’ils croient.',T,'Vous nous regardez depuis où ? 👀',[
 D('E','Et si c’était la *télé|qui nous *regarde ?',[[0,'Eb',.08],['w5','large',.06]],['Parle','T'],R('T'),h={'E':{'haut':1}},hud=[[0,'w5','titre',['ET SI C’ÉTAIT LA TÉLÉ','QUI NOUS REGARDE ?']],['w5',99,'tele','EN DIRECT','Le Canapé, saison 1']],fx=[['w5','bip']]),
 D('S','Elle est *éteinte.',[[0,'Sg',.10]],R('E'),R('S'),h={'S':{'las':.2}}),
 D('E','Nous *aussi.',[[0,'Eg',.14]],['Hausse','S'],R('E'),fx=[['w1','boum']],g=.5),
 D('S','On fait *quoi, là ?',[[0,'S',.06]],['Parle','E'],R('S'),h={'S':{'bas':.6}}),
 D('E','*Rien.',[[0,'Eg',.08]],R('S'),R('E')),
 D('S','Depuis *quand ?',[[0,'Sg',.08]],R('E'),R('S'),h={'S':{'bas':.7}}),
 D('E','*Mardi.',[[0,'Eg',.12]],['Hausse','S'],R('E'),g=.35),
 D('S','C’est une série *nulle.',[[0,'deux',.06]],['Soupir','T'],R('E'),fx=[['w3','boum']]),
 D('E','Y a *deux personnages.',[[0,'E',.06]],['Compte','S'],R('E')),
 D('S','Et un *poisson.',[[0,'S',.06],['50%','poisson',.05]],['Pointe','F'],R('F')),
 D('E','C’est lui,|le *héros ?',[[0,'Eg',.10]],['Parle','F'],R('F'),h={'E':{'haut':.8}}),
 D('S','J’espère *pas.',[[0,'Sg',.10]],['Hausse','E'],R('S')),
 D('E','Tu crois|qu’on va être *annulés ?',[[0,'Eg',.14]],['Penche','S'],R('E'),h={'E':{'haut':1.2}},fx=[['w5','boum']]),
 D('S','Vite.|Fais un *truc.',[[0,'Sg',.14]],['Penche','E'],R('S'),h={'S':{'bas':1}},g=.1),
 P(2.1,[[0,'large',.02]],R('T'),['Hausse','T'],h={'E':{'sourire':1},'S':{'sourire':.6}},hud=[[0,99,'tele','EN DIRECT','1 spectateur']]),
 D('E','Quel *épisode !',[[0,'deux',.08]],['Explique','T'],R('T'),h={'E':{'sourire':.9}},fx=[['w1','gling']]),
 *poisson('J’ai *zappé.'), fin('SÉRIE ANNULÉE','0 spectateur')])

ep(8,'frigo','Et si la lumière du frigo s’éteignait jamais ? 💡 | Le Canapé #14','Enzo a un doute sur le frigo. Sofiane a une méthode scientifique.',T,'Vous avez déjà vérifié, vous ? 🧊',[
 D('E','Et si la lumière du *frigo|s’éteignait *jamais ?',[[0,'profil',.08],['w7','Eg',.10]],['Parle','S'],R('T'),h={'E':{'haut':1}},hud=[[0,99,'titre',['ET SI LA LUMIÈRE DU FRIGO','S’ÉTEIGNAIT JAMAIS ?']]],fx=[['w7','boum']]),
 D('S','Elle s’éteint|quand tu *fermes.',[[0,'Sg',.08]],['Explique','E'],R('S'),h={'S':{'las':.18}}),
 D('E','T’es allé *voir ?',[[0,'Eg',.14]],['Penche','S'],R('E'),h={'E':{'haut':1.1}},g=.7),
 D('S','*Non.',[[0,'Sg',.10]],R('T'),R('S'),h={'S':{'haut':.8}},fx=[[0,'boum']]),
 D('E','Donc tu fais *confiance|à un *frigo.',[[0,'E',.06]],['Pointe','S'],R('E'),h={'E':{'bas':.5}}),
 D('S','C’est un *bon frigo.',[[0,'S',.06]],['Hausse','E'],R('S')),
 D('E','Et si je me mettais|*dedans ?',[[0,'Eg',.12]],['Un','S'],R('E'),h={'E':{'haut':1}},fx=[['w5','pop']]),
 D('S','Et tu me le dis|*comment ?',[[0,'Sg',.10]],['Parle','E'],R('S')),
 D('E','Je *crie.',[[0,'Eg',.12]],['Hausse','S'],R('E')),
 D('S','Si tu cries, j’*ouvre.|Si j’ouvre, ça s’*allume.',[[0,'S',.05],['w4','profil',.10]],['Compte','E'],R('S'),hud=[[.1,99,'duo','EXPÉRIENCE DU FRIGO',['Enzo crie','J’OUVRE'],['J’ouvre','ÇA S’ALLUME','#ff5a45']]],fx=[[.1,'whoosh']],g=.4),
 P(1.7,[[0,'large'],[.6,'Eg',.16]],R('T'),['Reflechit','H'],h={'E':{'bas':.7}},hud=[[.2,1.5,'pense','ENZO RÉFLÉCHIT',4]]),
 D('E','On saura *jamais.',[[0,'deux',.06]],['Soupir','T'],R('T')),
 D('S','C’est ça,|la *science.',[[0,'Sg',.14]],['Un','E'],R('S'),h={'S':{'sourire':.4}},fx=[['w3','gling']]),
 *poisson('Éteignez déjà le *salon.'), fin('MYSTÈRE NON RÉSOLU','Frigo 1 – 0 Science')])

ep(9,'lundi','Et si on travaille pas, c’est quand même lundi ? 😴 | Le Canapé #15','Lundi matin. Enfin, ça dépend pour qui.',['#shorts','#humour','#lundi','#etsi','#animation'],'T’es à combien de dimanches par semaine ? 😅',[
 D('E','Et si on travaille *pas,|c’est quand même *lundi ?',[[0,'mid',.10],['w5','Eg',.10]],['Parle','S'],R('T'),h={'E':{'haut':1}},hud=[[0,99,'titre',['ET SI ON TRAVAILLE PAS','C’EST QUAND MÊME LUNDI ?']]],fx=[['w8','boum']]),
 D('S','*Non.',[[0,'Sg',.08]],R('E'),R('S'),h={'S':{'las':.2}},g=.2),
 D('E','C’est *quoi, alors ?',[[0,'Eg',.12]],['Hausse','S'],R('E'),h={'E':{'haut':1}}),
 D('S','Un *dimanche.|De *secours.',[[0,'S',.06,['w3']]],['Explique','E'],R('S'),fx=[['w3','boum']],g=.35),
 D('E','Et *mardi ?',[[0,'Eg',.12]],['Penche','S'],R('E')),
 D('S','*Pareil.',[[0,'Sg',.10]],['Hausse','E'],R('S')),
 D('E','Donc on a|*sept dimanches.',[[0,'E',.06,['w3']]],['Compte','S'],R('E'),hud=[['w3',99,'gros','7','DIMANCHES']],fx=[['w3','boum']]),
 D('S','Par *semaine.',[[0,'Sg',.12]],['Un','E'],R('S'),h={'S':{'sourire':.5}},g=.3),
 D('E','Le dimanche,|on se *repose, non ?',[[0,'deux',.06]],['Parle','S'],R('E')),
 D('S','*Voilà.',[[0,'S',.06]],R('E'),R('S')),
 D('E','On se repose|de *quoi ?',[[0,'Eg',.16]],['Penche','S'],R('E'),h={'E':{'bas':.8}},fx=[['w4','boum']],g=.2),
 P(1.7,[[0,'large'],[.8,'Sg',.12]],['Reflechit','H'],R('S'),h={'S':{'bas':.6}},hud=[[.2,1.5,'pense','SOFIANE RÉFLÉCHIT',6]]),
 D('S','Du *dimanche.',[[0,'Sg',.10]],['Hausse','E'],R('S'),fx=[['w1','boum']]),
 D('E','Je suis *crevé.',[[0,'E',.08]],['Soupir','T'],R('E'),h={'E':{'las':.4}}),
 D('S','Prends ta *journée.',[[0,'deux',.08]],['Parle','E'],R('S'),h={'S':{'sourire':.4}},fx=[['w2','gling']]),
 *poisson('Et moi, je tourne|en *rond.'), fin('BURN-OUT','après 7 jours de repos')])

# ---- deuxième lot : les midis
ep(10,'cinq-minutes','Et si « cinq minutes », ça durait cinq minutes ? ⏱️ | Le Canapé #4','Sofiane arrive dans cinq minutes. Depuis hier.',T,'C’est qui, le « j’arrive » de ton groupe ? 👀',[
 D('E','Et si *cinq *minutes,|ça durait cinq *minutes ?',[[0,'Eb',.08],['w4','Eg',.12]],['Parle','S'],R('T'),h={'E':{'haut':1}},hud=[[0,99,'titre',['ET SI « CINQ MINUTES »','ÇA DURAIT CINQ MINUTES ?']]],fx=[['w7','boum']]),
 D('S','*Impossible.',[[0,'Sg',.10]],['Hausse','E'],R('S'),h={'S':{'las':.18}}),
 D('E','Tu m’as dit j’arrive.|*Hier.',[[0,'Eg',.10,['w4']]],['Parle','S'],R('E'),h={'E':{'bas':.8}},fx=[['w4','boum']]),
 D('S','J’étais en *route.',[[0,'S',.06]],['Explique','E'],R('S')),
 D('E','T’étais *assis.',[[0,'deux',.08]],['Pointe','S'],R('E'),fx=[['w1','pop']]),
 D('S','Dans ma tête,|j’étais *parti.',[[0,'Sg',.10]],['Un','E'],R('S'),h={'S':{'sourire':.3}}),
 D('E','Et la *vaisselle ?',[[0,'Eg',.12]],['Penche','S'],R('E'),h={'E':{'haut':.8}}),
 D('S','Cinq *minutes.',[[0,'S',.05]],R('T'),R('S'),h={'S':{'las':.25}}),
 D('E','Ça fait trois|*semaines !',[[0,'Eg',.16,['w3']]],['Hausse','S'],R('E'),h={'E':{'haut':1.2}},fx=[['w3','boum']]),
 D('S','Donc il reste|*deux minutes.',[[0,'Sg',.12]],['Compte','E'],R('S'),hud=[[.1,99,'duo','CONVERSION OFFICIELLE',['1 minute','1 SEMAINE','#ff5a45'],['Il reste','2 MINUTES','#58c46a']]],fx=[[.1,'whoosh']],g=.6),
 P(1.7,[[0,'large'],[.7,'Eg',.16]],R('T'),['Reflechit','H'],h={'E':{'bas':.8}},hud=[[.2,1.5,'pense','ENZO CALCULE',2]]),
 D('E','Donc|*deux *semaines ?',[[0,'E',.06]],['Compte','S'],R('E'),h={'E':{'haut':.8}}),
 D('S','Large. J’ai le *temps.',[[0,'deux',.08]],['Soupir','T'],R('S'),h={'S':{'sourire':.6}},fx=[['w3','gling']]),
 *poisson('Et mon *eau,|on la change *quand ?'), fin('« J’ARRIVE »','Arrivée prévue : en mars')])

ep(11,'cerveau','Et si on avait un seul cerveau pour deux ? 🧠 | Le Canapé #5','Un cerveau, deux colocs. Reste à savoir qui l’a en ce moment.',T,'Entre toi et ton pote, c’est qui qui a le cerveau ? 🧠',[
 D('E','Et si on avait|un *cerveau pour deux ?',[[0,'deux',.04]],['Un','S'],R('T'),h={'E':{'haut':1}},hud=[[0,99,'titre',['ET SI ON AVAIT','UN CERVEAU POUR DEUX ?']]],fx=[['w4','boum']]),
 D('S','C’est pas *possible.',[[0,'Sg',.10]],['Parle','E'],R('S'),h={'S':{'las':.2}}),
 D('E','J’allais dire *pareil.',[[0,'Eg',.14]],['Pointe','S'],R('E'),h={'E':{'haut':1.1}},fx=[['w2','pop']],g=.35),
 D('S','*Arrête.',[[0,'Sg',.12]],R('E'),R('S'),h={'S':{'bas':.8}}),
 D('E','J’allais dire *arrête.',[[0,'Eg',.16]],['Hausse','S'],R('E'),h={'E':{'haut':1.2}},fx=[['w2','pop']],g=.3),
 D('S','Pense à un *chiffre.',[[0,'S',.06]],['Un','E'],R('S'),h={'S':{'bas':.4}}),
 D('E','*Sept.',[[0,'Eg',.08]],R('S'),R('E'),h={'E':{'sourire':.6}}),
 D('S','Fallait pas le *dire !',[[0,'profil',.10]],['Penche','E'],['Repos','S'],h={'S':{'bas':1}}),
 D('E','T’avais *quoi, toi ?',[[0,'E',.06]],['Parle','S'],R('E'),g=.6),
 D('S','*Sept.',[[0,'Sg',.16,['w0']]],R('T'),R('S'),h={'S':{'haut':1}},hud=[[.05,99,'gros','7 = 7','cerveau partagé']],fx=[[.05,'boum']],g=.8),
 D('E','Et là,|c’est qui qui *l’a ?',[[0,'deux',.08]],['Explique','S'],R('E'),h={'E':{'haut':1}}),
 D('S','*Quoi ?',[[0,'Sg',.10]],R('E'),R('S'),h={'S':{'las':.3}},g=.55),
 D('E','Le *cerveau.',[[0,'Eg',.12]],['Penche','S'],R('E')),
 P(2.1,[[0,'large'],[1.0,'mid',.10]],['Reflechit','H'],['Reflechit','H'],h={'S':{'bas':.6},'E':{'bas':.6}},hud=[[.2,1.9,'pense','CERVEAU PERDU',0]]),
 *poisson('Je vous le rends *demain.'), fin('CERVEAU PRÊTÉ','Retour prévu : demain')])

ep(12,'loto','Et si on gagnait au loto sans jouer ? 🎰 | Le Canapé #7','Ils ne jouent pas. Donc ils ne perdent pas. Donc ils sont riches.',T,'Toi aussi t’es riche sans le savoir ? 💰',[
 D('E','Et si on gagnait|au *loto ?',[[0,'mid',.10],['w4','Eg',.12]],['Parle','S'],R('T'),h={'E':{'haut':1}},hud=[[0,99,'titre',['ET SI ON GAGNAIT AU LOTO','SANS JOUER ?']]],fx=[['w5','boum']]),
 D('S','On a pas *joué.',[[0,'Sg',.10]],['Hausse','E'],R('S'),h={'S':{'las':.2}}),
 D('E','Donc on a pas *perdu.',[[0,'Eg',.14]],['Un','S'],R('E'),h={'E':{'haut':.9}},fx=[['w4','pop']],g=.55),
 D('S','*Continue.',[[0,'Sg',.14]],['Penche','E'],R('S'),h={'S':{'haut':.7}}),
 D('E','Un ticket, mettons,|c’est *trois euros.',[[0,'E',.06]],['Explique','S'],R('E')),
 D('S','On joue pas,|on gagne *trois euros.',[[0,'S',.08]],['Compte','E'],R('S'),hud=[['50%',99,'compteur','GAINS','3 €','#58c46a',1]],fx=[['50%','gling']]),
 D('E','Et si on joue pas|*mille fois ?',[[0,'Eg',.14]],['Penche','S'],R('E'),h={'E':{'haut':1.1}},hud=[[0,99,'compteur','GAINS','3 €','#58c46a',0]]),
 D('S','*Trois mille euros.',[[0,'Sg',.14,['w0']]],['Parle','E'],R('S'),h={'S':{'haut':.9}},hud=[[.05,99,'compteur','GAINS','3000 €','#58c46a',1]],fx=[[.05,'gling']],g=.35),
 D('E','Frérot…|on est *riches.',[[0,'deux',.10]],['Hausse','S'],R('E'),h={'E':{'sourire':1}},hud=[[0,99,'compteur','GAINS','3000 €','#58c46a',0]],fx=[['w3','boum']]),
 D('S','On s’achète *quoi ?',[[0,'S',.06]],['Parle','E'],R('S'),h={'S':{'sourire':.7}}),
 D('E','*Rien.|Ça rapporte.',[[0,'Eg',.14]],['Explique','S'],R('E'),fx=[['w0','pop']],g=.4),
 D('S','T’es un *génie.',[[0,'Sg',.12]],['Parle','E'],R('S'),h={'S':{'sourire':.8,'haut':.6}},fx=[['w2','gling']]),
 *poisson('Moi, j’avais les bons *numéros.'), fin('SOLDE RÉEL','4,12 €')])

ep(13,'douche','Et si les bonnes idées venaient que sous la douche ? 🚿 | Le Canapé #9','Ça expliquerait beaucoup de choses sur Sofiane.',T,'Ta meilleure idée sous la douche, c’était quoi ? 🚿',[
 D('E','Et si les bonnes idées|venaient que sous la *douche ?',[[0,'profil',.10],['w5','Eg',.12]],['Parle','S'],R('T'),h={'E':{'haut':1}},hud=[[0,99,'titre',['ET SI LES IDÉES VENAIENT','QUE SOUS LA DOUCHE ?']]],fx=[['w9','boum']]),
 D('S','C’est *prouvé.',[[0,'Sg',.10]],['Explique','E'],R('S'),h={'S':{'sourire':.3}}),
 D('E','T’en as eu une *quand,|toi ?',[[0,'Eg',.14]],['Penche','S'],R('E'),h={'E':{'haut':.9}},fx=[['w4','boum']],g=.9),
 D('S','En *juin.',[[0,'Sg',.14]],R('T'),R('S'),h={'S':{'las':.2,'haut':.4}},fx=[['w1','faux']],g=.55),
 D('E','Et c’était *quoi ?',[[0,'E',.06]],['Parle','S'],R('E')),
 D('S','Prendre un *bain.',[[0,'S',.06]],['Un','E'],R('S'),h={'S':{'sourire':.4}}),
 D('E','On a pas de *baignoire.',[[0,'Eg',.12]],['Hausse','S'],R('E')),
 D('S','Donc c’était|une *mauvaise idée.',[[0,'Sg',.12]],['Hausse','E'],R('S')),
 D('E','Retourne *vérifier.',[[0,'deux',.08]],['Pointe','S'],R('E'),h={'E':{'bas':.7}},fx=[['w1','pop']]),
 D('S','J’attends|*l’inspiration.',[[0,'S',.06]],['Soupir','T'],R('S')),
 D('E','Moi, j’essaie de pas|trop *inspirer.',[[0,'Eg',.16,['w5']]],['Facepalm','T'],R('E'),fx=[['w5','boum']],g=.4),
 *poisson('Moi, je vis *dedans.|Et j’ai plein d’idées.'), fin('DOUCHE : 0','Idées : 0')])

ep(14,'salade','Et si une salade annulait une pizza ? 🥗 | Le Canapé #11','Lendemain de fêtes. Sofiane a trouvé une formule mathématique.',T,'T’es plutôt salade ou « y a de la tomate dessus » ? 🍕',[
 D('E','Et si une *salade,|ça annulait une *pizza ?',[[0,'pizza',.10],['w4','Eg',.12]],['Parle','S'],R('B'),h={'E':{'haut':1}},hud=[[0,99,'titre',['ET SI UNE SALADE','ANNULAIT UNE PIZZA ?']]],fx=[['w7','boum']]),
 D('S','Évidemment.|C’est des *maths.',[[0,'Sg',.10]],['Un','E'],R('S'),h={'S':{'sourire':.3}}),
 D('E','Donc *deux pizzas…',[[0,'Eg',.12]],['Compte','S'],R('E')),
 D('S','Alors *deux salades.',[[0,'S',.06]],['Compte','E'],R('S')),
 D('E','Et *zéro pizza ?',[[0,'Eg',.12]],['Penche','S'],R('E'),h={'E':{'haut':1}}),
 D('S','T’es *malade ?',[[0,'Sg',.12]],R('E'),R('S'),h={'S':{'bas':.9}},fx=[['w1','boum']]),
 D('E','Et sur la pizza,|y a de la *tomate.',[[0,'E',.06]],['Explique','S'],R('E'),h={'E':{'haut':.8}},g=.5),
 D('S','Donc c’est une *salade.',[[0,'Sg',.16]],['Penche','E'],R('S'),h={'S':{'haut':.9}},hud=[[.1,99,'duo','CALCUL OFFICIEL',['Pizza','+ 1'],['Tomate dessus','– 1','#58c46a']]],fx=[[.1,'whoosh'],['w3','boum']],g=.3),
 D('E','Ça s’annule|*tout *seul !',[[0,'deux',.10]],['Hausse','S'],R('E'),h={'E':{'sourire':1}},fx=[['w2','gling']]),
 D('S','Donc t’as *rien mangé.',[[0,'S',.06]],['Explique','E'],R('S')),
 D('E','C’est pour ça|que j’ai encore *faim.',[[0,'Eg',.12]],['Parle','S'],R('E')),
 D('S','*Reprends-en.',[[0,'pizza',.12]],['Parle','B'],R('B'),fx=[[0,'whoosh']]),
 *poisson('Le *thon,|c’était mon cousin.'), fin('PIZZA AU THON','Le poisson ne vous parle plus')])

ep(15,'telephone','Et si ton téléphone perdu répondait ? 📱 | Le Canapé #13','Enzo a perdu son téléphone. Sofiane a une solution. Presque.',T,'Tu l’as déjà cherché avec la lampe de ton téléphone ? 😅',[
 D('E','Et si j’avais perdu|mon *téléphone ?',[[0,'E',.10,['w5']]],['Explique','S'],R('T'),h={'E':{'haut':1}},hud=[[0,99,'titre',['ET SI TON TÉLÉPHONE PERDU','TE RÉPONDAIT ?']]],fx=[['w5','boum']]),
 D('S','Bah, *appelle-le.',[[0,'Sg',.10]],['Hausse','E'],R('S'),h={'S':{'las':.2}}),
 D('E','Avec *quoi ?',[[0,'Eg',.12]],['Parle','S'],R('E')),
 D('S','Avec ton *téléphone.',[[0,'S',.06]],['Parle','E'],R('S'),fx=[['w2','boum']],g=.6),
 P(1.3,[[0,'large',.05]],R('T'),['Reflechit','S'],h={'E':{'bas':.7}}),
 D('E','Et s’il répond *pas ?',[[0,'Eg',.14]],['Penche','S'],R('E'),h={'E':{'haut':1}}),
 D('S','C’est qu’il est *occupé.',[[0,'Sg',.10]],['Explique','E'],R('S')),
 D('E','Avec *qui ?',[[0,'E',.06]],R('S'),R('E'),h={'E':{'bas':.8}}),
 D('S','Avec *toi.|Tu l’appelles.',[[0,'profil',.10]],['Penche','E'],R('S'),fx=[['w1','pop']],g=.5),
 D('E','Je vais tomber sur *moi ?',[[0,'Eg',.16]],['Parle','S'],R('E'),h={'E':{'haut':1.2}}),
 D('S','Dis-toi *bonjour.',[[0,'S',.06]],['Un','E'],R('S'),h={'S':{'sourire':.4}}),
 D('E','Je décroche *jamais.',[[0,'Eg',.12]],['Soupir','T'],R('E'),fx=[['w2','faux']]),
 D('S','Laisse un *message.',[[0,'Sg',.10]],['Hausse','E'],R('S')),
 D('E','Je les écoute *jamais.',[[0,'deux',.08]],['Hausse','S'],R('E'),fx=[['w3','boum']]),
 *poisson('Il est dans mon *bocal.'), fin('TÉLÉPHONE RETROUVÉ','Batterie : mouillée')])

# ---- troisième lot : du 5 au 8 janvier
ep(16,'boulet','Et si c’était toi, le boulet du groupe ? 👀 | Le Canapé #16','Un boulet se cache dans ce salon. L’enquête dure vingt secondes.',T,'Tague le boulet de ton groupe. S’il demande pourquoi, c’est lui 👀',[
 D('E','Et si c’était moi,|le *boulet du groupe ?',[],['Parle','S'],R('T'),h={'E':{'haut':1}},hud=[[0,99,'titre',['ET SI C’ÉTAIT TOI,','LE BOULET DU GROUPE ?']]]),
 D('S','On est *deux.',[[0,'Sg',.10]],['Hausse','E'],R('S'),h={'S':{'las':.2}}),
 D('E','Donc une chance|sur *deux.',[[0,'Eg',.12]],['Compte','S'],R('E'),hud=[[0,99,'compteur','SUSPECTS','2',None,1]],fx=[[0,'pop']]),
 D('S','Moi, j’ai aucun *doute.',[[0,'S',.08]],['Parle','E'],R('S'),h={'S':{'sourire':.5}},hud=[[0,99,'compteur','SUSPECTS','2',None,0]]),
 D('E','Un boulet,|c’est *quoi ?',[[0,'Eg',.12]],['Penche','S'],R('E'),h={'E':{'bas':.7}}),
 D('S','Quelqu’un qui sait *pas|que c’est *lui.',[[0,'Sg',.10]],['Explique','E'],R('S')),
 D('E','Ah bah moi,|je *sais !',[[0,'E',.10,['w4']]],['Hausse','S'],R('E'),h={'E':{'haut':1.2,'sourire':.6}},fx=[['w4','gling']]),
 D('S','Donc c’est pas *toi.',[[0,'S',.06]],['Un','E'],R('S'),hud=[[.1,99,'compteur','SUSPECTS','1','#ff5a45',1]],fx=[[.1,'pop']]),
 D('E','Donc c’est *toi.',[[0,'Eg',.12,['w2']]],['Penche','S'],R('E'),h={'E':{'bas':.6}},hud=[[0,99,'compteur','SUSPECTS','1','#ff5a45',0]],fx=[['w2','boum']]),
 P(1.2,[[0,'Sg',.10]],['Reflechit','T'],R('S'),h={'S':{'haut':.9}},fx=[[.3,'tic'],[.6,'tic'],[.9,'tic']]),
 D('S','Je le *savais.',[[0,'Sg',.06]],['Parle','E'],R('S'),h={'S':{'las':.15}}),
 D('E','Donc c’est pas toi|non *plus.',[[0,'E',.08]],['Explique','S'],R('E'),hud=[['50%',99,'compteur','SUSPECTS','0','#58c46a',1]],fx=[['50%','pop']]),
 D('S','Alors c’est *qui ?',[[0,'deux',.08]],['Hausse','E'],R('S'),h={'E':{'haut':.8}}),
 D('E','Quelqu’un qui le|sait *pas.',[[0,'Eg',.14]],['Reflechit','F'],R('F'),h={'E':{'bas':.8}},fx=[[0,'whoosh']],g=.7),
 *poisson('De quoi vous *parlez ?'), fin('BOULET TROUVÉ','Il est au courant de rien')])

ep(17,'reve','Et si ton réveil sonnait dans ton rêve ? ⏰ | Le Canapé #17','Enzo bosse même quand il dort. Et c’est pas payé.',T,'T’as déjà rêvé que t’étais au boulot ? 😭',[
 D('E','Et si le réveil sonne|dans mon *rêve ?',[],['Parle','S'],R('T'),h={'E':{'haut':1}},hud=[[0,99,'titre',['ET SI TON RÉVEIL SONNAIT','DANS TON RÊVE ?']]]),
 D('S','Tu te lèves|dans ton *rêve.',[[0,'Sg',.10]],['Hausse','E'],R('S'),h={'S':{'las':.2}}),
 D('E','Et je vais au *boulot ?',[[0,'Eg',.12]],['Parle','S'],R('E'),h={'E':{'haut':.8}}),
 D('S','Dans ton *rêve.',[[0,'S',.06]],['Parle','E'],R('S')),
 D('E','Et je suis *payé ?',[[0,'Eg',.14]],['Penche','S'],R('E'),h={'E':{'haut':1.1,'sourire':.6}}),
 D('S','Dans *tes *rêves.',[[0,'Sg',.12,['w1']]],['Un','E'],R('S'),h={'S':{'sourire':.4}},hud=[['w1',99,'gros','0 €','salaire de nuit']],fx=[['w1','boum']],g=.55),
 D('E','Donc j’ai bossé|toute la *nuit ?',[[0,'E',.08]],['Explique','S'],R('E'),h={'E':{'bas':.7}}),
 D('S','Et t’arrives *crevé|au vrai *boulot.',[[0,'S',.08]],['Explique','E'],R('S')),
 D('E','Deux boulots,|un seul *salaire ?',[[0,'Eg',.12]],['Compte','S'],R('E'),h={'E':{'haut':1}},fx=[['w4','pop']]),
 D('S','*Zéro.|T’as pas de *boulot.',[[0,'Sg',.12,['w0']]],['Parle','E'],R('S'),h={'S':{'las':.2}},fx=[['w0','boum']],g=.35),
 P(1.2,[[0,'Eg',.12]],R('E'),['Reflechit','T'],h={'E':{'haut':1.1}},fx=[[.3,'tic'],[.6,'tic'],[.9,'tic']]),
 D('E','Donc je peux|me *rendormir ?',[[0,'E',.06]],['Parle','S'],R('E'),h={'E':{'sourire':.8}}),
 D('S','Tu l’as bien *mérité.',[[0,'deux',.08]],['Hausse','E'],R('S'),h={'S':{'sourire':.5}},fx=[['w3','gling']]),
 *poisson('Moi, dans mon rêve,|j’ai des *jambes.'), fin('JOURNÉE TERMINÉE','Salaire : 0 €')])

ep(18,'chargeur','Et si ce chargeur, c’était le tien ? 🔌 | Le Canapé #18','Un chargeur, deux propriétaires, aucune preuve.',T,'Combien de chargeurs on t’a « empruntés » cette année ? 🔌',[
 D('E','Et si ce chargeur,|c’était le *mien ?',[],['Parle','S'],R('T'),h={'E':{'bas':.6}},hud=[[0,99,'titre',['ET SI CE CHARGEUR','C’ÉTAIT LE TIEN ?']]]),
 D('S','*Prouve-le.',[[0,'Sg',.10]],['Parle','E'],R('S'),h={'S':{'las':.2}}),
 D('E','Y a une *étiquette.',[[0,'Eg',.12]],['Pointe','S'],R('E')),
 D('S','C’est écrit *fragile.',[[0,'S',.08]],['Penche','E'],R('S'),h={'S':{'bas':.6}}),
 D('E','Bah c’est *moi.',[[0,'Eg',.12,['w2']]],['Hausse','S'],R('E'),h={'E':{'haut':1}},fx=[['w2','boum']],g=.5),
 D('S','Je l’ai depuis|*deux ans.',[[0,'Sg',.10]],['Compte','E'],R('S')),
 D('E','Je le cherche depuis|*deux ans !',[[0,'Eg',.16,['w4']]],['Explique','S'],R('E'),h={'E':{'haut':1.2}},fx=[['w4','boum']]),
 P(1.0,[[0,'large',.05]],R('T'),R('S'),h={'S':{'haut':.7},'E':{'bas':.8}},fx=[[.5,'tic']]),
 D('S','Bon. On *partage.',[[0,'S',.06]],['Hausse','E'],R('S'),h={'S':{'sourire':.4}}),
 D('E','Comment on partage|un *chargeur ?',[[0,'E',.08]],['Parle','S'],R('E')),
 D('S','Toi le *câble,|moi la *prise.',[[0,'Sg',.10]],['Un','E'],R('S'),hud=[[.1,99,'duo','ACCORD DE PAIX',['Enzo','LE CÂBLE','#7cc8ff'],['Sofiane','LA PRISE','#ffc93c']]],fx=[[.1,'whoosh']],g=.55),
 D('E','Ça charge *plus.',[[0,'Eg',.12]],['Soupir','S'],R('E'),hud=[[0,99,'compteur','BATTERIE','2 %','#ff5a45',1]],fx=[[0,'bip']]),
 D('S','C’est ça, la *justice.',[[0,'deux',.08]],['Explique','E'],R('S'),h={'S':{'sourire':.6}},hud=[[0,99,'compteur','BATTERIE','1 %','#ff5a45',1]],fx=[[0,'bip'],['w3','gling']]),
 *poisson('Il est à *moi,|le chargeur.'), fin('IL EST AU POISSON','Posez pas de questions')])

ep(19,'voisin','Et si le voisin entendait tout ? 👂 | Le Canapé #19','Le voisin entend tout. Le problème, c’est qu’il y a rien à entendre.',T,'Et toi, t’entends quoi chez ton voisin ? 👂',[
 D('E','Et si le voisin|entendait *tout ?',[],['Penche','S'],R('T'),h={'E':{'haut':1}},hud=[[0,99,'titre',['ET SI LE VOISIN','ENTENDAIT TOUT ?']]]),
 D('S','On fait *rien.',[[0,'Sg',.10]],['Hausse','E'],R('S'),h={'S':{'las':.2}}),
 D('E','Et s’il entend|qu’on fait *rien ?',[[0,'Eg',.12,['w5']]],['Parle','S'],R('E'),h={'E':{'haut':1.1}},fx=[['w5','boum']]),
 D('S','Il doit être *inquiet.',[[0,'S',.08]],['Reflechit','E'],R('S'),h={'S':{'haut':.7}}),
 D('E','Faut faire du *bruit.',[[0,'E',.08]],['Explique','S'],R('E'),h={'E':{'bas':.6}}),
 D('S','Quel genre de *bruit ?',[[0,'Sg',.10]],['Parle','E'],R('S')),
 D('E','Des gens qui *travaillent.',[[0,'Eg',.14]],['Penche','S'],R('E'),h={'E':{'haut':.8}},g=.3),
 D('S','Je connais *pas.',[[0,'S',.06]],['Hausse','E'],R('S'),h={'S':{'las':.15}},fx=[['w2','faux']],g=.35),
 D('E','Moi non *plus.',[[0,'deux',.08]],['Hausse','S'],R('E')),
 D('E','Fais le *clavier.',[[0,'Eg',.10]],['Un','S'],R('E')),
 P(1.7,[[0,'large',.10]],['Compte','B'],['Compte','B'],h={'S':{'bas':.9},'E':{'bas':.9}},hud=[[0,99,'compteur','TRAVAIL','2 s','#58c46a',1]],fx=[[.1+.11*k,'tic'] for k in range(14)]),
 D('S','Je suis *épuisé.',[[0,'Sg',.10]],['Soupir','T'],R('S'),h={'S':{'las':.3}}),
 D('E','Il va croire|qu’on *bosse.',[[0,'E',.10]],['Reflechit','S'],R('E'),h={'E':{'haut':1}}),
 D('S','Faut *déménager.',[[0,'Sg',.14,['w1']]],['Penche','E'],R('S'),h={'S':{'haut':.9}},fx=[['w1','boum']],g=.45),
 *poisson('Y a pas de *voisin.'), fin('TEMPS DE TRAVAIL','2 secondes, record 2027')])

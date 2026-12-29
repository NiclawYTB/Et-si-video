"""Lot 4b, numéros provisoires 28 à 35 : quatre épisodes de janvier (28 à 31), quatre questions de logique (32 à 35).
Dates vérifiées le 29/12/2026 : soldes d'hiver du 6 janvier 8 h au 9 février 2027 (economie.gouv.fr), Épiphanie fêtée le dimanche 3 janvier 2027."""
from dsl import *
J=lambda *t:['#shorts','#humour',*t,'#etsi','#animation']
C=lambda lab,v,neuf=0,c=None:[0,99,'compteur',lab,v,c,neuf]

ep(28,'feve','Et si personne avait la fève ? 👑 | Le Canapé #28','Pas de fève, pas de roi. Pas de roi, pas de vaisselle.',J('#galette'),'T’as déjà caché la fève pour pas racheter la galette ? 👑',[
 D('E','Et si personne avait|la *fève ?',[],['Parle','S'],R('T'),h={'E':{'haut':1}},hud=[[0,99,'titre',['ET SI PERSONNE AVAIT','LA FÈVE ?']]]),
 D('S','Bah y a pas de *roi.',[[0,'Sg',.10]],['Hausse','E'],R('S'),h={'S':{'las':.2}}),
 D('E','C’est qui qui *commande ?',[[0,'Eg',.12]],['Penche','S'],R('E'),h={'E':{'haut':1}}),
 D('S','*Personne.',[[0,'S',.06]],['Parle','E'],R('S'),h={'S':{'las':.15}}),
 D('E','Et qui sort la *poubelle ?',[[0,'E',.08]],['Explique','S'],R('E'),h={'E':{'bas':.5}}),
 D('S','T’as vu un *roi ?',[[0,'Sg',.12]],['Penche','E'],R('S'),h={'S':{'haut':.7}},fx=[['w3','boum']]),
 D('E','*Non.',[[0,'Eg',.08]],R('S'),R('E')),
 D('S','Alors *personne.',[[0,'profil',.10]],['Un','E'],R('S')),
 D('E','Et le *loyer ?',[[0,'Eg',.14]],['Parle','S'],R('E'),h={'E':{'haut':1.1}}),
 D('S','T’as vu un *roi ?',[[0,'Sg',.16]],['Hausse','E'],R('S'),h={'S':{'sourire':.6}},fx=[['w3','boum']],essai=1),
 P(.9,[[0,'Eg',.14]],R('E'),R('T'),h={'E':{'haut':1.1,'sourire':.5}},fx=[[.3,'tic'],[.6,'tic']]),
 D('E','Frérot…|on est *libres !',[[0,'deux',.10]],['Hausse','S'],R('E'),h={'E':{'sourire':1},'S':{'sourire':.6}},fx=[['w3','gling']]),
 D('S','Ni roi,|ni *vaisselle !',[[0,'large',.08]],['Un','T'],R('S'),h={'S':{'sourire':.8},'E':{'sourire':1}},hud=[[.05,99,'gros','NI ROI','NI VAISSELLE']],fx=[[.05,'boum']]),
 D('E','Ni *chaussettes !',[[0,'E',.10]],['Explique','T'],R('E'),h={'E':{'sourire':1,'haut':.6}},g=.3),
 *poisson('À *genoux.'), fin('VIVE LE ROI','La fève était dans le bocal')],ouv=('P','w3','deux','w5'))

ep(29,'resolutions','Et si j’abandonnais mes résolutions ? 🏃 | Le Canapé #29','Abandonner, c’est sérieux. Il faut un programme.',J('#resolutions'),'C’est laquelle, la résolution que t’as déjà abandonnée ? 👇',[
 D('E','Et si j’abandonnais|mes *résolutions ?',[],['Parle','S'],R('T'),h={'E':{'haut':1}},hud=[[0,99,'titre',['ET SI J’ABANDONNAIS','MES RÉSOLUTIONS ?']]]),
 D('S','Toutes d’un *coup ?',[[0,'Sg',.12]],['Penche','E'],R('S'),h={'S':{'haut':1}}),
 D('E','Bah *ouais.',[[0,'Eg',.08]],['Hausse','S'],R('E')),
 D('S','T’es fou ?|Tu vas te *blesser.',[[0,'S',.08]],['Explique','E'],R('S'),h={'S':{'bas':.6}},fx=[['w5','boum']]),
 D('E','On fait *comment ?',[[0,'E',.08]],['Parle','S'],R('E'),h={'E':{'haut':.8}}),
 D('S','Une par *mois.',[[0,'Sg',.10]],['Un','E'],R('S')),
 D('E','J’en ai *douze.',[[0,'Eg',.12]],['Compte','S'],R('E'),h={'E':{'bas':.4}}),
 D('S','Ça tombe *bien.',[[0,'S',.06]],['Hausse','E'],R('S'),h={'S':{'sourire':.4}},fx=[['w2','pop']]),
 D('E','En janvier,|j’arrête le *sport.',[[0,'mid',.10]],['Compte','S'],R('E'),h={'E':{'haut':.7}},hud=[['50%',99,'compteur','JANVIER','SPORT',None,1]],fx=[['50%','tampon']]),
 D('S','T’avais *commencé ?',[[0,'Sg',.10]],['Penche','E'],R('S'),h={'S':{'haut':.6}}),
 D('E','*Non.',[[0,'Eg',.10]],R('S'),R('E'),g=.3),
 D('S','T’es déjà en *avance !',[[0,'deux',.10]],['Hausse','E'],R('S'),h={'S':{'sourire':.9},'E':{'haut':.8,'sourire':.6}},fx=[['w3','gling']]),
 D('E','En février,|j’arrête de me *lever.',[[0,'E',.10]],['Compte','S'],R('E'),h={'E':{'sourire':.7}},hud=[[.1,99,'duo','PROGRAMME 2027',['Janvier','SPORT','#58c46a'],['Février','SE LEVER']]],fx=[[.1,'whoosh'],['w5','tampon']]),
 D('S','Quelle *discipline.',[[0,'Sg',.14]],['Parle','E'],R('S'),h={'S':{'sourire':.6,'haut':.6}},g=.35),
 *poisson('J’avais promis|de plus leur *parler.'), fin('RÉSOLUTION RATÉE','Le poisson a craqué')],ouv=('F','w3','mid','w4'))

ep(30,'soldes','Deux pulls à moins 50, c’est gratuit ? 🛍️ | Le Canapé #30','Les soldes, c’est des maths. Enfin, celles de Sofiane.',J('#soldes'),'Ton pire achat « parce que c’était en solde », c’est quoi ? 🛍️',[
 D('E','Deux pulls à moins *50,|c’est *gratuit ?',[],['Compte','S'],R('T'),dit="Deux pulls à moins cinquante, c'est gratuit ?",h={'E':{'haut':1}},hud=[[0,99,'titre',['DEUX PULLS À – 50 %','C’EST GRATUIT ?']]]),
 D('S','Cinquante et cinquante,|ça fait *cent.',[[0,'Sg',.10]],['Explique','E'],R('S'),h={'S':{'las':.2}},hud=[['w4',99,'compteur','RÉDUCTION','– 100 %',None,1]],fx=[['w4','pop']]),
 D('E','Et si j’en prends *trois ?',[[0,'Eg',.12]],['Penche','S'],R('E'),h={'E':{'haut':1}},hud=[C('RÉDUCTION','– 100 %')]),
 D('S','Là, ils te *payent.',[[0,'S',.08]],['Un','E'],R('S'),h={'S':{'sourire':.4}},hud=[C('RÉDUCTION','– 150 %',1)],fx=[[0,'gling']]),
 D('E','Et *dix ?',[[0,'Eg',.14]],['Parle','S'],R('E'),h={'E':{'haut':1.2}},hud=[C('RÉDUCTION','– 150 %')]),
 D('S','Le magasin est à *toi.',[[0,'Sg',.14,['w4']]],['Hausse','E'],R('S'),h={'S':{'haut':.6}},hud=[C('RÉDUCTION','– 500 %',1,'#ff5a45')],fx=[[0,'pop'],['w4','boum']]),
 P(1.0,[[0,'Eg',.16]],R('E'),['Reflechit','H'],h={'E':{'haut':1,'sourire':.8}},fx=[[.3,'tic'],[.6,'tic']]),
 D('E','J’ai un *magasin !',[[0,'large',.08]],['Explique','T'],R('E'),h={'E':{'sourire':1}},fx=[['w2','gling']],g=.3),
 D('S','Bonjour.|C’est pour dix *pulls.',[[0,'Sg',.12]],['Penche','E'],R('S'),h={'S':{'haut':.6}},g=.55),
 D('E','Bon.|Voilà les *clés.',[[0,'deux',.08]],['Penche','S'],['Repos','E'],h={'E':{'las':.3},'S':{'sourire':.7}},fx=[['w3','boum']]),
 D('S','*Merci.',[[0,'S',.06]],['Hausse','E'],R('S'),h={'S':{'sourire':.8}}),
 D('E','C’est dur,|le *commerce.',[[0,'E',.10]],['Soupir','T'],R('E'),h={'E':{'las':.4}},g=.3),
 *poisson('Deux colocs,|c’est *gratuit ?'), fin('COLOCS SOLDÉS','Ni repris, ni échangés')],ouv=('P','50%','deux','w6'))

ep(31,'froid','Et si on faisait sortir le froid ? 🥶 | Le Canapé #31','Il fait froid dedans. Sofiane a ouvert, pour qu’il sorte.',J('#hiver'),'Chez toi, c’est qui qui ouvre la fenêtre en plein hiver ? 🥶',[
 D('E','Et si on faisait *sortir|le froid ?',[],['Parle','S'],R('T'),h={'E':{'haut':1}},hud=[[0,99,'titre',['ET SI ON FAISAIT','SORTIR LE FROID ?']]]),
 D('S','C’est fait.|J’ai *ouvert.',[[0,'Sg',.10]],['Hausse','E'],R('S'),h={'S':{'las':.2}},hud=[C('SALON','14 °C',1)],fx=[[0,'pop']]),
 D('E','Et il *sort ?',[[0,'Eg',.12]],['Penche','S'],R('E'),h={'E':{'haut':1}},hud=[C('SALON','14 °C')]),
 D('S','Tu le sens *passer, non ?',[[0,'S',.08]],['Explique','E'],R('S'),hud=[C('SALON','9 °C',1)],fx=[[0,'bip']]),
 D('E','Y en a *beaucoup.',[[0,'E',.08]],['Soupir','S'],R('E'),h={'E':{'las':.2}},hud=[C('SALON','9 °C')]),
 D('S','C’est une grande *famille.',[[0,'Sg',.10]],['Parle','E'],R('S'),h={'S':{'sourire':.4}},hud=[C('SALON','5 °C',1)],fx=[[0,'bip']]),
 D('E','Frérot,|y en a qui *rentre !',[[0,'Eg',.14]],['Hausse','S'],R('E'),h={'E':{'haut':1.2}},hud=[C('SALON','5 °C')],fx=[['w5','boum']]),
 D('S','Il a oublié|son *manteau.',[[0,'profil',.10]],['Penche','E'],R('S'),hud=[C('SALON','2 °C',1)],fx=[[0,'bip']],g=.5),
 P(1.0,[[0,'large',.04]],R('T'),['Reflechit','H'],h={'E':{'bas':.6}},hud=[C('SALON','2 °C')],fx=[[.3,'tic'],[.6,'tic']]),
 D('E','Le froid a *froid ?',[[0,'Eg',.14]],['Parle','S'],R('E'),h={'E':{'bas':.8}},hud=[C('SALON','2 °C')]),
 D('S','T’as vu le temps *dehors ?',[[0,'Sg',.12]],['Hausse','E'],R('S'),h={'S':{'haut':.7}},hud=[C('SALON','0 °C',1,'#7cc8ff')],fx=[[0,'bip'],['w4','boum']]),
 D('E','Le pauvre.|Qu’il *reste.',[[0,'E',.10]],['Soupir','T'],R('E'),h={'E':{'haut':.6}},hud=[C('SALON','0 °C',0,'#7cc8ff')]),
 D('S','T’as trop bon *cœur.',[[0,'deux',.08]],['Parle','E'],R('S'),h={'S':{'sourire':.6}},hud=[C('SALON','– 3 °C',1,'#7cc8ff')],fx=[[0,'bip'],['w3','gling']],g=.3),
 *poisson('Quelqu’un a|des *patins ?'), fin('BOCAL GELÉ','La patinoire est ouverte')],ouv=('F','w4','large','w4'))

ep(32,'trois-secondes','Un poisson, ça oublie tout en 3 secondes ? 🐟 | Le Canapé #32','Enzo confie un secret au poisson. Sofiane est assis juste à côté.',T,'Raconte ton secret au poisson. Il répétera rien. Promis 🐟',[
 D('E','Un poisson, ça oublie tout|en trois *secondes ?',[],['Parle','S'],R('T'),h={'E':{'haut':1}},hud=[[0,99,'titre',['UN POISSON OUBLIE TOUT','EN 3 SECONDES ?']]]),
 D('S','Trois, les bons *jours.',[[0,'Sg',.10]],['Hausse','E'],R('S'),h={'S':{'las':.2}}),
 D('E','Donc on peut|tout lui *dire ?',[[0,'E',.08]],['Pointe','S'],R('E'),h={'E':{'haut':.9}}),
 D('S','Vas-y, *teste.',[[0,'S',.06]],['Parle','E'],R('F')),
 D('E','J’ai cassé la manette|de *Sofiane.',[[0,'mid',.10],['w5','Sg',.14]],['Penche','F'],R('F'),h={'S':{'haut':1.1}},fx=[['w5','boum']],g=.35),
 D('S','T’as cassé *MA manette ?',[[0,'S',.10]],['Penche','E'],R('S'),h={'S':{'bas':1.1}}),
 D('E','Attends.|Trois *secondes.',[[0,'Eg',.12]],['Un','S'],R('E'),h={'E':{'haut':.6}},g=.1),
 P(1.4,[[0,'deux',.10]],R('E'),R('S'),h={'S':{'bas':1.1}},hud=[[0,.7,'compteur','SOFIANE','3',None,1],[.7,.7,'compteur','SOFIANE','2',None,1]],fx=[[0,'bip'],[.7,'bip']]),
 P(.9,[[0,'Sg',.12]],R('T'),R('S'),h={'S':{'haut':.6}},hud=[[0,99,'compteur','SOFIANE','1','#58c46a',1]],fx=[[0,'bip'],[.6,'ding']]),
 D('S','On parlait de *quoi ?',[[0,'Sg',.08]],['Parle','E'],R('S'),h={'S':{'haut':.5}}),
 D('E','Je sais *plus.',[[0,'Eg',.12]],['Hausse','S'],R('E'),h={'E':{'haut':.8}},fx=[['w2','faux']]),
 D('S','Qui a cassé|ma *manette ?',[[0,'large',.10]],['Penche','B'],R('B'),h={'S':{'bas':1}}),
 D('E','Sûrement un *lâche.',[[0,'E',.12]],['Explique','S'],R('E'),h={'E':{'bas':.9}},g=.3),
 *poisson('C’est Enzo.|Comme *hier.'), fin('TROIS SECONDES','C’était la mémoire de Sofiane')],ouv=('P','w3','large','w7'))

ep(33,'chaussette','Une chaussette perdue, elle va où ? 🧦 | Le Canapé #33','Elle est pas perdue. Elle est partie.',T,'T’as combien de chaussettes célibataires, toi ? 🧦',[
 D('E','Une chaussette perdue,|elle va *où ?',[],['Parle','S'],R('T'),h={'E':{'haut':1}},hud=[[0,99,'titre',['UNE CHAUSSETTE PERDUE','ELLE VA OÙ ?']]]),
 D('S','Loin.|Elle t’a *quitté.',[[0,'Sg',.12]],['Parle','E'],R('S'),h={'S':{'las':.2}},fx=[['w3','boum']]),
 D('E','Mais *pourquoi ?',[[0,'Eg',.12]],['Hausse','S'],R('E'),h={'E':{'haut':1.2}}),
 D('S','Tu vivrais avec|ton *pied, toi ?',[[0,'S',.08]],['Penche','E'],R('S'),h={'S':{'haut':.5}},g=.35),
 D('E','*Non.',[[0,'Eg',.10]],R('B'),R('E'),h={'E':{'bas':.6}},g=.3),
 D('E','Et celle qui *reste ?',[[0,'deux',.08]],['Parle','S'],R('E')),
 D('S','Elle a refait sa *vie.',[[0,'Sg',.10]],['Hausse','E'],R('S'),h={'S':{'sourire':.4}}),
 D('E','Avec *qui ?',[[0,'E',.08]],['Penche','S'],R('E'),h={'E':{'haut':1}}),
 D('S','Une à *rayures.',[[0,'mid',.10]],['Un','B'],R('B'),fx=[['w2','pop']]),
 D('E','Elles vont pas|*ensemble.',[[0,'Eg',.12]],['Explique','B'],R('E'),h={'E':{'bas':.6}}),
 D('S','C’est une famille|*recomposée.',[[0,'Sg',.14]],['Parle','E'],R('S'),h={'S':{'bas':.4}},hud=[[.1,99,'duo','LES PIEDS DE SOFIANE',['Gauche','BLEUE','#7cc8ff'],['Droite','À RAYURES']]],fx=[[.1,'whoosh'],['w3','boum']],g=.5),
 P(.9,[[0,'large',.04]],R('B'),R('B'),h={'E':{'haut':.5}},fx=[[.4,'tic']]),
 D('E','Et si la première *revient ?',[[0,'E',.10]],['Reflechit','S'],R('E'),h={'E':{'haut':1}}),
 D('S','J’ai que *deux pieds.',[[0,'Sg',.12]],['Compte','E'],R('S'),h={'S':{'las':.2}},fx=[['w2','boum']],g=.35),
 *poisson('Elle m’a dit|de rien *dire.'), fin('CHAUSSETTE EN FUITE','Elle va très bien')],ouv=('F','w3','deux','w5'))

ep(34,'ascenseur','Un ascenseur, il dort à quel étage ? 😴 | Le Canapé #34','Un ascenseur, ça se respecte. Surtout la nuit.',T,'T’appuies une fois ou dix fois sur le bouton, toi ? 👇',[
 D('E','Un ascenseur, il *dort|à quel étage ?',[],['Parle','S'],R('T'),h={'E':{'haut':1}},hud=[[0,99,'titre',['UN ASCENSEUR, IL DORT','À QUEL ÉTAGE ?']]]),
 D('S','Au *sous-sol.',[[0,'Sg',.10]],['Hausse','E'],R('S'),h={'S':{'las':.2}}),
 D('E','Et le petit *ding ?',[[0,'E',.08]],['Un','S'],R('E'),h={'E':{'haut':.9}},fx=[['w3','ding']],g=.35),
 D('S','C’est son *réveil.',[[0,'S',.08]],['Explique','E'],R('S')),
 D('E','Et si j’appuie|la *nuit ?',[[0,'Eg',.12]],['Penche','S'],R('E'),h={'E':{'haut':1}}),
 D('S','Il vient en *pyjama.',[[0,'Sg',.12]],['Parle','E'],R('S'),h={'S':{'bas':.4}},fx=[['w3','boum']]),
 D('E','Oh, le *pauvre.',[[0,'E',.08]],['Soupir','T'],R('E'),h={'E':{'haut':.8}}),
 D('E','Hier, il a pas *bougé.',[[0,'Eg',.10]],['Parle','S'],R('E'),h={'E':{'bas':.6}}),
 D('S','Il *dormait.',[[0,'S',.06]],['Hausse','E'],R('S')),
 D('E','On est restés dedans|*deux heures !',[[0,'profil',.12]],['Penche','S'],R('E'),h={'E':{'haut':1.1}},hud=[['w4',99,'gros','2 H','DANS L’ASCENSEUR']],fx=[['w4','boum']]),
 D('S','On allait pas|le *secouer.',[[0,'Sg',.10]],['Explique','E'],R('S'),h={'S':{'las':.15}}),
 P(1.0,[[0,'large',.04]],R('T'),R('T'),h={'E':{'sourire':.4},'S':{'sourire':.4}},fx=[[.3,'tic'],[.7,'tic']]),
 D('E','On est des gens *bien.',[[0,'deux',.10]],['Parle','T'],R('T'),h={'E':{'sourire':.9},'S':{'sourire':.7}},fx=[['w4','gling']],g=.3),
 *poisson('C’était le *placard.'), fin('DEUX HEURES','dans le placard à balais')],ouv=('P','w3','mid','w3'))

ep(35,'invite','Un invité, c’est un coloc à partir de quand ? ☕ | Le Canapé #35','Sofiane est venu boire un café. En 2021.',T,'C’est qui, le pote passé en coup de vent et qui est encore là ? ☕',[
 D('E','Un invité, c’est un coloc|à partir de *quand ?',[],['Parle','S'],R('T'),h={'E':{'haut':1}},hud=[[0,99,'titre',['UN INVITÉ, C’EST UN COLOC','À PARTIR DE QUAND ?']]]),
 D('S','Quand il a un *tiroir.',[[0,'Sg',.10]],['Un','E'],R('S'),h={'S':{'las':.2}}),
 D('E','T’en as *un, toi ?',[[0,'Eg',.12]],['Penche','S'],R('E'),h={'E':{'haut':.8}}),
 D('S','J’ai la *commode.',[[0,'S',.08]],['Hausse','E'],R('S'),h={'S':{'sourire':.4}},fx=[['w2','pop']]),
 D('E','T’es arrivé *quand, déjà ?',[[0,'E',.08]],['Reflechit','S'],R('E'),h={'E':{'bas':.6}}),
 D('S','Un mardi.|En *2021.',[[0,'Sg',.12]],['Parle','H'],R('S'),dit='Un mardi. En deux mille vingt et un.',hud=[['50%',99,'gros','2021','UN MARDI']],fx=[['50%','boum']]),
 D('E','Tu venais faire *quoi ?',[[0,'Eg',.12]],['Penche','S'],R('E'),h={'E':{'haut':1}}),
 D('S','Boire un *café.',[[0,'mid',.10]],['Parle','E'],R('S')),
 D('E','Et t’es *resté ?',[[0,'Eg',.14]],['Hausse','S'],R('E'),h={'E':{'haut':1.2}}),
 D('S','Je l’ai pas *fini.',[[0,'S',.08]],['Explique','B'],R('S'),h={'S':{'las':.15}},fx=[['w3','boum']],g=.35),
 P(1.1,[[0,'large',.04]],R('B'),R('B'),h={'E':{'bas':.6}},fx=[[.3,'tic'],[.7,'tic']]),
 D('E','Donc t’es mon *invité.',[[0,'E',.10]],['Explique','S'],R('E'),h={'E':{'haut':.8}}),
 D('S','Et j’attends toujours|le *sucre.',[[0,'Sg',.14]],['Penche','E'],R('S'),h={'S':{'bas':.7}},fx=[['w4','boum']],g=.35),
 *poisson('Et moi,|le *loyer.'), fin('LE PROPRIÉTAIRE','Il attend depuis 2021')],ouv=('F','w4','deux','w8'))

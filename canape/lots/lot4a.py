"""Lot 4a : potes, coloc, couple. « C'est toi ça. » Numéros provisoires 20 à 27.
Depuis canape/ : PYTHONPATH=. python3 lots/lot4a.py"""
from dsl import *
def chute(x,avant=.75,S=None,E=None,fx=None,**k):
    """le poisson, avec l'humeur des deux colocs penchés sur lui"""
    l=poisson(x,avant,**k); l[0]['h']={'S':S or {'haut':.8},'E':E or {'haut':1}}
    if fx: l[0]['fx']=fx
    return l
TIC=[[.3,'tic'],[.6,'tic'],[.9,'tic']]

ep(20,'comme-tu-veux','Et si « comme tu veux », ça voulait dire non ? 🍝 | Le Canapé #20','Enzo demande ce qu’on mange. Sofiane dit « comme tu veux ». C’était un piège.',T,'C’est qui, le « comme tu veux » qui dit non à tout ? Tague 👀',[
 D('E','Et si *comme *tu *veux,|ça voulait dire *non ?',[],['Parle','S'],R('T'),h={'E':{'haut':1}},hud=[[0,99,'titre',['ET SI « COMME TU VEUX »','ÇA VOULAIT DIRE NON ?']]]),
 D('S','N’importe *quoi.',[[0,'S',.06]],['Soupir','T'],R('S'),h={'S':{'las':.3}}),
 D('E','On mange *quoi,|ce soir ?',[[0,'E',.08]],['Parle','S'],R('E'),h={'E':{'haut':.6}}),
 D('S','Comme tu *veux.',[[0,'Sg',.10]],['Hausse','E'],R('S'),h={'S':{'sourire':.5}},g=.22),
 D('E','Des *pâtes ?',[[0,'Eg',.10]],['Penche','S'],R('E'),h={'E':{'haut':.9,'sourire':.6}},g=.12),
 D('S','Ah *non.',[[0,'Sg',.14,['w1']]],R('E'),R('S'),h={'S':{'bas':.7}},fx=[['w1','boum']],g=.4),
 D('E','Donc c’est pas|comme je *veux.',[[0,'large',.08]],['Explique','S'],R('E'),h={'E':{'bas':.5}},hud=[[.1,99,'duo','DICTIONNAIRE DU CANAPÉ',['Comme tu veux','NON','#ff5a45'],['Ah non','NON AUSSI','#ff5a45']]],fx=[[.1,'whoosh']],g=.45),
 D('S','Si.|Mais t’as mal *voulu.',[[0,'Sg',.12]],['Un','E'],R('S'),h={'S':{'las':.15}},fx=[['w4','pop']]),
 D('E','Faut vouloir *quoi ?',[[0,'Eg',.12]],['Penche','S'],R('E'),h={'E':{'haut':1.1}}),
 D('S','La même chose|que *moi.',[[0,'S',.06]],['Explique','E'],R('S'),h={'S':{'sourire':.3}}),
 D('E','Et tu veux *quoi, toi ?',[[0,'E',.08]],['Parle','S'],R('E'),h={'E':{'haut':.8}}),
 D('S','Comme tu *veux.',[[0,'Sg',.14,['w2']]],['Hausse','E'],R('S'),h={'S':{'sourire':.5}},fx=[['w2','boum']],g=.25),
 P(1.4,[[0,'large'],[.55,'Eg',.14]],R('E'),['Reflechit','H'],h={'E':{'bas':.8}},hud=[[.1,1.25,'pense','MENU EN COURS',2]]),
 D('E','Du *poisson ?',[[0,'deux',.06]],['Pointe','F'],R('E'),h={'E':{'haut':.8}},g=.25),
 D('S','Ah bah *voilà !',[[0,'Sg',.12]],['Parle','E'],R('S'),h={'S':{'sourire':1,'haut':.8}},fx=[['w2','gling']]),
 *chute('C’est très bien,|les *pâtes.',.95,{'sourire':1,'haut':.4},{'sourire':1,'haut':.6}), fin('CE SOIR : PÂTES','Le poisson a tranché')],
 ouv=('P','w5','deux','w8'))

ep(21,'prenom','Et si t’avais oublié mon prénom ? 😬 | Le Canapé #21','Deux ans de coloc. Il est un peu tard pour demander.',T,'T’appelles qui « frérot » parce que t’as oublié son prénom ? 👇',[
 D('E','Et si t’avais oublié|mon *prénom ?',[],['Parle','S'],R('T'),h={'E':{'haut':1}},hud=[[0,99,'titre',['ET SI T’AVAIS OUBLIÉ','MON PRÉNOM ?']]]),
 D('S','Impossible, *frérot.',[[0,'S',.08]],['Penche','E'],R('S'),h={'S':{'sourire':.9,'haut':.5}}),
 D('E','Bah *vas-y.',[[0,'Eg',.12]],['Penche','S'],R('E'),h={'E':{'haut':.8}},g=.3),
 D('S','Tu me *testes,|mon grand ?',[[0,'Sg',.10]],['Parle','E'],R('S'),h={'S':{'bas':.6}}),
 D('E','Ça commence par *quoi ?',[[0,'E',.08]],['Un','S'],R('E'),h={'E':{'bas':.4}},g=.35),
 D('S','Par une *majuscule.',[[0,'Sg',.14]],['Un','E'],R('S'),h={'S':{'sourire':.4}},fx=[['w2','boum']],g=.35),
 D('E','On vit *ensemble,|frérot !',[[0,'Eg',.14]],['Hausse','S'],R('E'),h={'E':{'haut':1.2}}),
 D('S','Justement.|C’est trop *tard pour demander.',[[0,'S',.06],['w1','profil',.10]],['Explique','E'],R('S'),h={'S':{'las':.15}}),
 D('E','C’est *Enzo.',[[0,'Eg',.12]],['Soupir','S'],R('E'),h={'E':{'las':.3}}),
 D('S','J’allais le *dire.|Et *moi, c’est quoi ?',[[0,'Sg',.10]],['Parle','E'],R('S'),h={'S':{'bas':.5}},fx=[['w4','boum']],g=.1),
 P(1.7,[[0,'Eg',.14]],R('E'),['Repos','T'],h={'E':{'haut':1.2}},fx=TIC+[[1.2,'tic']]),
 D('E','*Frérot ?',[[0,'deux',.08]],['Hausse','S'],R('E'),h={'E':{'haut':1.1,'sourire':.4}},fx=[['w0','faux']],g=.45),
 D('S','*Presque.',[[0,'Sg',.10]],['Hausse','E'],R('S'),h={'S':{'las':.2}}),
 *chute('Je m’appelle *Michel.'), fin('ENCHANTÉ, MICHEL','après deux ans de coloc')],
 ouv=('F','w4','large','w5'))

ep(22,'vu','Et si t’avais répondu, mais dans ta tête ? 💬 | Le Canapé #22','Sofiane a répondu. Dans sa tête. Et ça s’est très mal passé.',T,'Combien de gens attendent une réponse que t’as donnée dans ta tête ? 💬',[
 D('E','Et si tu m’avais|mis un *vu ?',[],['Parle','S'],R('T'),h={'E':{'bas':.6}},hud=[[0,99,'titre',['ET SI TU M’AVAIS','MIS UN VU ?']]]),
 D('S','Je t’ai *répondu.',[[0,'profil',.10]],['Explique','E'],['Penche','S'],h={'S':{'haut':.4}}),
 D('E','Ah bon ?|*Où ça ?',[[0,'Eg',.12]],['Penche','S'],R('E'),h={'E':{'haut':1}},g=.2),
 D('S','Dans ma *tête.',[[0,'S',.06,['w2']]],['Un','E'],R('S'),h={'S':{'sourire':.3}},fx=[['w2','boum']],g=.4),
 D('E','Et t’as dit *quoi ?',[[0,'E',.08]],['Parle','S'],R('E'),h={'E':{'bas':.4}}),
 D('S','Un truc super *gentil.',[[0,'Sg',.10]],['Explique','E'],R('S'),h={'S':{'sourire':.6}}),
 D('E','Et moi,|j’ai dit *quoi ?',[[0,'Eg',.12]],['Penche','S'],R('E'),h={'E':{'haut':.9}},g=.25),
 D('S','*Rien.|T’as mis un *vu.',[[0,'Sg',.14,['w4']]],['Parle','E'],R('S'),h={'S':{'bas':.9}},fx=[['w4','boum']],g=.45),
 D('E','*Moi ?|Dans *ta tête ?',[[0,'Eg',.16]],['Hausse','S'],R('E'),h={'E':{'haut':1.2}}),
 D('S','Pendant *trois jours.',[[0,'S',.06]],['Compte','E'],R('S'),h={'S':{'bas':.6}},hud=[[.1,99,'duo','DANS LA TÊTE DE SOFIANE',['Sofiane','GENTIL','#58c46a'],['Enzo','VU','#ff5a45']]],fx=[[.1,'whoosh']],g=.5),
 P(1.2,[[0,'large',.05]],R('T'),['Reflechit','B'],h={'S':{'bas':.6},'E':{'bas':.3}},fx=[[.6,'tic']]),
 D('E','*Désolé, frérot.',[[0,'E',.08]],['Penche','S'],R('E'),h={'E':{'las':.25}},g=.25),
 D('S','Ça m’a fait *mal.',[[0,'Sg',.10]],['Soupir','E'],R('S'),h={'S':{'bas':.5,'las':.2}}),
 D('E','Tu me *pardonnes ?',[[0,'Eg',.12]],['Parle','S'],R('E'),h={'E':{'haut':1}},g=.2),
 D('S','Je t’ai déjà *répondu.',[[0,'deux',.08]],['Hausse','T'],R('S'),h={'S':{'las':.2}},fx=[['w3','boum']],g=.3),
 *chute('Un *an|que je vous *parle.'), fin('VU','il y a un an')],
 ouv=('P','w4','deux','w6'))

KV=lambda v,neuf=0,c=None:[0,99,'compteur','KÉVIN',v,c,neuf]
ep(23,'serie','Et si t’avais regardé la suite sans moi ? 😱 | Le Canapé #23','On avait dit qu’on la regardait ensemble. ENSEMBLE.',T,'Tague la personne qui a déjà regardé un épisode sans toi 😤',[
 D('E','Et si t’avais regardé|la suite sans *moi ?',[],['Parle','S'],R('T'),h={'E':{'bas':.6}},hud=[[0,99,'titre',['ET SI T’AVAIS REGARDÉ','LA SUITE SANS MOI ?']]]),
 P(.8,[[0,'Sg',.12]],R('T'),R('S'),h={'S':{'haut':1.1}},fx=[[.2,'tic'],[.5,'tic']]),
 D('S','*Jamais de la vie.',[[0,'S',.06]],['Un','E'],R('S'),h={'S':{'haut':.6}}),
 D('E','Hier, t’as rigolé|*avant la blague.',[[0,'Eg',.12]],['Parle','S'],R('E'),h={'E':{'bas':.7}},fx=[['w4','pop']]),
 D('S','Je suis *rapide.',[[0,'S',.06]],['Hausse','E'],R('S'),h={'S':{'sourire':.4}}),
 D('E','T’as dit *adieu|à Kévin.',[[0,'E',.10]],['Penche','S'],R('E'),h={'E':{'bas':.5}}),
 D('S','Par *politesse.',[[0,'Sg',.10]],['Explique','E'],R('S'),h={'S':{'las':.15}}),
 D('E','Il va très *bien,|Kévin !',[[0,'Eg',.14]],['Explique','S'],R('E'),h={'E':{'haut':1}},hud=[KV('EN VIE',1,'#58c46a')],fx=[[0,'pop']],g=.4),
 D('S','*Profite.',[[0,'Sg',.16,['w0']]],R('T'),R('S'),h={'S':{'las':.25}},hud=[KV('?',1,'#ff5a45')],fx=[['w0','boum']],g=.3),
 P(1.3,[[0,'Eg',.16]],R('T'),R('S'),h={'E':{'haut':1.3}},hud=[KV('?',0,'#ff5a45')],fx=TIC),
 D('E','Il va *mourir ?',[[0,'E',.08]],['Hausse','S'],R('E'),h={'E':{'haut':1.2}}),
 D('S','J’ai rien *dit.',[[0,'S',.06]],['Hausse','E'],R('S'),h={'S':{'haut':.6}}),
 D('E','C’était *notre série !',[[0,'deux',.08]],['Pointe','S'],R('E'),h={'E':{'bas':.9}},fx=[['w1','boum']]),
 D('S','J’ai vu *qu’un épisode.',[[0,'S',.06]],['Un','E'],R('S'),h={'S':{'sourire':.3}}),
 D('E','*Lequel ?',[[0,'Eg',.12]],['Penche','S'],R('E'),h={'E':{'bas':.8}},g=.35),
 D('S','Le *dernier.',[[0,'Sg',.14,['w1']]],R('E'),R('S'),h={'S':{'haut':.7}},fx=[['w1','boum']],g=.35),
 P(.8,[[0,'large',.06]],R('F'),R('F'),h={'S':{'haut':1.2},'E':{'bas':1}}), chute('Il m’a dit que c’était|*notre série.')[1], fin('DOUBLE TRAHISON','Repose en paix, Kévin')],
 ouv=('F','w4','large','w7'))

AC=lambda v,neuf=0,c=None:[0,99,'compteur','AU COURANT',v,c,neuf]
ep(24,'secret','Et si tu savais garder un secret ? 🤫 | Le Canapé #24','Sofiane n’a rien dit à personne. Sauf à tout le monde.',T,'Tague celui à qui il faut jamais rien dire 🤫',[
 D('E','Et si tu savais|garder un *secret ?',[],['Parle','S'],R('T'),h={'E':{'haut':1}},hud=[[0,99,'titre',['ET SI TU SAVAIS','GARDER UN SECRET ?']]]),
 D('S','Je l’ai dit|à *personne.',[[0,'S',.08]],['Un','E'],R('S'),h={'S':{'sourire':.4}},hud=[AC('1',1)],fx=[[0,'pop']]),
 D('E','À *personne ?',[[0,'Eg',.12]],['Penche','S'],R('E'),h={'E':{'bas':.6}},hud=[AC('1')]),
 D('S','Juste à *Julien.',[[0,'Sg',.10]],['Explique','E'],R('S'),h={'S':{'sourire':.3}},hud=[AC('2',1)],fx=[[.05,'pop']]),
 D('E','Et Julien,|il l’a dit à *qui ?',[[0,'E',.08]],['Parle','S'],R('E'),h={'E':{'haut':.8}},hud=[AC('2')]),
 D('S','À personne.|Juste à sa *mère.',[[0,'Sg',.10]],['Explique','E'],R('S'),hud=[AC('3',1)],fx=[[.05,'pop']]),
 D('E','Et sa *mère ?',[[0,'Eg',.14]],['Penche','S'],R('E'),h={'E':{'haut':1}},hud=[AC('3')],g=.3),
 D('S','Juste au *marché.',[[0,'S',.06,['w2']]],['Hausse','E'],R('S'),h={'S':{'haut':.5}},hud=[[0,'w2','compteur','AU COURANT','3',None,0],['w2',99,'compteur','AU COURANT','340','#ff5a45',1]],fx=[['w2','boum']],g=.45),
 D('E','Moi, je suis pas|au *courant.',[[0,'Eg',.12]],['Hausse','S'],R('E'),h={'E':{'haut':1.1}},hud=[AC('340',0,'#ff5a45')]),
 D('S','Normal.|Ça parle de *toi.',[[0,'Sg',.14,['w4']]],['Parle','E'],R('S'),h={'S':{'las':.15}},fx=[['w4','boum']],g=.1),
 P(1.2,[[0,'large'],[.45,'Eg',.14]],R('T'),R('T'),h={'E':{'haut':1.2},'S':{'haut':.4}},fx=TIC),
 D('E','C’est *grave ?',[[0,'E',.08]],['Parle','S'],R('E'),h={'E':{'bas':.6}}),
 D('S','Tu souris *souvent ?',[[0,'S',.06]],['Penche','E'],R('S'),h={'S':{'bas':.5}},g=.25),
 D('E','Tout le *temps !',[[0,'Eg',.12]],['Hausse','S'],R('E'),h={'E':{'sourire':1.2,'haut':.6}},fx=[['w2','gling']],g=.5),
 *chute('T’as de la *salade|entre les *dents.',.75,{'las':.3},{'sourire':1.2,'haut':.6}), fin('TOUT LE MONDE SAIT','sauf Enzo, depuis midi')],
 ouv=('P','w4','deux','w6'))

ep(25,'vieux-couple','Et si on était un vieux couple ? 💍 | Le Canapé #25','Deux colocs, un canapé, et de plus en plus de preuves.',T,'Tague la personne avec qui t’es déjà un vieux couple 👵👴',[
 D('E','Et si on était|un vieux *couple ?',[],['Parle','S'],R('T'),h={'E':{'haut':1}},hud=[[0,99,'titre',['ET SI ON ÉTAIT','UN VIEUX COUPLE ?']]]),
 D('S','*Nous ?|Pas du tout.',[[0,'profil',.10]],['Penche','E'],['Penche','S'],h={'S':{'haut':.6}}),
 D('E','On mange|devant la *télé.',[[0,'Eg',.10]],['Compte','S'],R('E'),h={'E':{'bas':.3}}),
 D('S','Comme tout le *monde.',[[0,'S',.06]],['Hausse','E'],R('S')),
 D('E','On se dit plus *bonjour.',[[0,'E',.08]],['Compte','S'],R('E'),h={'E':{'haut':.6}}),
 D('S','On s’est déjà *vus.',[[0,'Sg',.10]],['Parle','E'],R('S'),h={'S':{'las':.2}}),
 D('E','Et tu finis|toujours *mes…',[[0,'Eg',.12]],['Explique','S'],R('E'),h={'E':{'haut':.8}},g=.0),
 D('S','*Phrases.|Et alors ?',[[0,'Sg',.14,['w0']]],['Hausse','E'],R('S'),h={'S':{'bas':.4}},fx=[['w0','boum']],g=.35),
 D('E','On a un *poisson.',[[0,'E',.06],['w3','poisson',.06]],['Pointe','F'],R('F'),h={'E':{'haut':.8}},fx=[['w3','pop']],g=.4),
 P(1.3,[[0,'large',.05]],R('T'),R('T'),h={'S':{'haut':1},'E':{'haut':.6}},fx=TIC),
 D('S','On se *sépare.',[[0,'Sg',.14,['w2']]],['Un','E'],R('S'),h={'S':{'bas':.8}},fx=[['w2','boum']],g=.3),
 D('E','Et qui garde|le *petit ?',[[0,'E',.08]],['Penche','F'],R('F'),h={'E':{'haut':1.1}}),
 D('S','*Toi.',[[0,'S',.06]],['Pointe','E'],R('S'),g=.2),
 D('E','Non non, *toi !',[[0,'deux',.10]],['Pointe','S'],['Repos','E'],h={'E':{'bas':.8}},fx=[['w2','faux']]),
 *chute('Je retourne|chez ma *mère.'), fin('GARDE DU POISSON','Personne en veut')],
 ouv=('F','w4','large','w6'))

ep(26,'brosse','Et si on avait la même brosse à dents ? 🪥 | Le Canapé #26','La bleue est à Enzo. La bleue est à Sofiane. Voilà.',T,'T’es sûr à 100 % de la tienne ? Tague ton coloc 🪥',[
 D('E','Et si on avait|la même *brosse à *dents ?',[],['Parle','S'],R('T'),h={'E':{'haut':1}},hud=[[0,99,'titre',['ET SI ON AVAIT LA MÊME','BROSSE À DENTS ?']]]),
 D('S','T’es *dégueulasse.',[[0,'Sg',.12]],['Parle','E'],R('S'),h={'S':{'bas':1}}),
 D('E','C’est laquelle,|la *tienne ?',[[0,'E',.08]],['Parle','S'],R('E'),h={'E':{'haut':.6}}),
 D('S','La *bleue.',[[0,'S',.06]],['Hausse','E'],R('S'),h={'S':{'sourire':.4}},g=.1),
 P(1.3,[[0,'Eg',.18]],R('E'),R('T'),h={'E':{'haut':1.3}},fx=TIC),
 D('E','La bleue,|c’est la *mienne.',[[0,'E',.06]],['Un','S'],R('E'),h={'E':{'haut':1.1}},hud=[['w2',99,'gros','1 BROSSE','pour deux bouches','#7cc8ff']],fx=[['w2','boum']],g=.5),
 D('S','C’est pour ça|qu’elle est *mouillée !',[[0,'Sg',.14]],['Parle','E'],R('S'),h={'S':{'haut':1.1}}),
 D('E','Je croyais|que c’était la *rosée.',[[0,'Eg',.12]],['Hausse','S'],R('E'),h={'E':{'haut':.7}},g=.35),
 D('S','Bon.|Prends la *verte.',[[0,'S',.06]],['Pointe','E'],R('S'),h={'S':{'las':.2}}),
 D('E','Elle est à *qui,|la verte ?',[[0,'E',.08]],['Penche','S'],R('E'),h={'E':{'bas':.6}}),
 D('S','À *personne.',[[0,'Sg',.10]],['Hausse','E'],R('S'),h={'S':{'sourire':.3}}),
 D('E','T’es *sûr ?',[[0,'Eg',.12]],['Penche','S'],R('E'),h={'E':{'bas':.8}}),
 D('S','Sûr. Je la prends|le *dimanche.',[[0,'deux',.08]],['Explique','E'],['Repos','S'],h={'S':{'sourire':.6},'E':{'haut':1}},fx=[['w5','gling']],g=.35),
 *chute('La verte, c’est|pour mon *bocal.',.75,{'haut':1.3},{'haut':1.3}), fin('HALEINE : POISSON','surtout le dimanche')],
 ouv=('P','w4','large','w6'))

ep(27,'vacances','Et si on partait vraiment en vacances ? ✈️ | Le Canapé #27','Douze personnes sont chaudes. Zéro ont réservé.',T,'Tague le groupe qui part « cet été » depuis cinq ans ✈️',[
 D('E','Et si on partait *vraiment|en vacances ?',[],['Parle','S'],R('T'),h={'E':{'haut':1,'sourire':.5}},hud=[[0,99,'titre',['ET SI ON PARTAIT VRAIMENT','EN VACANCES ?']]]),
 D('S','Tout le groupe|est *chaud.',[[0,'S',.08]],['Explique','E'],R('S'),h={'S':{'sourire':.8}}),
 D('E','Et qui a *réservé ?',[[0,'Eg',.12]],['Penche','S'],R('E'),h={'E':{'haut':.8}},g=.3),
 D('S','*Personne.',[[0,'Sg',.08]],['Hausse','E'],R('S'),h={'S':{'las':.2}},hud=[[.05,99,'duo','VACANCES ENTRE POTES',['Chauds','12','#58c46a'],['Ont réservé','0','#ff5a45']]],fx=[[.05,'whoosh'],['w0','boum']],g=.75),
 D('E','Bon.|Je *réserve, moi.',[[0,'E',.08]],['Un','S'],R('E'),h={'E':{'sourire':.7}}),
 D('S','*Arrête !',[[0,'S',.10,['w0']]],['Penche','E'],R('S'),h={'S':{'haut':1.1}},fx=[['w0','boum']]),
 D('E','Bah *quoi ?',[[0,'Eg',.12]],['Hausse','S'],R('E'),h={'E':{'haut':1}}),
 D('S','Après,|faudra y *aller.',[[0,'Sg',.06],['w1','profil',.10]],['Explique','E'],R('S'),h={'S':{'bas':.6}},fx=[['w3','boum']],g=.35),
 P(1.5,[[0,'large',.05]],R('T'),['Reflechit','T'],h={'E':{'bas':.6},'S':{'haut':.4}},fx=[[.5,'tic'],[1.0,'tic']]),
 D('E','Avec les *gens ?',[[0,'E',.08]],['Parle','S'],R('E'),h={'E':{'haut':1.2}}),
 D('S','*Tous les gens.',[[0,'Sg',.12]],['Un','E'],R('S'),h={'S':{'bas':.7}},g=.3),
 D('E','Même *Julien ?',[[0,'Eg',.14]],['Penche','S'],R('E'),h={'E':{'haut':1.3}},g=.25),
 D('S','*Surtout Julien.',[[0,'S',.08]],['Soupir','T'],R('S'),h={'S':{'las':.35}},fx=[['w0','boum']],g=.35),
 D('E','Et je mets *quoi|sur le groupe ?',[[0,'E',.08]],['Compte','S'],R('E'),h={'E':{'bas':.4}}),
 D('S','Trop *chaud,|les gars !',[[0,'deux',.08]],['Hausse','E'],R('S'),h={'S':{'sourire':.7}},fx=[['w1','gling']],g=.3),
 chute('Attendez…|y a un *groupe ?')[1], fin('GROUPE : 12 MEMBRES','Poisson : jamais ajouté')],
 ouv=('F','w4','large','w4'))

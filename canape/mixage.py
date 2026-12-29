"""Mixage du Canapé : voix, bruitages, volume final. Tout est calculé ici avec numpy, aucun son repris ailleurs.
Les filtres sont à phase nulle et gardent la longueur : une réplique traitée a autant d'échantillons qu'avant et ses mots
tombent aux mêmes instants. Le cache des voix n'est jamais modifié, le traitement se fait après sa lecture."""
import numpy as np
SR=44100
def filtre(x,H):
    """applique un gain H(fréquence) ; la fin est complétée par du silence, donc rien ne revient au début"""
    n=2**int(np.ceil(np.log2(len(x)+SR//2))); return np.fft.irfft(np.fft.rfft(x,n)*H(np.fft.rfftfreq(n,1/SR)),n)[:len(x)]
def courbe(pts):
    """égaliseur : {fréquence: dB}, droit entre deux points sur une échelle d'octaves"""
    k=sorted(pts); return lambda f:10**(np.interp(np.log2(np.maximum(f,20)),np.log2(k),[pts[z] for z in k])/20)
def passe(bas,haut,n=2): return lambda f:1/np.sqrt((1+(bas/np.maximum(f,1))**(2*n))*(1+(f/haut)**(2*n)))
TEL=passe(300,8000,4)     # haut-parleur de téléphone
def _k(f):                # pondération K (norme ITU BS.1770), pour mesurer le volume comme l'oreille
    z=np.exp(-2j*np.pi*f/SR); a=(1.53084126-2.65097999*z+1.16907686*z*z)/(1-1.66365511*z+.71259543*z*z); b=(1-2*z+z*z)/(1-1.98916967*z+.98919903*z*z); return a*b
def energies(x,w,p):
    n,h=int(w*SR),int(p*SR); x=np.pad(x,(0,max(0,n-len(x)))); c=np.cumsum(np.concatenate([[0],x*x])); i=np.arange(0,len(x)-n+1,h); return (c[i+n]-c[i])/n+1e-15
dB=lambda e:10*np.log10(e)-.691
def lufs(x):
    m=energies(filtre(x,_k),.4,.1); m=m[dB(m)>-70]; return dB(m[dB(m)>dB(m.mean())-10].mean()) if len(m) else -99.
def niveau(x,crete=False):
    """volume d'une voix (parties parlées) ou d'un bruitage (moment le plus fort) : 1/3 plein spectre, 2/3 au téléphone"""
    r=[]
    for H in (_k,lambda f:_k(f)*TEL(f)):
        m=energies(filtre(np.pad(x,(2000,4000)),H),.05,.0125); r.append(dB(m.max() if crete else m[m>m.max()/100].mean()))
    return r[0]/3+r[1]*2/3
def lisse(e,s):
    n=max(3,int(s*SR)|1); w=np.hanning(n+2)[1:-1]; m=len(e)+n; m=2**int(np.ceil(np.log2(m))); return np.maximum(np.fft.irfft(np.fft.rfft(np.pad(e,(n//2,0)),m)*np.fft.rfft(w/w.sum(),m),m)[n//2*2:n//2*2+len(e)],0)

# ---------------------------------------------------------------- voix
# Mesuré sur les 17 épisodes : la moitié de l'énergie de Sofiane est sous 120 Hz, perdue au téléphone ; le poisson est sourd.
EGAL={'E':{40:-24,80:-8,130:-1,250:-1,450:-1,1000:0,1500:1.5,2500:3.5,4500:3.5,7000:2,14000:0},
      'S':{40:-24,75:-10,110:-6,170:-2.5,300:0,600:2,1200:3.5,2500:4.5,4500:2.5,7000:.5,14000:0},
      'F':{60:-24,150:-6,250:-3,500:-1,1000:1,1800:5,3000:10,4000:13,5500:15,8000:10,14000:0}}
VOIX=-18.          # volume commun des répliques avant le volume final
PLUS={'F':1.}      # le poisson a le dernier mot, un rien au-dessus
def voix(x,q):
    n=len(x); y=filtre(np.asarray(x,float)-np.mean(x),courbe(EGAL[q]))
    act=lambda z:np.sqrt(np.mean(z[np.abs(z)>.1*np.abs(z).max()]**2))
    # compression 2:1 douce, qui remonte les fins de mots
    e=np.sqrt(lisse(y*y,.045))+1e-9; s=.35*act(y); y=y*np.minimum(1,(s/e)**.5)
    # sifflantes : seule la bande 4,5 à 12 kHz baisse, et seulement quand elle dépasse
    h=filtre(y,passe(4500,12000,3)); e=np.sqrt(lisse(h*h,.012))+1e-9; s=.28*act(y); y=y-h*(1-np.minimum(1,(s/e)**.5))
    y*=10**((VOIX+PLUS.get(q,0)-niveau(y))/20); r=min(n//4,int(.004*SR)); f=np.ones(n); f[:r]=np.linspace(0,1,r); f[n-r:]=np.linspace(1,0,r); return y*f

# ---------------------------------------------------------------- volume final
def sur4(x):
    X=np.fft.rfft(x); n=len(x); Y=np.zeros(2*n+1,complex); Y[:len(X)]=X; return (np.fft.irfft(Y,4*n)*4).reshape(n,4)
def crete(x): return 20*np.log10(np.abs(sur4(x)).max()+1e-12)
def final(s,fin=None,cible=-14.,plafond=-3.0):
    """volume à -14 LUFS par un gain fixe, puis limiteur qui anticipe de 3 ms : plus de volume qui « pompe » comme avec loudnorm. Plafond à -3 : la compression AAC ajoute jusqu’à 2 dB (épisodes 23 et 27)"""
    c=10**(plafond/20); g=10**((cible-lufs(s))/20); w=int(.003*SR)
    for _ in range(4):
        y=s*g; p=np.abs(sur4(y)).max(1); m=np.lib.stride_tricks.sliding_window_view(np.pad(p,w),2*w+1).max(1); r=np.minimum(1,c/np.maximum(m,1e-9)); y=y*np.minimum(lisse(np.pad(r,w,mode='edge'),2*w/SR)[w:-w],1); e=cible-lufs(y); g*=10**(e/20)
        if abs(e)<.05: break
    f=int(.03*SR); fin=fin or len(y); y[fin-f:fin]*=np.linspace(1,0,f); y[fin:]=0; return np.clip(y,-c*1.02,c*1.02)

# ---------------------------------------------------------------- pièce
def salon(x,retour=-18.):     # à -13 dB, Enzo perdait un mot sur cent dans le bruit de la rue
    """la même petite pièce pour tout le monde : 7 premiers échos sur les murs puis une traîne de 0,3 s, sans grave ni aigu"""
    al=np.random.default_rng(11); n=int(.38*SR); t=np.arange(n)/SR; r=al.normal(0,1,n)*10**(-3*t/.30)*np.minimum(1,np.maximum(0,t-.012)/.02)*.10
    for ms,g in ((7.1,.62),(10.9,-.5),(14.3,.44),(19.7,.36),(24.1,-.3),(31.3,.24),(38.9,.18)): r[int(ms*SR/1000)]+=g
    r=filtre(r,passe(260,4500,2)); r/=np.sqrt((r*r).sum()); m=2**int(np.ceil(np.log2(len(x)+n))); return x+np.fft.irfft(np.fft.rfft(x,m)*np.fft.rfft(r,m),m)[:len(x)]*10**(retour/20)

# ---------------------------------------------------------------- bruitages
# volume du moment le plus fort, en dB par rapport aux voix (« boum » reste sous +3 dB même au casque ; avant, « boum » et « gong » y étaient
# 14 à 16 dB sous la voix, donc inaudibles, alors qu'au casque « boum » la dépassait de 7 dB)
NIV=dict(boum=-1.5,gong=-1,plouf=-2,tampon=-2,aie=-4,gling=-4,ding=-4,pop=-5,faux=-5,whoosh=-6,bip=-6,tic=-9)
def bruitage(nom,k=0):
    """k = combientième fois dans l'épisode : hauteur et grain changent un peu, on n'entend pas deux fois le même son"""
    al=np.random.default_rng(1000+k); v=2**((0,2,-1,3,1,-2)[k%6]/12); T=lambda s:np.arange(int(s*SR))/SR; bl=lambda s:al.normal(0,1,int(s*SR)); ph=lambda f:2*np.pi*np.cumsum(f)/SR
    if nom=='tic': t=T(.05); x=np.sin(2*np.pi*2100*v*t)*np.exp(-t/.004)+.6*np.sin(2*np.pi*3400*v*t)*np.exp(-t/.0025)+.35*np.sin(2*np.pi*900*v*t)*np.exp(-t/.008)
    elif nom=='pop':     # bulle : une note qui monte très vite, attaque nette
        t=T(.13); f=(380+620*(1-np.exp(-t/.022)))*v; x=(np.sin(ph(f))+.3*np.sin(2*ph(f)))*np.exp(-t/.028)*np.minimum(1,t/.0015)
    elif nom=='whoosh':  # souffle qui passe : la bande monte puis redescend
        d=.34*(1+.12*((k%3)-1)); t=T(d); u=t/d; b=bl(d); x=0
        for c,w in ((500,.25),(1000,.42),(1900,.55),(3300,.68)): x=x+filtre(b,passe(c*.7*v,c*1.45*v,3))*np.exp(-((u-w+.12)/.2)**2)*(1000/c)**.2
        x*=np.sin(np.pi*u)**1.2
    elif nom=='boum':    # impact : claquement, corps grave, et harmoniques que le téléphone sait rendre
        t=T(.5); a=np.tanh(2.6*np.sin(ph((62+130*np.exp(-t/.03))*v))*np.exp(-t/.10)); c=filtre(bl(.5),passe(350,2600,2))*np.exp(-t/.022)
        x=a*.55+c*.9+np.sin(2*np.pi*410*v*t)*np.exp(-t/.05)*.35+np.sin(2*np.pi*627*v*t)*np.exp(-t/.035)*.25; x*=np.minimum(1,t/.001)
    elif nom=='tampon':  # coup de tampon : bois et papier
        t=T(.28); x=np.sin(ph((150+90*np.exp(-t/.012))*v))*np.exp(-t/.045)*.8+filtre(bl(.28),passe(600,5000,2))*(np.exp(-t/.010)*.9+.25*np.exp(-((t-.055)/.012)**2))+np.sin(2*np.pi*520*v*t)*np.exp(-t/.03)*.4
    elif nom=='gong':    # gong de fin : partiels désaccordés comme un vrai métal, qui s'ouvrent puis s'éteignent avant la fin
        t=T(1.45); x=sum(a*np.sin(2*np.pi*f*t+p)*np.exp(-t/d)*(1-(1-m)*np.exp(-t/.05)) for f,a,d,p,m in ((131,.5,.55,0,1),(196,.45,.55,1,1),(262,.5,.6,2,.8),(264.6,.4,.6,0,.8),(371,.42,.5,1,.6),(498,.36,.45,2,.5),(503,.3,.45,0,.5),(661,.26,.36,1,.4),(887,.2,.28,2,.3),(1213,.13,.2,0,.3),(1690,.08,.14,1,.3)))
        x+=filtre(bl(1.45),passe(300,3000,2))*np.exp(-t/.012)*.7; x*=np.minimum(1,(t[-1]-t)/.35)
    elif nom=='plouf':   # éclaboussure, puis trois bulles qui remontent
        t=T(.6); x=filtre(bl(.6),passe(500,5200,2))*(np.exp(-t/.035)+.35*np.exp(-((t-.11)/.045)**2))*.8
        for d,f,a in ((.0,300,.9),(.10,520,.6),(.19,760,.4),(.27,640,.25)):
            u=np.maximum(0,t-d); x+=np.where(t>=d,np.sin(ph(np.where(t>=d,f*v*(1+1.5*np.minimum(1,u/.07)),0)))*np.exp(-u/.045)*np.minimum(1,u/.003),0)*a
    elif nom=='ding': t=T(.8); x=sum(a*np.sin(2*np.pi*f*v*t)*np.exp(-t/d) for f,a,d in ((784,1,.2),(1568,.4,.13),(2360,.25,.07)))*np.minimum(1,t/.001)
    elif nom=='bip': t=T(.2); f=np.where(t<.09,660,880)*v; x=(np.sin(ph(f))+.25*np.sin(3*ph(f)))*np.minimum(1,t/.003)*np.minimum(1,(.2-t)/.02)
    elif nom=='gling':   # petit arpège de caisse enregistreuse
        t=T(.95); x=np.zeros(len(t))
        for j,f in enumerate((1047,1319,1568,2093)): u=np.maximum(0,t-j*.06); x+=np.where(t>=j*.06,np.sin(2*np.pi*f*v**.5*u)+.35*np.sin(2*np.pi*2.76*f*u)*np.exp(-u/.03),0)*np.exp(-u/(.10 if j<3 else .24))*(.7 if j<3 else 1)
    elif nom=='aie': t=T(.6); f=np.interp(t,[0,.08,.6],[430,560,165])*v+16*np.sin(2*np.pi*9*t); x=(np.sin(ph(f))+.3*np.sin(2*ph(f)))*np.sin(np.pi*t/.6)**.5
    elif nom=='faux':    # « pouet » de mauvaise réponse, deux notes qui descendent
        t=T(.5); f=np.where(t<.2,233,175)*v**.5*(1-.03*np.minimum(1,np.maximum(0,t-.25)/.2)); p=ph(f); x=sum(np.sin(h*p)/h**.8*(1 if h%2 else .5) for h in range(1,9)); x*=np.minimum(1,t/.01)*np.minimum(1,(.5-t)/.09)*(1-.9*np.exp(-((t-.2)/.012)**2))
    else: raise SystemExit(f'Bruitage inconnu : {nom}')
    x=filtre(x,passe(45,12000,2)); x[-150:]*=np.linspace(1,0,150); return x*10**((VOIX+NIV[nom]-niveau(x,True))/20)

# ---------------------------------------------------------------- musique
def pince(m,tau,duree,grave=False):
    """corde pincée : harmoniques d'une corde attaquée près du bord, les aigus s'éteignent d'abord"""
    t=np.arange(int(duree*SR))/SR; f=440*2**((m-69)/12); pos=.17 if grave else .12; x=0
    for h in range(1,16 if grave else 11):
        if f*h>5000: break
        x=x+np.sin(np.pi*h*pos)/h**(.75 if grave else .9)*np.sin(2*np.pi*f*h*(1+.0002*h*h)*t+.3*h)*np.exp(-t*(1+.35*(h-1))/tau)
    return x*np.minimum(1,t/.002)*np.minimum(1,(t[-1]-t)/.02)
SUITES=(((0,3,7),(0,3,7),(5,8,12),(7,11,14)),((0,3,7),(7,11,14),(0,3,7),(7,11,14)),((0,3,7),(8,12,15),(5,8,12),(7,11,14)),((0,3,7),(5,8,12),(0,3,7),(7,11,14)))
def musique(ep,N,graine):
    """pas de loup : contrebasse sur les temps 1 et 3, violons pincés entre les deux, 120 à la minute pour tomber avec l'horloge.
    Tirée au sort par épisode (tonalité, accords, ornements). Elle commence après la question, se coupe net sur les étapes sans texte
    et ne revient pas avant la phrase du poisson ; deux notes ferment la carte de fin."""
    al=np.random.default_rng(graine); s=np.zeros(N); rac=int(al.choice([38,40,41,43,45])); suite=SUITES[al.integers(len(SUITES))]; ouvert=np.zeros(N); EP=ep['EP']
    muet=[('x' not in l) or l['q']=='F' or k==0 for k,l in enumerate(EP)]
    for l,m in zip(EP,muet):
        if not m: ouvert[int(l['t0']*SR):int((l['t0']+l['_d'])*SR)]=1
    def note(t,m,g,tau,d,grave=False):
        i=int(t*SR)
        if i<N and ouvert[i]: x=pince(m,tau,d,grave)[:N-i]; s[i:i+len(x)]+=x*g
    for mes in range(int(N/SR/2)+1):
        a=suite[mes%4]; b=suite[(mes+1)%4]; t=mes*2.; bas=rac+a[0]-(12 if a[0]>5 else 0); note(t,bas,1,.22,.6,True); note(t+1,bas+(7 if a[0]<=5 else 5),.8,.20,.5,True)
        if al.random()<.6: note(t+1+5/6,rac+b[0]-(12 if b[0]>5 else 0)+int(al.choice([-1,1,2])),.55,.12,.3,True)
        haut=rac+24
        for k in (.5,1.5):
            for j in (1,2): note(t+k+.006*j,haut+a[j],.42,.075,.25)
        p=al.random()     # petit motif sur la pointe des pieds, une mesure sur deux environ
        if p<.55:
            n=[haut+12+a[int(z)] for z in al.integers(0,3,3)]
            for q,z in zip(((0,1/3,.5),(1,4/3,1.5),(.5,5/6,1))[al.integers(3)],n): note(t+q,z,.34,.06,.2)
    c=int(.012*SR); o=np.convolve(np.pad(ouvert,(0,c),mode='edge'),np.ones(c)/c,'full')[c-1:c-1+N]; s*=np.minimum(o,1)
    return s,rac
def accent(rac,N,t):
    """« poum… poum » qui ferme l'épisode sous le gong"""
    s=np.zeros(N)
    for d,m,h,g in ((.42,7,(7,11,14),.8),(.70,0,(0,3,7,12),1)):
        i=int((t+d)*SR)
        for x,v in [(pince(rac+m,.25,.6,True),1)]+[(pince(rac+24+z,.10,.4),.4) for z in h]: x=x[:max(0,N-i)]; s[i:i+len(x)]+=x*v*g
    return s

# ---------------------------------------------------------------- mélange
SOUS=-23.; SEUL=-17.       # musique, par rapport aux voix : pendant une réplique, puis dans les trous
def mixer(ep,avec_musique=False):
    N=int(ep['duree']*SR)+1; vx=np.zeros(N); fx=np.zeros(N); par=np.zeros(N); vu={}
    def pose(s,x,t): d=max(0,int(t*SR)); x=x[:max(0,N-d)]; s[d:d+len(x)]+=x
    for l in ep['EP']:
        if 'son' in l: t=l['t0']+l['_a']; pose(vx,voix(l['son'],l['q']),t); par[max(0,int((t-.06)*SR)):int((t+.04)*SR)+len(l['son'])]=1
    par=np.minimum(lisse(par,.16),1)
    for l in ep['EP']:
        for t,n in l.get('fx',[]):     # l'attaque passe entière, la suite baisse de 6 dB si quelqu'un parle
            k=vu[n]=vu.get(n,-1)+1; x=bruitage(n,k); d=int((l['t0']+t)*SR); x=x[:max(0,N-d)]; u=np.clip((np.arange(len(x))/SR-.06)/.06,0,1); pose(fx,x*(1-.5*u*par[d:d+len(x)]),l['t0']+t)
    # horloge : discrète sous les voix, elle prend sa place dans les silences comiques
    muets=[(l['t0'],l['t0']+l['_d'],any(n=='tic' for _,n in l.get('fx',[]))) for l in ep['EP'] if 'x' not in l]
    for k in range(int(ep['duree'])+1):
        m=[z for z in muets if z[0]<=k<z[1]]
        if not(m and m[0][2]): pose(fx,bruitage('tic',5*(k%2))*10**((-3 if m else -10)/20),k)
    # fond de pièce : souffle rose très bas, sans quoi les silences sont vides
    b=np.random.default_rng(1).normal(0,1,N); b=filtre(b,lambda f:passe(90,3000,1)(f)/np.sqrt(np.maximum(f,60))); b*=10**((VOIX-35-lufs(b))/20)
    s=salon(vx+fx)+b
    if avec_musique:
        import zlib
        z,rac=musique(ep,N,zlib.crc32(ep['titre'].encode())); z=filtre(z,courbe({60:-3,300:0,1000:0,2000:-3,4000:-8,8000:-12})); z*=10**((VOIX-lufs(z))/20); s+=z*10**((SEUL+(SOUS-SEUL)*par)/20)
        f=ep['EP'][-1]; g=[t for t,n in f.get('fx',[]) if n=='gong']
        if 'x' not in f and g: a=accent(rac,N,f['t0']+g[0]); s+=a*10**((VOIX-7-niveau(a,True))/20)
    return final(s,int(int(ep['duree']*30)/30*SR))     # finit en douceur avec la dernière image

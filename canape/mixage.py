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
EGAL={'E':{40:-24,80:-8,130:-1,250:-1,450:-1,1000:0,2500:1.5,4500:0,8000:-1,14000:-1},
      'S':{40:-24,75:-10,110:-6,170:-2.5,300:0,600:2,1200:3.5,2500:4.5,4500:2.5,7000:.5,14000:0},
      'F':{60:-24,150:-6,250:-3,500:-1,1000:1,1800:4,3000:7,4000:7,6000:0,14000:-6}}
VOIX=-18.          # volume commun des répliques avant le volume final
PLUS={'F':1.}      # le poisson a le dernier mot, un rien au-dessus
def voix(x,q):
    n=len(x); y=filtre(np.asarray(x,float)-np.mean(x),courbe(EGAL[q]))
    act=lambda z:np.sqrt(np.mean(z[np.abs(z)>.1*np.abs(z).max()]**2))
    # compression 2:1 douce, qui remonte les fins de mots
    e=np.sqrt(lisse(y*y,.045))+1e-9; s=.35*act(y); y=y*np.minimum(1,(s/e)**.5)
    # sifflantes : seule la bande 4,5 à 12 kHz baisse, et seulement quand elle dépasse
    h=filtre(y,passe(4500,12000,3)); e=np.sqrt(lisse(h*h,.012))+1e-9; s=.17*act(y); y=y-h*(1-np.minimum(1,(s/e)**.75))
    y*=10**((VOIX+PLUS.get(q,0)-niveau(y))/20); r=min(n//4,int(.004*SR)); f=np.ones(n); f[:r]=np.linspace(0,1,r); f[n-r:]=np.linspace(1,0,r); return y*f

# ---------------------------------------------------------------- volume final
def sur4(x):
    X=np.fft.rfft(x); n=len(x); Y=np.zeros(2*n+1,complex); Y[:len(X)]=X; return (np.fft.irfft(Y,4*n)*4).reshape(n,4)
def crete(x): return 20*np.log10(np.abs(sur4(x)).max()+1e-12)
def final(s,fin=None,cible=-14.,plafond=-1.8):
    """volume à -14 LUFS par un gain fixe, puis limiteur qui anticipe de 3 ms : plus de volume qui « pompe » comme avec loudnorm"""
    c=10**(plafond/20); g=10**((cible-lufs(s))/20); w=int(.003*SR)
    for _ in range(4):
        y=s*g; p=np.abs(sur4(y)).max(1); m=np.lib.stride_tricks.sliding_window_view(np.pad(p,w),2*w+1).max(1); r=np.minimum(1,c/np.maximum(m,1e-9)); y=y*np.minimum(lisse(np.pad(r,w,mode='edge'),2*w/SR)[w:-w],1); e=cible-lufs(y); g*=10**(e/20)
        if abs(e)<.05: break
    f=int(.03*SR); fin=fin or len(y); y[fin-f:fin]*=np.linspace(1,0,f); y[fin:]=0; return np.clip(y,-c*1.02,c*1.02)

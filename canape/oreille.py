"""Relit un son par reconnaissance vocale : mots et instants."""
import difflib,sherpa_onnx as so,numpy as np,re,unicodedata
from pathlib import Path
_r=None
def reco():
    global _r
    if _r is None:
        d=next(Path.home().glob('.cache/radar-video/*parakeet*')); f=lambda n:str(next(d.glob(n)))
        _r=so.OfflineRecognizer.from_transducer(encoder=f('encoder*.onnx'),decoder=f('decoder*.onnx'),joiner=f('joiner*.onnx'),tokens=f('tokens.txt'),num_threads=2,model_type='nemo_transducer')
    return _r
def ecoute(x,sr):
    p=np.zeros(int(sr*.25),np.float32); y=np.concatenate([p,x.astype(np.float32),p]); s=reco().create_stream(); s.accept_waveform(sr,y); reco().decode_stream(s)
    m=[]
    for t,k in zip(s.result.tokens,s.result.timestamps):
        if t.startswith((' ','▁')) or not m: m.append([t.strip(' ▁'),max(0,k-.25),[(0,max(0,k-.25))]])
        else: m[-1][2].append((len(m[-1][0]),max(0,k-.25))); m[-1][0]+=t      # [mot, instant, [(lettre, instant), …]]
    return s.result.text.strip(),m
def net(t):
    t=unicodedata.normalize('NFD',t.lower().replace('’',"'")); t=''.join(c for c in t if not unicodedata.combining(c))
    return re.findall(r'[a-z0-9]+',t.replace("'",' '))
U='zero un deux trois quatre cinq six sept huit neuf dix onze douze treize quatorze quinze seize'.split(); D='vingt trente quarante cinquante soixante'.split()
def nombre(n):
    if n<17: return [U[n]]
    if n<20: return ['dix',U[n-10]]
    if n<70: d,u=divmod(n,10); return [D[d-2]]+(['et'] if u==1 else [])+([U[u]] if u else [])
    if n<80: return ['soixante']+(['et'] if n==71 else [])+nombre(n-60)
    if n<100: return ['quatre','vingt']+(nombre(n-80) if n>80 else [])
    if n<1000: c,r=divmod(n,100); return ([U[c]] if c>1 else [])+['cent']+(nombre(r) if r else [])
    k,r=divmod(n,1000); return (nombre(k) if k>1 else [])+['mille']+(nombre(r) if r else [])
def lettres(t):
    """comme net(), mais tel que ça se prononce : « 23 h 59 » -> vingt trois heures cinquante neuf"""
    r=[]; t=re.sub(r'(\d)[\s\u202f\u00a0](?=\d{3}\b)',r'\1',t.replace('€',' euros ').replace('%',' pour cent '))
    for w in re.findall(r'\d+|[a-z]+',' '.join(net(t))): r+=nombre(int(w)) if w.isdigit() and len(w)<7 else ['heures'] if w=='h' else [w]
    return r
def instants(affiches,m):
    """instant de chaque mot affiché (None si pas retrouvé) même s'il s'écrit autrement qu'il ne se dit : 59 -> cinquante neuf"""
    a=[(u,i if k==0 else None) for i,z in enumerate(affiches) for k,u in enumerate(lettres(z))]; b=[]
    for w,t,pos in m:
        for p in re.finditer(r'\d+|\D+',w):
            s=max([0]+[x for d,x in pos if d<=p.start()]) if p.start() else t; b+=[(u,s if k==0 else None) for k,u in enumerate(lettres(p.group()))]
    r=[None]*len(affiches)
    for i,j,k in difflib.SequenceMatcher(None,[u for u,_ in a],[u for u,_ in b],autojunk=False).get_matching_blocks():
        for q in range(k):
            if a[i+q][1] is not None: r[a[i+q][1]]=b[j+q][1]
    return r

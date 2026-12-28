"""Relit un son par reconnaissance vocale : mots et instants."""
import sherpa_onnx as so,numpy as np,re,unicodedata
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
        if t.startswith((' ','▁')) or not m: m.append([t.strip(' ▁'),max(0,k-.25)])
        else: m[-1][0]+=t
    return s.result.text.strip(),m
def net(t):
    t=unicodedata.normalize('NFD',t.lower().replace('’',"'")); t=''.join(c for c in t if not unicodedata.combining(c))
    return re.findall(r'[a-z0-9]+',t.replace("'",' '))

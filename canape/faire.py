#!/usr/bin/env python3
"""Fabrique un épisode du Canapé (3D) à partir d'un fichier JSON.
  python3 faire.py episodes/03-vingt-balles.json --son        voix seulement, relues par reconnaissance vocale
  python3 faire.py episodes/03-vingt-balles.json --images     planche de contrôle
  python3 faire.py episodes/03-vingt-balles.json -o ../videos/03.mp4
  python3 faire.py episodes/03-vingt-balles.json --bande -o ../videos/03.mp4   remplace le son d'une vidéo déjà faite, image intacte
"""
import argparse,base64,difflib,functools,hashlib,http.server,json,re,subprocess,sys,threading
from pathlib import Path
# Les modèles sofiane.glb et enzo.glb ne sont pas dans ce dépôt public : voir README.md
import numpy as np
ICI=Path(__file__).resolve().parent; sys.path[:0]=[str(ICI),str(ICI.parent)]
from moteur import son as S
import voix,oreille,mixage
SR=44100; IPS=30
# voix Supertonic : numéro, vitesse, demi-tons, effet
QUI={'E':(5,1.02,0,None),'S':(9,1.0,0,None),'F':(8,.95,5,'eau')}
CACHE=Path.home()/'.cache/et-si/canape'
CREDIT='Voix : synthèse vocale Supertonic 3'
MUSIQUE=False      # petite musique synthétisée, 24 dB sous les voix : ne change pas le taux de mots compris (17 épisodes) ; "musique": true ou false dans le JSON, ou --musique / --sans-musique
def nettoie(x): return re.sub(r' +',' ',x.replace('|',' ').replace('*',''))
def mots(x):
    m=[]
    for w in nettoie(x).split():
        if re.fullmatch(r'[?!…:]+',w) and m: continue
        m.append(w)
    return m
def replique(l):
    sid,v,h,eff=QUI[l['q']]; v*=l.get('vit',1); t=l.get('dit') or nettoie(l['x']).replace('’',"'")
    c=CACHE/(hashlib.sha1(repr((t,sid,v,h,eff,l.get('essai',0),4)).encode()).hexdigest()[:16]+'.wav')
    if not c.exists():
        c.parent.mkdir(parents=True,exist_ok=True); best=None
        for k in range(4):     # plusieurs prises : on garde la mieux comprise
            x,sr=voix.dire(t,sid,v,16+2*k); assert sr==SR
            e=np.abs(x); f=np.flatnonzero(e>.02*e.max()); x=x[max(f[0]-500,0):f[-1]+1800]
            r=difflib.SequenceMatcher(None,''.join(oreille.net(t)),''.join(oreille.net(oreille.ecoute(x,sr)[0]))).ratio()
            if best is None or r>best[0]+.02: best=(r,x)
            if r>.97: break
        x=best[1]
        if h: q=2**(h/12); x=S.ffmpeg_son(x,f'asetrate={int(SR*q)},aresample={SR},atempo={1/q:.5f}')
        if eff=='eau': x=S.ffmpeg_son(x,'vibrato=f=6.5:d=0.18,lowpass=f=3600,aecho=0.8:0.6:38|61:0.28|0.16')
        x=x/(np.sqrt(np.mean(x[np.abs(x)>.02*np.abs(x).max()]**2))+1e-9)*.13
        S.ecrire(c,np.tanh(x*1.1)/1.1)
    return t,S.lire(c)
def prepare(ep):
    VX=[]; t0=0; rap=[]
    for n,l in enumerate(ep['EP']):
        l['t0']=t0
        if 'x' in l:
            t,x=replique(l); a=.02 if n==0 else .03; g=l.get('g',.17); d=round(a+len(x)/SR+g,3); l['son']=x
            p=SR//IPS; e=np.array([np.sqrt(np.mean(x[k:k+p]**2)) for k in range(0,len(x),p)]); e=np.clip(e/np.percentile(e,88)*85,0,99).astype(int).tolist()+[0]
            # instants des mots affichés, d'après la relecture
            txt,m=oreille.ecoute(x,SR); A=mots(l['x']); w=[None]*len(A); lg=[len(z)+1 for z in A]
            if 'dit' in l: w=oreille.instants(A,m); lg=[len(' '.join(oreille.lettres(z)))+1 for z in A]
            else:
                sa=[''.join(oreille.net(z)) for z in A]; sb=[''.join(oreille.net(z[0])) for z in m]
                for i,j,k in difflib.SequenceMatcher(None,sa,sb).get_matching_blocks():
                    for q in range(k): w[i+q]=max(0,m[j+q][1])
            w[0]=0. if w[0] is None else min(w[0],.1); L=np.cumsum([0]+lg); con=[i for i in range(len(A)) if w[i] is not None]
            w=np.interp(L[:-1],[L[i] for i in con]+[L[-1]],[w[i] for i in con]+[len(x)/SR]); w=np.maximum.accumulate(w).round(3).tolist()
            VX.append(dict(d=d,a=a,n=round(len(x)/SR,3),e=e,w=w)); l['_w']=w; l['_a']=a; l['_d']=d
            rap.append((l['q'],t,txt,round(difflib.SequenceMatcher(None,''.join(oreille.lettres(t)),''.join(oreille.lettres(txt))).ratio(),2)))
        else: l['_d']=l['p']
        def T(v):
            if isinstance(v,str):
                if v[0]=='w': return round(l['_a']+l['_w'][int(v[1:])],3)
                return round(l['_d']*float(v[:-1])/100,3)
            return v
        for s in l.get('s',[]):
            s[0]=T(s[0])
            if len(s)>3: s[3]=[T(z) for z in s[3]]
        for z in l.get('fx',[]): z[0]=T(z[0])
        H=l.get('hud',[])
        for z in H: z[0]=T(z[0]); z[1]=T(z[1])
        t0+=l['_d']
    ep['VX']=VX; ep['duree']=t0; return rap
def bande(ep,sortie,musique=None): S.ecrire(sortie,mixage.mixer(ep,ep.get('musique',MUSIQUE) if musique is None else musique))
def sonde(f,flux,quoi): return subprocess.run(['ffprobe','-v','error','-select_streams',flux,'-show_entries','stream='+quoi,'-of','csv=p=0',str(f)],capture_output=True,text=True).stdout.strip()
def empreinte(f): return subprocess.run(['ffmpeg','-v','error','-i',str(f),'-map','0:v:0','-c','copy','-f','md5','-'],capture_output=True,text=True,check=True).stdout.strip()
def remplace(ep,o,musique=None):
    """nouvelle bande son dans une vidéo existante : image copiée octet par octet, refus si la vidéo ne correspond pas à l'épisode"""
    dv=float(sonde(o,'v:0','duration')); prevu=int(ep['duree']*IPS)/IPS
    if abs(dv-prevu)>.05: sys.exit(f'{o} dure {dv:.3f} s, cet épisode en fait {prevu:.3f} : vidéo à refaire, rien n’a été changé')
    if sonde(o,'a:0','codec_name'):     # les voix de la vidéo doivent tomber aux mêmes instants que celles de l'épisode
        v=np.zeros(int(ep['duree']*SR)+SR)
        for l in ep['EP']:
            if 'son' in l: d=int((l['t0']+l['_a'])*SR); v[d:d+len(l['son'])]=l['son']
        z=S.lire(o); n=min(len(z),len(v))//441; e=[(lambda q:q-q.mean())(np.sqrt((y[:n*441].reshape(n,441)**2).mean(1))) for y in (v,z)]
        c=[float((e[0][max(0,-k):n-max(0,k)]*e[1][max(0,k):n-max(0,-k)]).sum()/np.sqrt((e[0]**2).sum()*(e[1]**2).sum())) for k in range(-50,51)]; k=int(np.argmax(c))-50
        if abs(k)>2 or max(c)<.6: sys.exit(f'{o} : les voix ne correspondent pas à cet épisode (ressemblance {max(c):.2f}, décalage {k*10} ms), rien n’a été changé')
    w=o.with_name('tmp-'+o.stem+'.wav'); tmp=o.with_name('tmp-'+o.name); av=empreinte(o)
    try:
        bande(ep,w,musique); subprocess.run(['ffmpeg','-v','error','-y','-i',str(o),'-i',str(w),'-map','0:v:0','-map','1:a:0','-c:v','copy','-af',f'atrim=end={dv}','-c:a','aac','-b:a','160k','-movflags','+faststart',str(tmp)],check=True)
        assert empreinte(tmp)==av,'image modifiée'; d2,da=float(sonde(tmp,'v:0','duration')),float(sonde(tmp,'a:0','duration')); assert abs(d2-dv)<.001 and abs(da-dv)<.05,('durée',dv,d2,da); tmp.replace(o)
    finally: w.unlink(missing_ok=True); tmp.unlink(missing_ok=True)
    print(f'{o} : son remplacé, image identique, {dv:.3f} s (son {da:.3f} s)')
def serveur():
    class H(http.server.SimpleHTTPRequestHandler):
        def log_message(self,*a): pass
    h=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(H,directory=str(ICI))); threading.Thread(target=h.serve_forever,daemon=True).start(); return h
JS="""async()=>{const t=window.__t;t.R.setPixelRatio(1);t.R.setSize(720,1280,false);t.C.aspect=9/16;t.hc.width=1080;t.hc.height=1920;await document.fonts.ready;
const rd=t.R.render.bind(t.R);let vu=false;t.R.render=(a,b)=>{if(vu)rd(a,b)};
t.S.traverse(o=>{if(o.isMesh&&!o.isSkinnedMesh&&!o.material.transparent&&!o.renderOrder){o.geometry.computeBoundingSphere();if(o.geometry.boundingSphere.radius>2)o.renderOrder=1}});   // murs, sol, plafond en dernier : ce qui est caché n'est pas calculé
for(let k=0;k<45;k++)t.pas(1/30);vu=true;t.choisir(0);t.ligne(0);const o=document.createElement('canvas');o.width=1080;o.height=1920;const x=o.getContext('2d');x.imageSmoothingQuality='high';
window.__pas=n=>{vu=false;for(let k=0;k<n;k++)t.pas(1/30);vu=true};window.__im=(d,q)=>{t.pas(d);x.drawImage(t.R.domElement,0,0,1080,1920);x.drawImage(t.hc,0,0);return o.toDataURL('image/jpeg',q).split(',')[1]};window.__lot=n=>{const r=[];for(let k=0;k<n;k++)r.push(__im(1/30,.93));return r}}"""
def page(p,ep,h):
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    g=b.new_page(viewport={'width':1080,'height':1920}); g.on('pageerror',lambda e:print('ERREUR',e,file=sys.stderr))
    E=[{k:v for k,v in l.items() if k not in('son','_w','_a','_d','t0','dit','vit','essai','g')} for l in ep['EP']]
    g.add_init_script('window.__EPS='+json.dumps([dict(son='',noel=False,EP=E,VX=ep['VX'])],ensure_ascii=False)); g.goto(f'http://127.0.0.1:{h.server_port}/page.html'); g.wait_for_function('window.__pret==1',timeout=180000); g.evaluate(JS); return b,g
CHROMES=2     # un par processeur
def rendu(ep,h,n,ecrit):
    """Dessine les images 0 à n. Un Chrome ne calcule la 3D que sur un processeur, donc plusieurs se partagent les lots de 10 images :
    chacun avance sans dessiner (très rapide) sur les lots des autres, l'animation reste la même. ecrit() reçoit les images
    dans l'ordre : un seul ffmpeg, aucun raccord."""
    from playwright.sync_api import sync_playwright
    lots=iter(range(0,n,10)); v=threading.Condition(); pret={}; err=[]
    def travail():
        try:
            with sync_playwright() as p:
                b,g=page(p,ep,h); k=0
                while not err:
                    with v: d=next(lots,None)
                    if d is None: break
                    if d>k: g.evaluate('n=>__pas(n)',d-k)
                    k=min(d+10,n); r=g.evaluate('n=>__lot(n)',k-d)
                    with v: pret[d]=r; v.notify_all()
                b.close()
        except BaseException as e:
            with v: err.append(e); v.notify_all()
    T=[threading.Thread(target=travail,daemon=True) for _ in range(CHROMES)]
    for t in T: t.start()
    for d in range(0,n,10):
        with v: v.wait_for(lambda: d in pret or err)
        if err: raise err[0]
        for im in pret.pop(d): ecrit(base64.b64decode(im))
    for t in T: t.join()
def main():
    a=argparse.ArgumentParser(); a.add_argument('ep',type=Path); a.add_argument('-o',type=Path); a.add_argument('--son',action='store_true'); a.add_argument('--images',action='store_true'); a.add_argument('--debut',action='store_true',help='ne refait que la première réplique et la recolle devant la vidéo existante')
    a.add_argument('--bande',action='store_true',help='remplace seulement le son de la vidéo -o, en quelques secondes'); a.add_argument('--musique',action='store_true',default=None); a.add_argument('--sans-musique',dest='musique',action='store_false'); x=a.parse_args()
    ep=json.loads(x.ep.read_text(encoding='utf-8')); rap=prepare(ep); print(f"{x.ep.stem} : {ep['duree']:.1f} s")
    for q,t,u,r in rap:
        if r<.93: print(f'  ⚠ {q} {r} « {t} » entendu « {u} »')
    if x.son: return
    if x.bande: return remplace(ep,x.o,x.musique)
    from playwright.sync_api import sync_playwright
    h=serveur(); n=int(ep['duree']*IPS)
    with sync_playwright() as p:
        if x.images:
            b,g=page(p,ep,h)
            import cv2
            V=[];k=0
            for l in ep['EP']:
                pts=[z[0]+.45*((l['s'][i+1][0] if i+1<len(l['s']) else l['_d'])-z[0]) for i,z in enumerate(l['s'])] if l.get('s') else [l['_d']*.5]
                for c in pts:
                    c=int((l['t0']+c)*IPS)
                    if c>k: g.evaluate('n=>__pas(n)',c-k); k=c
                    im=cv2.imdecode(np.frombuffer(base64.b64decode(g.evaluate('()=>__im(1/30,.9)')),np.uint8),1); k+=1; V.append(cv2.resize(im,(270,480),interpolation=cv2.INTER_AREA))
            while len(V)%8: V.append(np.zeros_like(V[0]))
            cv2.imwrite(f'/tmp/planche-{x.ep.stem}.jpg',np.vstack([np.hstack(V[i:i+8]) for i in range(0,len(V),8)]),[1,88]); print(f'/tmp/planche-{x.ep.stem}.jpg'); b.close(); return
        o=x.o
        if x.debut:
            n=int(round(ep['EP'][1]['t0']*IPS)); du=float(subprocess.run(['ffprobe','-v','error','-select_streams','v','-show_entries','stream=duration','-of','csv=p=0',str(o)],capture_output=True,text=True).stdout)
            assert abs(du-int(ep['duree']*IPS)/IPS)<.05,('durée différente, refaire la vidéo entière',du,ep['duree'])
        o.parent.mkdir(parents=True,exist_ok=True); w=o.with_suffix('.wav'); bande(ep,w,x.musique); tmp=o.with_name('tmp-'+o.name)
        f=subprocess.Popen(['ffmpeg','-v','error','-y','-f','image2pipe','-c:v','mjpeg','-framerate',str(IPS),'-i','-','-i',str(w),'-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-preset','veryfast','-crf','20','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:a','aac','-b:a','160k','-shortest','-movflags','+faststart',str(tmp)],stdin=subprocess.PIPE)
        if x.debut:
            f.stdin.close(); f.wait(); cmd=['ffmpeg','-v','error','-y','-f','image2pipe','-c:v','mjpeg','-framerate',str(IPS),'-i','-','-i',str(o),'-filter_complex',f'[0:v]scale=out_color_matrix=bt709:out_range=tv,format=yuv420p,setsar=1,settb=1/{IPS},setpts=N[a];[1:v]trim=start_frame={n},setsar=1,settb=1/{IPS},setpts=N[b];[a][b]concat=n=2:v=1[v]','-i',str(w),'-map','[v]','-map','2:a','-c:v','libx264','-preset','veryfast','-crf','18','-r',str(IPS),'-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:a','aac','-b:a','160k','-shortest','-movflags','+faststart',str(tmp)]; f=subprocess.Popen(cmd,stdin=subprocess.PIPE)
        rendu(ep,h,n,f.stdin.write); f.stdin.close(); assert f.wait()==0; tmp.rename(o); w.unlink()
    o.with_suffix('.json').write_text(json.dumps(dict(titre=ep['titre'],description=ep['description']+'\n\n'+CREDIT,hashtags=ep['hashtags'],commentaire=ep.get('commentaire',''),duree=round(ep['duree'],1),zone_sous_titres=[1240,1500,90,990],voix={'supertonic-3':'OpenRAIL-M'},episode=x.ep.name),ensure_ascii=False,indent=1),encoding='utf-8'); print(o,round(o.stat().st_size/1e6,1),'Mo')
if __name__=='__main__': main()

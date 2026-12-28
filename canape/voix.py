"""Voix Supertonic 3 (licence MIT pour le code, OpenRAIL-M pour le modèle) par sherpa-onnx."""
import sherpa_onnx as so, numpy as np
from pathlib import Path
D=Path.home()/'.cache/et-si/voix/sherpa-onnx-supertonic-3-tts-int8-2026-05-11'
_t=None
def tts():
    global _t
    if _t is None:
        s=so.OfflineTtsSupertonicModelConfig(*[str(D/f) for f in ('duration_predictor.int8.onnx','text_encoder.int8.onnx','vector_estimator.int8.onnx','vocoder.int8.onnx','tts.json','unicode_indexer.bin','voice.bin')])
        m=so.OfflineTtsModelConfig(); m.supertonic=s; m.num_threads=2
        _t=so.OfflineTts(so.OfflineTtsConfig(model=m))
    return _t
def dire(texte,sid,vitesse=1.0,pas=16):
    g=so.GenerationConfig(); g.sid=sid; g.speed=vitesse; g.num_steps=pas; g.extra={'lang':'fr'}
    a=tts().generate(texte,g); return np.array(a.samples,np.float32),a.sample_rate

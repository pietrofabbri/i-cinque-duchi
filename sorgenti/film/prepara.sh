#!/usr/bin/env bash
# Prepara una macchina vuota per fare i film. Si puo' rilanciare: salta cio' che c'e' gia'.
# Uso: source sorgenti/film/prepara.sh [cartella]
D="${1:-$HOME/film-lavoro}"
mkdir -p "$D"
# Senza questa riga i modelli passano da un sito che la rete non lascia aprire.
export HF_HUB_DISABLE_XET=1
[ -x "$D/v/bin/python" ] || python3 -m venv "$D/v"
. "$D/v/bin/activate"
# torch e torchaudio con versione fissa: con torch 2.16 VoxCPM non parte.
python -c "import voxcpm, faster_whisper, librosa, speechmos, num2words, skimage, PIL, mediapipe, torchaudio" 2>/dev/null ||
  pip install -q torch==2.12.1 torchaudio==2.11.0 voxcpm==2.0.3 mediapipe==1.5.0 speechmos onnxruntime soundfile faster-whisper librosa num2words pillow scipy scikit-image bpy
# servono solo a leggere un ritratto nuovo (sorgenti/figure/leggi.py)
ldconfig -p | grep -q libEGL.so.1 || { apt-get update -qq; apt-get install -y -qq libegl1 libgles2; } >/dev/null 2>&1
[ -s "$D/face_landmarker.task" ] || curl -sfo "$D/face_landmarker.task" https://storage.googleapis.com/mediapipe-models/face_landmarker/face_landmarker/float16/1/face_landmarker.task
python - <<'P'
from huggingface_hub import snapshot_download
for m in ("openbmb/VoxCPM2", "Systran/faster-whisper-small"):
    for prova in range(4):
        try:
            snapshot_download(m); print("pronto", m); break
        except Exception as e:
            print("riprovo", m, str(e)[:120])
P
command -v ffmpeg >/dev/null || echo "MANCA ffmpeg"
node -e "require('playwright')" 2>/dev/null || echo "MANCA playwright"

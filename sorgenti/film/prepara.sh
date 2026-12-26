#!/usr/bin/env bash
# Prepara una macchina vuota per fare i film. Si puo' rilanciare: salta cio' che c'e' gia'.
# Uso: source sorgenti/film/prepara.sh [cartella]
D="${1:-$HOME/film-lavoro}"
mkdir -p "$D"
# Senza questa riga i modelli passano da un sito che la rete non lascia aprire.
export HF_HUB_DISABLE_XET=1
[ -x "$D/v/bin/python" ] || python3 -m venv "$D/v"
. "$D/v/bin/activate"
python -c "import qwen_tts, faster_whisper, librosa, skimage, PIL, bpy" 2>/dev/null ||
  pip install -q qwen-tts soundfile faster-whisper librosa pillow scipy scikit-image bpy
python - <<'P'
from huggingface_hub import snapshot_download
for m in ("Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign", "Systran/faster-whisper-small"):
    for prova in range(4):
        try:
            snapshot_download(m); print("pronto", m); break
        except Exception as e:
            print("riprovo", m, str(e)[:120])
P
command -v ffmpeg >/dev/null || echo "MANCA ffmpeg"
node -e "require('playwright')" 2>/dev/null || echo "MANCA playwright"

import builtins
import os
from pathlib import Path

# A folder that holds the faster-whisper model (see the README), or a model name such as "large-v3".
MODEL = os.environ.get("WHISPER_MODEL", "").strip() or "large-v3"
LANGUAGE = "en"  # set to None to let the model detect the language

pd = dict(input["proto_data"] or {})
path = Path(str(pd.get("audio_path") or "").strip())
if not path.is_file():
    raise FileNotFoundError("audio_path not found: " + path.name)
# The speech model takes about 20 seconds to load, so it is loaded once and kept for later recordings.
model = getattr(builtins, "_meeting_whisper_model", None)
if model is None:
    from faster_whisper import WhisperModel
    model = WhisperModel(MODEL, device="cpu", compute_type="int8")
    builtins._meeting_whisper_model = model
segments, info = model.transcribe(str(path), language=LANGUAGE)
pd["transcription"] = {
    "text": " ".join(part.text.strip() for part in segments).strip(),
    "language": info.language,
    "audio_seconds": round(float(info.duration), 1),
    "provider": "faster-whisper, run on this computer",
}
output["body"] = pd

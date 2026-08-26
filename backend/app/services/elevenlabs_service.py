import os
import uuid
import types
from typing import Optional

OUTPUT_DIR = "outputs"
os.makedirs(OUTPUT_DIR, exist_ok=True)


def text_to_speech_eleven(text: str, voice_id: str, model_id: str = "eleven_multilingual_v2", output_format: str = "mp3_44100_128") -> str:
    """
    Convert `text` to speech using ElevenLabs API via the `elevenlabs` Python package.

    Returns: web-accessible path under `/outputs/` (e.g. `/outputs/<file>.mp3`).
    Requires environment variable `ELEVENLABS_API_KEY` to be set. Do NOT hardcode your API key in code.
    """

    api_key = os.environ.get("ELEVENLABS_API_KEY")
    if not api_key:
        raise RuntimeError("ELEVENLABS_API_KEY environment variable is not set")

    try:
        from elevenlabs.client import ElevenLabs
    except Exception as exc:
        raise RuntimeError("Missing `elevenlabs` package. Install it with `pip install elevenlabs`") from exc

    client = ElevenLabs(api_key=api_key)

    # Convert text to audio. SDK may return bytes-like or a file-like object.
    audio = client.text_to_speech.convert(
        text=text,
        voice_id=voice_id,
        model_id=model_id,
        output_format=output_format,
    )

    # Extract bytes from returned object. The SDK may return a generator
    data = None
    try:
        # generator (streaming) -> join all chunks
        if isinstance(audio, types.GeneratorType):
            parts = []
            for part in audio:
                if isinstance(part, (bytes, bytearray)):
                    parts.append(bytes(part))
                elif hasattr(part, 'read'):
                    parts.append(part.read())
                else:
                    # try to coerce
                    parts.append(bytes(part))
            data = b''.join(parts)
        elif hasattr(audio, "read"):
            data = audio.read()
        elif isinstance(audio, (bytes, bytearray)):
            data = bytes(audio)
        elif hasattr(audio, "content"):
            data = audio.content
    except Exception as exc:
        raise RuntimeError("Unable to retrieve audio bytes from ElevenLabs SDK response") from exc

    if not data:
        raise RuntimeError("Unable to retrieve audio bytes from ElevenLabs SDK response")

    filename = f"{uuid.uuid4().hex}.mp3"
    out_path = os.path.join(OUTPUT_DIR, filename)

    with open(out_path, "wb") as fh:
        fh.write(data)

    return f"/outputs/{filename}"

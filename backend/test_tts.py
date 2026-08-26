import os
import pytest

# This is an integration test that loads heavy TTS models. It is skipped by default
# to avoid blocking CI and local quick test runs. To run it, set the env var
# `RUN_TTS_INTEGRATION=1` before invoking pytest.

if not os.environ.get("RUN_TTS_INTEGRATION"):
    pytest.skip("Skipping heavy TTS integration test. Set RUN_TTS_INTEGRATION=1 to enable.", allow_module_level=True)

from TTS.api import TTS

print("Loading model...")

tts = TTS(
    model_name="tts_models/multilingual/multi-dataset/xtts_v2",
    gpu=False
)

print("Generating speech...")

tts.tts_to_file(
    text="Hello Ayush. Your Coqui TTS installation is working.",
    file_path="test.wav"
)

print("Done! Check test.wav")
import os
os.environ['COQUI_TOS_AGREED'] = '1'
from TTS.api import TTS
model_name = 'tts_models/multilingual/multi-dataset/xtts_v2'
print('model_name', model_name)
try:
    tts = TTS(model_name=model_name, progress_bar=False, gpu=False)
    print('loaded ok')
    print('multi_lingual', getattr(tts, 'is_multi_lingual', None))
    print('languages len', len(getattr(tts, 'languages', [])))
    print('languages sample', getattr(tts, 'languages', [])[:50])
    print('speakers len', len(getattr(tts, 'speakers', [])))
    print('speakers sample', getattr(tts, 'speakers', [])[:20])
except Exception as e:
    import traceback
    traceback.print_exc()

import os
os.environ['COQUI_TOS_AGREED'] = '1'
from TTS.api import TTS

candidates = [
    'tts_models/multilingual/multi-dataset/xtts_v2',
    'tts_models/multilingual/multi-dataset/xtts_v1.1',
    'tts_models/multilingual/multi-dataset/your_tts',
    'tts_models/multilingual/multi-dataset/bark'
]
for model in candidates:
    print('\n--- testing model:', model)
    try:
        tts = TTS(model_name=model, progress_bar=False, gpu=False)
        print('loaded ok for', model)
        print('has language arg:', 'language' in tts.tts_to_file.__code__.co_varnames)
        print('supported attrs:', [a for a in dir(tts) if a in ('languages','is_multi_lingual','is_multi_speaker','speakers')])
    except Exception as e:
        import traceback
        traceback.print_exc()

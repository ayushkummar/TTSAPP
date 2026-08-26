from TTS.api import TTS
from pprint import pprint

print('creating TTS instance for model listing')
tts = TTS(model_name='tts_models/en/ljspeech/tacotron2-DDC', progress_bar=False, gpu=False)
print('list_tts_models count?')
all_tts = tts.list_tts_models()
print(type(all_tts), len(all_tts) if hasattr(all_tts, '__len__') else 'no len')
print('first 40 tts models matching multilingual or hi/hindi:')
for name in all_tts:
    if 'multilingual' in name or 'hi' in name.lower() or 'hindi' in name.lower() or 'ind' in name.lower():
        print(name)
print('---\nlist_langs sample:')
print(tts.list_langs()[:200])
print('---\nmodels_dict keys sample:')
print(list(tts.models_dict.keys())[:200])

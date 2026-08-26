from TTS.api import TTS
model_name = 'tts_models/multilingual/multi-dataset/xtts_v2'
print('Loading model', model_name)
tts = TTS(model_name=model_name, progress_bar=False, gpu=False)
print('is_multi_lingual', getattr(tts, 'is_multi_lingual', None))
print('languages', getattr(tts, 'languages', None))
print('speakers', getattr(tts, 'speakers', None))
print('available languages count', len(getattr(tts, 'languages', [])) if getattr(tts, 'languages', None) else None)

from TTS.api import TTS
m = TTS()
models = m.list_models()
if hasattr(models, 'get_models'):
    print('\n'.join(models.get_models()))
else:
    print(models)

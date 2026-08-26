from TTS.api import TTS
print('starting')
model = 'tts_models/en/ljspeech/tacotron2-DDC'
tts = TTS(model_name=model, progress_bar=False, gpu=False)
print('tts ok')
models = tts.list_models()
print('models type:', type(models))
print('models repr:', repr(models)[:2000])
print('models dir:', [name for name in dir(models) if not name.startswith('_')])
print('models iter sample:')
try:
    for i, m in enumerate(models):
        if i < 100:
            print(i, m)
        else:
            break
except Exception as e:
    print('iter error', e)
print('models list_models attr:', getattr(models, 'list_models', None))

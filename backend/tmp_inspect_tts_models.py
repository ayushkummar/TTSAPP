from TTS.api import TTS
m = TTS()
models = m.list_models()
print('type', type(models))
print('dir snippet:', [n for n in dir(models) if 'model' in n.lower() or 'list' in n.lower() or 'get' in n.lower()][:100])
print('repr', repr(models))
if hasattr(models, 'models'):
    print('has models attr, len', len(models.models))
    print(models.models[:50])
if hasattr(models, 'list_models'):
    print('has list_models method')
    print(models.list_models()[:50])
if hasattr(models, 'get_models'):
    print('has get_models')
    print(models.get_models()[:50])

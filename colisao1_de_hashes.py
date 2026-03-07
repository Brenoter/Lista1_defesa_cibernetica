import hashlib
import json

REFERENCES = []

IMAGE1_PATH = r"D:\Material Estudos\Mestrado\Defesa Cibernética\Aula 01\Lista 1\Images\plane.jpeg"
IMAGE2_PATH = r"D:\Material Estudos\Mestrado\Defesa Cibernética\Aula 01\Lista 1\Images\ship.jpeg"

ALGOS = {
    'md5': hashlib.md5,
    'sha1': hashlib.sha1,
    'sha256': hashlib.sha256,
    'sha512': hashlib.sha512,
}

def hash_digest(path, algo):
    h = algo()
    with open(path, 'rb') as arquivo:
        for chunk in iter(lambda: arquivo.read(8192), b''):
            h.update(chunk)

    REFERENCES.append(h.hexdigest())
    return h.hexdigest()

def create_references():
    resultados = {
        IMAGE1_PATH: {},
        IMAGE2_PATH: {}
    }

    for name, algo in ALGOS.items():
        for path in (IMAGE1_PATH, IMAGE2_PATH):
            resultados[path][name] = hash_digest(path, algo)

    json_path = 'hashes.json'
    with open(json_path, 'w', encoding='utf-8') as f:
        json.dump(resultados, f, indent=4)

    return resultados

def hash_collision():
    for name, algo in ALGOS.items():
        digest1 = hash_digest(IMAGE1_PATH, algo)
        digest2 = hash_digest(IMAGE2_PATH, algo)

        if digest1 == digest2:
            print(f'\nArquivo 1: {name} {digest1} (COLISÃO ENCONTRADA!)')
            print(f'Arquivo 2: {name} {digest2} (COLISÃO ENCONTRADA!) \n')
        else:
            print(f'\nArquivo 1: {name} {digest1} (Nenhuma colisão encontrada.)')
            print(f'Arquivo 2: {name} {digest2} (Nenhuma colisão encontrada.) \n')

def __Main__():
    create_references()
    hash_collision()

__Main__()

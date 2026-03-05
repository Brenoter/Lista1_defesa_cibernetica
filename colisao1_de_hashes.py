import hashlib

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
    return h.hexdigest()

def hash_collision():
    for name in ALGOS:
        digest1 = hash_digest(IMAGE1_PATH, ALGOS[name])
        digest2 = hash_digest(IMAGE2_PATH, ALGOS[name])

        if digest1 == digest2:
            print(f'Arquivo 1: {name} {digest1} (COLISÃO ENCONTRADA!)')
            print(f'Arquivo 2: {name} {digest2} (COLISÃO ENCONTRADA!)')
        else:
            print(f'Arquivo 1: {name} {digest1} (Nenhuma colisão encontrada.)')
            print(f'Arquivo 2: {name} {digest2} (Nenhuma colisão encontrada.)')
    return

def __Main__():
    hash_digest(IMAGE1_PATH, ALGOS['md5'])
    hash_collision()
__Main__()
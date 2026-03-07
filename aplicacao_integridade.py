import hashlib
import json
import os

IMAGE1_PATH = r"D:\Material Estudos\Mestrado\Defesa Cibernética\Aula 01\Lista 1\Images\plane_comprometido.jpeg"
IMAGE2_PATH = r"D:\Material Estudos\Mestrado\Defesa Cibernética\Aula 01\Lista 1\Images\ship.jpeg"
JSON_LOG_PATH = 'log_hashes_comprometidos.json'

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


def hash_integrity():
    try:
        with open('hashes.json', 'r', encoding='utf-8') as f:
            stored = json.load(f)
    except FileNotFoundError:
        stored = {}

    compromised_log = {}

    for name, algo in ALGOS.items():
        for path in (IMAGE1_PATH, IMAGE2_PATH):
            digest = hash_digest(path, algo)
            filename = os.path.basename(path)

            match_found = any(
                algos.get(name) == digest
                for algos in stored.values()
            )

            if not match_found:
                print(f"!!!!!ARQUIVO COMPROMETIDO: {filename} / hash: {name}: {digest}!!!!!\n")
                compromised_log.setdefault(path, {})[name] = digest
            else:
                print(f'{filename}: / hash: {name}: {digest} (Integridade verificada.) \n')

    if compromised_log:
        try:
            with open(JSON_LOG_PATH, 'w', encoding='utf-8') as logf:
                json.dump(compromised_log, logf, indent=2, ensure_ascii=False)
            print(f"Hashes comprometidos registrados em {JSON_LOG_PATH}")
        except Exception as e:
            print(f"Erro ao gravar log de hashes comprometidos: {e}")

def __Main__():
    print('Resultado da analise das imagens:\n')
    hash_integrity()

__Main__()
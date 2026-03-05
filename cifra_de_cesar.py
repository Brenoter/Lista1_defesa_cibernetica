input = input("Digite a palavra a ser cifrada: ")
PALAVRA = input

def cifra_de_cesar(texto, chave):

    texto = PALAVRA
    chave = chave % 26
    resultado = []

    for letra in texto:

        if 'A' <= letra <= 'Z':
            base = ord('A')
        elif 'a' <= letra <= 'z':
            base = ord('a')
        else:
            resultado.append(letra)
            continue
        novo = (ord(letra) - base + chave) % 26 + base
        resultado.append(chr(novo))
    return ''.join(resultado)
print(f"A palavra é: {cifra_de_cesar(PALAVRA, 3)}")




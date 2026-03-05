PALAVRA = 'Paralelepipedo'
SENHA = "SALMAO"

def criptografar(palavra, chave):
    chave = chave % 26
    resultado = []

    for letra in palavra:
        base = ord('A')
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


def __Main__():
    palavra_criptografada = criptografar(PALAVRA, 3)
    palavra_descriptografada = criptografar(palavra_criptografada, -3)

    senha = input("Digite a senha: ")
    if senha == SENHA:
        print(f"Palavra: {palavra_descriptografada}")
    else:
        print(f"Palavra: {palavra_criptografada}")
__Main__()
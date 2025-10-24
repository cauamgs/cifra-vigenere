# ------------------------------------------------------------
# Cifra de Vigenère - UNIP | APS 2025
# Autores: Cauã Maciel Galvão da Silva, Jean Melo Rodrigues, Gustavo Graciano Machado, Pietro Gabriel Guedes, Lucas Januário de Oliveira, Larissa Aparecida Lemes, Wellington Ferraz
# Curso: Ciência da Computação
# ------------------------------------------------------------
# Este programa permite criptografar e descriptografar mensagens
# utilizando a Cifra de Vigenère, uma técnica clássica de criptografia
# polialfabética baseada em uma palavra-chave.
# ------------------------------------------------------------

def menu():
    print("=== Criptografia com a Cifra de Vigenère ===")
    print("1 - Criptografar")
    print("2 - Descriptografar")
    print("0 - Sair")
    opcao = input("Escolha uma opção: ")
    if opcao == "1":
        texto = input("Digite o texto a ser criptografado: ")
        chave = input("Digite a chave: ")
        print("\nTexto Criptografado:", criptografar(texto, chave))
    elif opcao == "2":
        texto_criptografado = input("Digite o texto a ser descriptografado: ")
        chave = input("Digite a chave: ")
        print("\nTexto Descriptografado:", descriptografar(texto_criptografado, chave)) 
    elif opcao == "0":
        print("Encerrando o programa...")
        exit()

def gerar_chave(texto, chave):
    chave = list(chave)
    if len(chave) == len(texto):
        return chave
    else:
        return (chave * (len(texto) // len(chave) + 1))[:len(texto)]


def criptografar(texto, chave):
    texto = texto.upper().replace(" ", "")
    chave = gerar_chave(texto, chave.upper())
    resultado = []

    for i in range(len(texto)):
        letra = chr(((ord(texto[i]) + ord(chave[i])) % 26) + ord('A'))
        resultado.append(letra)

    return "".join(resultado)

def descriptografar(texto_criptografado, chave):
    texto_criptografado = texto_criptografado.upper().replace(" ", "")
    chave = gerar_chave(texto_criptografado, chave.upper())
    resultado = []

    for i in range(len(texto_criptografado)):
        valor_cripto = ord(texto_criptografado[i]) - ord('A')
        valor_chave = ord(chave[i]) - ord('A')
        valor_original = (valor_cripto - valor_chave + 26) % 26
        
        letra = chr(valor_original + ord('A'))
        resultado.append(letra)

    return "".join(resultado)


if __name__ == "__main__":
    while True:
        menu()
        print("\n-----------------------------\n")
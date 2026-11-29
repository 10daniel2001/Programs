def replace_zenit_polar(text):
    pares = [('z', 'p'), ('e', 'o'), ('n', 'l'), ('i', 'a'), ('t', 'r')]

    tabela = {}
    for a, b in pares:
        # Troca nos dois sentidos, para minúsculas e maiúsculas
        tabela[ord(a)] = b
        tabela[ord(b)] = a
        tabela[ord(a.upper())] = b.upper()
        tabela[ord(b.upper())] = a.upper()

    return text.translate(tabela)


def main():
    frase = "Carlos daniel from brazil"
    frase = frase.title()

    words = frase.split()

    # Processar cada palavra usando o zenit polar
    palavras_codificadas = [replace_zenit_polar(word) for word in words]

    # Juntar todas as palavras codificadas em um só lugar
    frase_codificada = " ".join(palavras_codificadas)

    print("Original:", frase)
    print("Coded:", frase_codificada)


if __name__ == "__main__":
    main()
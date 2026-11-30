import os
import sys

DIRETORIO_ATUAL = os.path.dirname(os.path.abspath(__file__))
DIRETORIO_RAIZ = os.path.dirname(DIRETORIO_ATUAL)
DIRETORIO_SRC = os.path.join(DIRETORIO_RAIZ, "src")
sys.path.insert(0, DIRETORIO_SRC)

from automato import executar_automato


def carregar_casos_de_teste(caminho_arquivo):
    casos = []
    with open(caminho_arquivo, "r", encoding="utf-8") as arquivo:
        for linha in arquivo:
            linha_limpa = linha.strip()
            if not linha_limpa or linha_limpa.startswith("#"):
                continue

            partes = [p.strip() for p in linha_limpa.split("|")]
            palavra_bruta = partes[0]
            esperado = partes[1].lower()

            palavra = (
                "" if palavra_bruta.upper() in ("EPSILON", "Ε", "ε") else palavra_bruta
            )
            casos.append((palavra, esperado))
    return casos


def rodar_bateria_de_testes():
    caminho_palavras = os.path.join(DIRETORIO_ATUAL, "palavras.txt")
    casos = carregar_casos_de_teste(caminho_palavras)

    print("=" * 105)
    print(
        f"{'#':<3} | {'PALAVRA':<13} | {'ESPERADO':<8} | {'OBTIDO':<8} | {'BATEU?':<7} | {'CAMINHO DE ESTADOS'}"
    )
    print("-" * 105)

    acertos = 0

    for indice, (palavra, esperado) in enumerate(casos, start=1):
        obtido, caminho = executar_automato(palavra, detalhado=False)
        bateu = obtido == esperado

        if bateu:
            acertos += 1
            status_str = "SIM"
        else:
            status_str = "NAO"

        palavra_exibicao = palavra if palavra != "" else "ε (vazia)"
        caminho_str = " -> ".join(caminho)

        print(
            f"{indice:<3} | {palavra_exibicao:<13} | {esperado:<8} | {obtido:<8} | {status_str:<7} | {caminho_str}"
        )

    print("-" * 105)
    print(f"Total: {acertos}/{len(casos)} testes passaram.")
    print("=" * 105)


if __name__ == "__main__":
    rodar_bateria_de_testes()

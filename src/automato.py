import sys

# 1. DEFINIÇÃO FORMAL DO AUTÔMATO: M = (Q, Sigma, delta, q0, F)

# Conjunto de Estados (Q)
Q = {"q0", "q1", "q2", "q3", "q4", "poco"}

# Alfabeto (Sigma)
Sigma = {"0", "1", "2", "3", "4", "5", "6", "7", "8", "9"}

# Estado Inicial (q0)
q0 = "q0"

# Conjunto de Estados Finais (F)
F = {"q4"}

# Significado formal de cada estado (quantos dígitos da senha já casaram)
SIGNIFICADO_ESTADOS = {
    "q0": "0 dígitos casados (prefixo vazio)",
    "q1": '1 dígito casado   (sufixo "1")',
    "q2": '2 dígitos casados (sufixo "12")',
    "q3": '3 dígitos casados (sufixo "121")',
    "q4": '4 dígitos casados (sufixo "1213" - SENHA COMPLETA)',
    "poco": "ERRO (símbolo fora do alfabeto)",
}

# Função de Transição (delta : Q x Sigma -> Q)
# Inicializamos todas as transições de q0..q4 levando para 'q0' e todas as transições de 'poco' permanecendo em 'poco'.
delta = {
    "q0": {s: "q0" for s in Sigma},
    "q1": {s: "q0" for s in Sigma},
    "q2": {s: "q0" for s in Sigma},
    "q3": {s: "q0" for s in Sigma},
    "q4": {s: "q0" for s in Sigma},
    "poco": {s: "poco" for s in Sigma},
}

# Preenchimento explícito das transições de avanço e recuo (Janela de Sufixo)
# A partir de q0 ('nada útil'):
delta["q0"]["1"] = "q1"

# A partir de q1 (sufixo '1'):
delta["q1"]["1"] = "q1"  # Continua tendo '1' como último dígito
delta["q1"]["2"] = "q2"  # Casou '12'

# A partir de q2 (sufixo '12'):
delta["q2"]["1"] = "q3"  # Casou '121'

# A partir de q3 (sufixo '121'):
delta["q3"]["1"] = "q1"  # Sufixo vira '1211' -> maior prefixo útil é '1'
delta["q3"]["2"] = "q2"  # Sufixo vira '1212' -> maior prefixo útil é '12' (caso 121213)
delta["q3"]["3"] = "q4"  # Casou '1213' (Estado Final!)

# A partir de q4 (sufixo '1213'):
delta["q4"]["1"] = "q1"  # Se continuar digitando '1', inicia novo casamento


# 2. EXECUÇÃO DO AUTÔMATO (SÍMBOLO POR SÍMBOLO)


def executar_automato(palavra, detalhado=True):
    """
    Executa o AFD símbolo por símbolo sobre a palavra de entrada.
    Retorna uma tupla: (resultado_str, caminho_lista)
    """
    estado_atual = q0
    caminho = [estado_atual]

    texto_palavra = palavra if palavra != "" else "ε (vazia)"

    if detalhado:
        print("=" * 65)
        print(f"Palavra de entrada: {texto_palavra}")
        print(
            f"Estado inicial    : {estado_atual} -> {SIGNIFICADO_ESTADOS[estado_atual]}"
        )
        print("-" * 65)

    if palavra == "" and detalhado:
        print("Nenhum dígito lido (palavra vazia permanece no estado inicial).")

    # Leitura símbolo a símbolo, da esquerda para a direita
    for passo, simbolo in enumerate(palavra, start=1):
        estado_anterior = estado_atual

        if simbolo not in Sigma:
            # Símbolo fora do alfabeto vai para o estado de erro (poço)
            estado_atual = "poco"
        else:
            estado_atual = delta[estado_atual][simbolo]

        caminho.append(estado_atual)

        if detalhado:
            print(
                f"Passo {passo:02d} | Leu '{simbolo}': {estado_anterior:4s} -> {estado_atual:4s} "
                f"| {SIGNIFICADO_ESTADOS[estado_atual]}"
            )

    resultado = "aceita" if estado_atual in F else "rejeita"
    caminho_str = " -> ".join(caminho)

    if detalhado:
        print("-" * 65)
        print(f"Caminho de estados: {caminho_str}")
        status_fechadura = (
            "FECHADURA ABERTA" if resultado == "aceita" else "FECHADURA TRAVADA"
        )
        print(f"Veredito final    : {resultado.upper()} ({status_fechadura})")
        print("=" * 65 + "\n")

    return resultado, caminho


# 3. INTERFACE DE TERMINAL

if __name__ == "__main__":

    if len(sys.argv) > 1:
        for arg in sys.argv[1:]:
            palavra_arg = "" if arg in ("epsilon", "ε", "vazia") else arg
            executar_automato(palavra_arg, detalhado=True)
    else:

        print("=================================================================")
        print("  TEMA 5: FECHADURA COM SENHA  ")
        print("=================================================================")
        print(
            "Digite uma sequência de dígitos inteiros positivos e pressione ENTER para testar."
        )
        print("Para testar a palavra vazia (ε), apenas pressione ENTER.")
        print("Digite 'sair' para encerrar o programa.\n")

        while True:
            try:
                entrada = input("Sequência > ")
            except (EOFError, KeyboardInterrupt):
                print("\nEncerrando programa.")
                break

            if entrada.strip().lower() == "sair":
                print("Encerrando programa.")
                break

            executar_automato(entrada, detalhado=True)

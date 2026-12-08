import random
import requests

# =========================
# CONFIGURAÇÃO DA LOTOFÁCIL
# =========================

TODAS = set(range(1, 26))

MOLDURA = {1, 2, 3, 4, 5, 6, 10, 11, 15, 16, 20, 21, 22, 23, 24, 25}
PRIMOS = {2, 3, 5, 7, 11, 13, 17, 19, 23}
MULTIPLOS_3 = {3, 6, 9, 12, 15, 18, 21, 24}
FIBONACCI = {1, 2, 3, 5, 8, 13, 21}

# =========================
# PARÂMETROS DO JOGO
# =========================

QTD_DEZENAS = 15
QTD_IMPARES = 8
QTD_PARES = 7
QTD_REPETIDAS = 10
QTD_MOLDURA = 9
QTD_PRIMOS = 5
QTD_MULTIPLOS_3 = 4
QTD_FIBONACCI = 3

# =========================
# API - ÚLTIMO RESULTADO
# =========================

def obter_ultimo_resultado():
    url = "https://servicebus2.caixa.gov.br/portaldeloterias/api/lotofacil"

    response = requests.get(url, timeout=20)
    response.raise_for_status()

    dados = response.json()

    ultimo_resultado = {int(n) for n in dados["listaDezenas"]}

    if len(ultimo_resultado) != 15 or not ultimo_resultado.issubset(TODAS):
        raise ValueError("Resultado inválido recebido da API.")

    print(f"Concurso: {dados['numero']}")
    print(f"Data: {dados['dataApuracao']}")
    print(f"Último resultado: {sorted(ultimo_resultado)}")
    print("-" * 40)

    return ultimo_resultado

# Quantos jogos deseja gerar
QUANTIDADE_JOGOS = 20


def contar_impares(jogo):
    return sum(1 for n in jogo if n % 2 != 0)


def contar_pares(jogo):
    return sum(1 for n in jogo if n % 2 == 0)


def contar_repetidas(jogo, ultimo_resultado):
    return len(set(jogo) & set(ultimo_resultado))


def contar_moldura(jogo):
    return len(set(jogo) & MOLDURA)


def contar_primos(jogo):
    return len(set(jogo) & PRIMOS)


def contar_multiplos_3(jogo):
    return len(set(jogo) & MULTIPLOS_3)


def contar_fibonacci(jogo):
    return len(set(jogo) & FIBONACCI)


def jogo_valido(jogo, ultimo_resultado):
    jogo_set = set(jogo)

    if len(jogo_set) != QTD_DEZENAS:
        return False

    if contar_impares(jogo_set) != QTD_IMPARES:
        return False

    if contar_pares(jogo_set) != QTD_PARES:
        return False

    if contar_repetidas(jogo_set, ultimo_resultado) != QTD_REPETIDAS:
        return False

    if contar_moldura(jogo_set) != QTD_MOLDURA:
        return False

    if contar_primos(jogo_set) != QTD_PRIMOS:
        return False

    if contar_multiplos_3(jogo_set) != QTD_MULTIPLOS_3:
        return False

    if contar_fibonacci(jogo_set) != QTD_FIBONACCI:
        return False

    return True


def gerar_jogo(ultimo_resultado, max_tentativas=200000):
    lista_todas = list(TODAS)

    for _ in range(max_tentativas):
        jogo = sorted(random.sample(lista_todas, QTD_DEZENAS))
        if jogo_valido(jogo, ultimo_resultado):
            return jogo

    return None


def gerar_varios_jogos(qtd_jogos, ultimo_resultado):
    jogos = set()
    tentativas_totais = 0
    max_tentativas_totais = 2000000

    while len(jogos) < qtd_jogos and tentativas_totais < max_tentativas_totais:
        jogo = gerar_jogo(ultimo_resultado, max_tentativas=50000)
        tentativas_totais += 1

        if jogo:
            jogos.add(tuple(jogo))

    return [list(j) for j in sorted(jogos)]


def mostrar_resumo(jogo, ultimo_resultado):
    jogo_set = set(jogo)
    print(f"Jogo: {jogo}")
    print(f"Ímpares: {contar_impares(jogo_set)}")
    print(f"Pares: {contar_pares(jogo_set)}")
    print(f"Repetidas: {contar_repetidas(jogo_set, ultimo_resultado)}")
    print(f"Moldura: {contar_moldura(jogo_set)}")
    print(f"Primos: {contar_primos(jogo_set)}")
    print(f"Múltiplos de 3: {contar_multiplos_3(jogo_set)}")
    print(f"Fibonacci: {contar_fibonacci(jogo_set)}")
    print("-" * 40)


if __name__ == "__main__":

    try:
        ULTIMO_RESULTADO = obter_ultimo_resultado()
    except (requests.RequestException, ValueError, KeyError, TypeError) as erro:
        print(f"Erro ao consultar a API da CAIXA: {erro}")
        raise SystemExit(1)

    jogos = gerar_varios_jogos(QUANTIDADE_JOGOS, ULTIMO_RESULTADO)

    if not jogos:
        print("Nenhum jogo encontrado com esses parâmetros.")
    else:
        print(f"Foram gerados {len(jogos)} jogo(s):\n")
        for jogo in jogos:
            mostrar_resumo(jogo, ULTIMO_RESULTADO)


LIMITE_ENERGIA_BAIXA = 50
LIMITE_CONSUMO_ALTO = 65


def criar_estado_atual(energia, consumo, reserva, geracao):
    return {
        "energia": energia,
        "consumo": consumo,
        "reserva": reserva,
        "geracao": geracao,
    }


def criar_series_temporais():
    return {
        "historico_vento": [8, 10, 12],
        "historico_energia_eolica": [20, 25, 30],
        "historico_consumo": [65, 68, 70, 72],
    }


def criar_hierarquia_sistemas():
    return {
        "sistema_energetico": {
            "solar": {"essencial": False, "ativo": True, "consumo": 0},
            "eolico": {"essencial": False, "ativo": True, "consumo": 0},
        },
        "suporte_a_vida": {
            "oxigenio": {"essencial": True, "ativo": True, "consumo": 20},
            "agua": {"essencial": True, "ativo": True, "consumo": 15},
        },
        "conforto": {
            "iluminacao_externa": {"essencial": False, "ativo": True, "consumo": 10},
            "entretenimento": {"essencial": False, "ativo": True, "consumo": 8},
        },
    }


def navegar_hierarquia(sistemas, nivel=0):
    recuo = "    " * nivel

    for nome, conteudo in sistemas.items():
        if isinstance(conteudo, dict) and "ativo" not in conteudo:
            print(f"{recuo}- {nome}")
            navegar_hierarquia(conteudo, nivel + 1)
        else:
            tipo = "ESSENCIAL" if conteudo["essencial"] else "não essencial"
            status = "ligado" if conteudo["ativo"] else "DESLIGADO"
            print(f"{recuo}- {nome} ({tipo}) | {status} | consumo={conteudo['consumo']}")


def aplicar_regras_decisao(estado):
    energia = estado["energia"]
    consumo = estado["consumo"]
    acoes = []

    if energia < LIMITE_ENERGIA_BAIXA:
        acoes.append("ALERTA: reduzir consumo")

    if energia < LIMITE_ENERGIA_BAIXA and consumo > LIMITE_CONSUMO_ALTO:
        acoes.append("ativar modo economia")

    if energia < 20 or consumo > 90:
        acoes.append("ALERTA CRÍTICO: situação de emergência energética")

    if not acoes:
        acoes.append("OK: operação normal")

    return acoes


def priorizar_desligamentos(sistemas, energia_disponivel):
    desligados = []

    nao_essenciais = []
    for grupo in sistemas.values():
        for nome, info in grupo.items():
            if not info["essencial"] and info["ativo"]:
                nao_essenciais.append((nome, info))

    nao_essenciais.sort(key=lambda item: item[1]["consumo"], reverse=True)

    while calcular_consumo_total(sistemas) > energia_disponivel and nao_essenciais:
        nome, info = nao_essenciais.pop(0)
        info["ativo"] = False
        desligados.append(nome)

    return desligados


def calcular_consumo_total(sistemas):
    total = 0
    for grupo in sistemas.values():
        for info in grupo.values():
            if info["ativo"]:
                total += info["consumo"]
    return total


def calcular_coeficientes_regressao(valores_x, valores_y):
    n = len(valores_x)
    if n == 0 or n != len(valores_y):
        raise ValueError("As listas x e y devem ter o mesmo tamanho (>0).")

    soma_x = sum(valores_x)
    soma_y = sum(valores_y)
    soma_xy = sum(x * y for x, y in zip(valores_x, valores_y))
    soma_x2 = sum(x * x for x in valores_x)

    denominador = n * soma_x2 - soma_x * soma_x
    if denominador == 0:
        raise ValueError("Não é possível ajustar a reta (variação de x nula).")

    a = (n * soma_xy - soma_x * soma_y) / denominador
    b = (soma_y - a * soma_x) / n
    return a, b


def prever_valor(valor_entrada, a, b):
    return a * valor_entrada + b


def analisar_uso_energia(estado):
    geracao = estado["geracao"]
    consumo = estado["consumo"]
    reserva = estado["reserva"]

    if consumo > geracao:
        deficit = consumo - geracao
        return {
            "situacao": "ALERTA: consumo maior que geração",
            "acao": f"usar {deficit} unidades da reserva (reserva atual: {reserva})",
        }
    elif geracao > consumo:
        excedente = geracao - consumo
        return {
            "situacao": "SUGESTÃO: armazenar energia excedente",
            "acao": f"armazenar {excedente} unidades na reserva",
        }
    else:
        return {
            "situacao": "EQUILÍBRIO: geração igual ao consumo",
            "acao": "manter operação atual",
        }


def imprimir_titulo(texto):
    print("\n" + "=" * 60)
    print(texto)
    print("=" * 60)


def cenario_hierarquia():
    imprimir_titulo("1) HIERARQUIA DOS SISTEMAS DA COLÔNIA")
    sistemas = criar_hierarquia_sistemas()
    navegar_hierarquia(sistemas)
    print(f"\nConsumo total dos sistemas ativos: {calcular_consumo_total(sistemas)}")


def cenario_motor_de_regras():
    imprimir_titulo("2) MOTOR DE REGRAS (DECISÕES)")

    exemplos = [
        criar_estado_atual(energia=40, consumo=70, reserva=100, geracao=60),
        criar_estado_atual(energia=80, consumo=50, reserva=120, geracao=90),
        criar_estado_atual(energia=15, consumo=95, reserva=30, geracao=40),
    ]

    for estado in exemplos:
        acoes = aplicar_regras_decisao(estado)
        print(f"\nEntrada: energia={estado['energia']}, consumo={estado['consumo']}")
        print(f"Saída:   {' | '.join(acoes)}")


def cenario_priorizacao():
    imprimir_titulo("3) PRIORIZAÇÃO EM CASO DE ESCASSEZ")
    sistemas = criar_hierarquia_sistemas()
    energia_disponivel = 40

    print(f"Energia disponível: {energia_disponivel}")
    print(f"Consumo total inicial: {calcular_consumo_total(sistemas)}")

    desligados = priorizar_desligamentos(sistemas, energia_disponivel)

    print(f"\nSubsistemas desligados (não essenciais): {desligados}")
    print(f"Consumo total final: {calcular_consumo_total(sistemas)}")
    print("\nHierarquia após priorização (essenciais permanecem ligados):")
    navegar_hierarquia(sistemas)


def cenario_previsao():
    imprimir_titulo("4) PREVISÃO POR REGRESSÃO LINEAR (manual)")

    series = criar_series_temporais()
    vento = series["historico_vento"]
    energia = series["historico_energia_eolica"]

    a, b = calcular_coeficientes_regressao(vento, energia)
    print(f"Dados históricos -> vento: {vento} | energia: {energia}")
    print(f"Modelo ajustado:  energia = {a:.2f} * vento + ({b:.2f})")

    for vento_teste in [11, 13, 15]:
        previsao = prever_valor(vento_teste, a, b)
        print(f"  vento = {vento_teste}  ->  previsão de energia ≈ {previsao:.1f}")


def cenario_analise_energia():
    imprimir_titulo("5) ANÁLISE DE USO DE ENERGIA")

    exemplos = [
        criar_estado_atual(energia=50, consumo=80, reserva=100, geracao=60),
        criar_estado_atual(energia=70, consumo=40, reserva=90, geracao=75),
        criar_estado_atual(energia=60, consumo=60, reserva=80, geracao=60),
    ]

    for estado in exemplos:
        resultado = analisar_uso_energia(estado)
        print(f"\nEntrada: geração={estado['geracao']}, consumo={estado['consumo']}, "
              f"reserva={estado['reserva']}")
        print(f"Situação: {resultado['situacao']}")
        print(f"Ação:     {resultado['acao']}")


def main():
    print("SISTEMA INTEGRADO DE GERENCIAMENTO INTELIGENTE DA COLÔNIA")
    print("Demonstração automática de todos os módulos")

    cenario_hierarquia()
    cenario_motor_de_regras()
    cenario_priorizacao()
    cenario_previsao()
    cenario_analise_energia()

    imprimir_titulo("FIM DA DEMONSTRAÇÃO")


if __name__ == "__main__":
    main()

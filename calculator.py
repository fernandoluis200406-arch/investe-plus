
def calcular_juros_compostos(
    aporte_inicial,
    aporte_mensal,
    taxa,
    periodicidade,
    periodo,
    unidade_periodo
):
    # Validar os valores recebidos
    if aporte_inicial < 0 or aporte_mensal < 0 or taxa < 0:
        raise ValueError("Os valores não podem ser negativos.")

    if periodicidade not in ("mensal", "anual"):
        raise ValueError("Periodicidade inválida.")

    if unidade_periodo not in ("meses", "anos"):
        raise ValueError("Unidade de período inválida.")

    if not isinstance(periodo, int) or periodo <= 0:
        raise ValueError("O período deve ser um inteiro positivo.")

    # Converter a taxa percentual para decimal
    taxa_decimal = taxa / 100

    # Converter a taxa anual para uma taxa mensal equivalente
    if periodicidade == "anual":
        taxa_mensal = (1 + taxa_decimal) ** (1 / 12) - 1
    else:
        taxa_mensal = taxa_decimal

    # Converter o período para meses
    meses = periodo * 12 if unidade_periodo == "anos" else periodo

    # Inicializar os valores
    saldo = aporte_inicial
    total_investido = aporte_inicial
    historico = []

    # Calcular a evolução mês a mês
    for mes in range(1, meses + 1):

        rendimento = saldo * taxa_mensal

        saldo += rendimento

        # O aporte é realizado ao final de cada mês
        saldo += aporte_mensal
        total_investido += aporte_mensal

        historico.append({
            "mes": mes,
            "rendimento": round(rendimento, 2),
            "aporte": round(aporte_mensal, 2),
            "saldo": round(saldo, 2)
        })

    # Calcular os juros acumulados
    juros_acumulados = saldo - total_investido

    return {
        "total_investido": round(total_investido, 2),
        "juros_acumulados": round(juros_acumulados, 2),
        "patrimonio_final": round(saldo, 2),
        "taxa_mensal": round(taxa_mensal * 100, 6),
        "historico": historico
    }

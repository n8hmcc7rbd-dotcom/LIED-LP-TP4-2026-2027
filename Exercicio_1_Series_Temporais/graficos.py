def desenhar_grafico(eixo, serie, tipo):
    # Limpa o desenho anterior quando muda a série ou o tipo de gráfico.
    eixo.clear()

    # As chaves são os anos. Cada valor tem de acompanhar o respetivo ano.
    anos = sorted(serie)
    valores = []

    for ano in anos:
        valores.append(serie[ano])

    if tipo == "Evolução temporal":
        eixo.plot(anos, valores, color="#14648A",
                  linewidth=2, marker=".", markersize=4)

        eixo.set_xlabel("Ano")
        eixo.set_ylabel("Milhões de euros")

    else:
        # Cada barra conta os anos cujo valor pertence ao intervalo.
        eixo.hist(valores, bins=10, color="#16786C",
                  edgecolor="white")

        eixo.set_xlabel("Valor anual (milhões de euros)")
        eixo.set_ylabel("Número de anos")

    eixo.set_axisbelow(True)
    eixo.grid(axis="y", alpha=0.25)
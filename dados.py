import csv


# Lê os dados do ficheiro CSV.
def ler_csv(caminho, codificacao):

    with open(caminho, "r", encoding=codificacao,
              newline="") as ficheiro:

        leitor = csv.DictReader(ficheiro, delimiter=";")

        return list(leitor)


# Permite a leitura de ficheiros com diferentes codificações.
def carregar_dados(caminho):

    try:
        return ler_csv(caminho, "utf-8-sig")

    except UnicodeDecodeError:
        return ler_csv(caminho, "latin-1")

   # Organiza os dados por indicador e por ano.
def organizar_series(registos):

    series = {}

    for registo in registos:

        indicador = registo["Designação da série (PT)"]
        ano = int(registo["Período de referência"][:4])
        valor = float(registo["Valor"])

        # Cria um dicionário para cada novo indicador.
        if indicador not in series:
            series[indicador] = {}

        # Associa o valor ao respetivo ano.
        series[indicador][ano] = valor

    return series 

# Calcula os indicadores estatísticos de uma série temporal.
def calcular_estatisticas(serie):

    valores = serie.values()

    media = sum(valores) / len(valores)

    minimo = min(valores)

    maximo = max(valores)

    return media, minimo, maximo
"""TP4 — Exercício 1. Análise do PIB e das componentes da despesa."""

import csv
import tkinter as tk
from pathlib import Path
from tkinter import filedialog, messagebox, ttk

from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

import dados
import graficos


series = {}


def formatar(valor):
    """Apresenta três casas decimais e separa os milhares por espaços."""
    return f"{valor:,.3f}".replace(",", " ").replace(".", ",")


def atualizar_janela(evento=None):
    """Atualiza as estatísticas e o gráfico com a mesma série."""

    indicador = lista_indicadores.get()
    serie = series[indicador]

    media, minimo, maximo = dados.calcular_estatisticas(serie)

    texto_periodo.config(
        text=f"{min(serie)} a {max(serie)}  ·  {len(serie)} anos  ·  Milhões de euros"
    )

    texto_resultados.config(
        text=f"Média: {formatar(media)}     Mínimo: {formatar(minimo)}     "
             f"Máximo: {formatar(maximo)}"
    )

    graficos.desenhar_grafico(eixo, serie, lista_graficos.get())

    canvas.draw()

def exportar_resultados():
    """Permite escolher onde guardar os resultados da análise."""

    caminho = filedialog.asksaveasfilename(
        title="Guardar resultados",
        initialfile="analise.txt",
        defaultextension=".txt",
        filetypes=[("Ficheiros de texto", "*.txt")]
    )

    # Termina a função caso o utilizador cancele.
    if not caminho:
        return
    # Garante que os resultados são guardados num ficheiro de texto.
    if Path(caminho).suffix.lower() != ".txt":
        messagebox.showwarning(
            "Extensão inválida",
            "Escolhe um nome terminado em .txt."
        )
        return
    
    # Obtém o indicador selecionado e os respetivos dados.
    indicador = lista_indicadores.get()
    serie = series[indicador]

    # Calcula as estatísticas da série.
    media, minimo, maximo = dados.calcular_estatisticas(serie)

    # Escreve os resultados no ficheiro de texto.
    try:
        with open(caminho, "w", encoding="utf-8") as ficheiro:

            ficheiro.write(f"Indicador: {indicador}\n")
            ficheiro.write("Fonte: Banco de Portugal (BPstat)\n")
            ficheiro.write("Unidade: milhões de euros\n")
            ficheiro.write(f"Período: {min(serie)} a {max(serie)}\n")
            ficheiro.write(f"Número de anos: {len(serie)}\n\n")

            ficheiro.write(f"Média: {formatar(media)}\n")
            ficheiro.write(f"Mínimo: {formatar(minimo)}\n")
            ficheiro.write(f"Máximo: {formatar(maximo)}\n\n")

            # Apresenta os valores por ordem cronológica.
            ficheiro.write("Ano\tValor (milhões de euros)\n")

            for ano in sorted(serie):
                ficheiro.write(f"{ano}\t{formatar(serie[ano])}\n")

    except OSError:
        messagebox.showerror(
            "Erro de escrita",
            "Não foi possível guardar o ficheiro."
        )
        return

    messagebox.showinfo(
        "Exportação concluída",
        "Resultados guardados com sucesso."
    )
    

def selecionar_ficheiro():
    """Mantém a análise anterior se o utilizador cancelar ou a leitura falhar."""

    global series

    caminho = filedialog.askopenfilename(
        title="Selecionar ficheiro CSV",
        filetypes=[("Ficheiros CSV", "*.csv")]
    )

    if not caminho:
        return

    try:
        registos = dados.carregar_dados(caminho)
        novas_series = dados.organizar_series(registos)

    except (OSError, ValueError, KeyError, TypeError, csv.Error):
        messagebox.showerror(
            "Erro de leitura",
            "Verifica o ficheiro CSV do BPstat."
        )
        return

    if not novas_series:
        messagebox.showwarning(
            "Ficheiro vazio",
            "Não há registos para analisar."
        )
        return

    series = novas_series

    texto_ficheiro.config(text=Path(caminho).name)

    lista_indicadores["values"] = list(series.keys())
    lista_indicadores.current(0)

    # Só mostramos o painel quando existem dados disponíveis.
    painel.pack(fill="both", expand=True, padx=20, pady=10)

    atualizar_janela()
    
    # Ativa a exportação após carregar os dados.
    botao_exportar.config(state="normal")


# Janela principal e seleção do ficheiro.
janela = tk.Tk()

janela.title("Análise do PIB Português")
janela.minsize(800, 115)

titulo = ttk.Label(
    janela,
    text="PIB e componentes da despesa",
    font=("Arial", 17, "bold")
)

titulo.pack(pady=(15, 8))


barra = ttk.Frame(janela)
barra.pack(fill="x", padx=20, pady=5)

ttk.Button(
    barra,
    text="Selecionar ficheiro CSV",
    command=selecionar_ficheiro
).pack(side="left")

ttk.Button(
    barra,
    text="Fechar",
    command=janela.destroy
).pack(side="right")

# Botão para exportar os resultados da análise.
botao_exportar = ttk.Button(
    barra,
    text="Exportar resultados",
    command=exportar_resultados,
    state="disabled"
)
botao_exportar.pack(side="right", padx=10)

texto_ficheiro = ttk.Label(
    barra,
    text="Nenhum ficheiro selecionado"
)

texto_ficheiro.pack(side="left", padx=12)


# O painel agrupa as opções, as estatísticas e o gráfico.
painel = ttk.Frame(janela)

opcoes = ttk.Frame(painel)
opcoes.pack(fill="x")


# Lista dos tipos de gráfico.
lista_graficos = ttk.Combobox(
    opcoes,
    state="readonly",
    width=20
)

lista_graficos["values"] = ("Evolução temporal", "Histograma")

lista_graficos.current(0)
lista_graficos.pack(side="right")


# Lista dos indicadores económicos.
lista_indicadores = ttk.Combobox(
    opcoes,
    state="readonly"
)

lista_indicadores.pack(
    side="left",
    fill="x",
    expand=True,
    padx=(0, 10)
)


# Qualquer mudança de seleção atualiza a janela.
lista_indicadores.bind(
    "<<ComboboxSelected>>",
    atualizar_janela
)

lista_graficos.bind(
    "<<ComboboxSelected>>",
    atualizar_janela
)


# Apresentação das estatísticas.
texto_periodo = ttk.Label(painel)
texto_periodo.pack(pady=(12, 4))

texto_resultados = ttk.Label(
    painel,
    font=("Arial", 11, "bold")
)

texto_resultados.pack(pady=(0, 10))


# Área de desenho reutilizada em cada seleção.
figura = Figure(
    figsize=(8, 3.4),
    dpi=100,
    layout="constrained"
)

eixo = figura.add_subplot()

canvas = FigureCanvasTkAgg(figura, master=painel)

canvas.get_tk_widget().pack(
    fill="both",
    expand=True
)


janela.mainloop()
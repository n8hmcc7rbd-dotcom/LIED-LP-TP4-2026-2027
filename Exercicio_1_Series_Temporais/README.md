# Exercício 1 — Séries Temporais Macroeconómicas

## Descrição

Neste exercício foi desenvolvida uma aplicação em Python que permite
analisar a evolução do Produto Interno Bruto (PIB) português e das
principais componentes da despesa, através de uma interface gráfica
desenvolvida com a biblioteca Tkinter.

Os dados utilizados foram obtidos através do portal BPstat do Banco
de Portugal e correspondem a valores anuais a preços correntes,
expressos em milhões de euros.

## Funcionalidades

- Importação de dados através de ficheiros CSV.
- Seleção do indicador macroeconómico a analisar.
- Apresentação do período temporal disponível.
- Cálculo da média, do mínimo e do máximo.
- Representação gráfica da evolução temporal.
- Representação gráfica através de histogramas.
- Exportação dos resultados para ficheiros de texto.
- Tratamento de erros durante a leitura e escrita de ficheiros.

## Indicadores analisados

- Produto Interno Bruto (PIB)
- Consumo privado
- Consumo público
- Formação bruta de capital
- Exportações de bens e serviços
- Importações de bens e serviços

## Organização dos ficheiros

| Ficheiro | Descrição |
|---|---|
| main.py | Interface gráfica e controlo da aplicação. |
| dados.py | Leitura, organização e tratamento estatístico dos dados. |
| graficos.py | Construção dos gráficos. |
| pib_portugal.csv | Dados macroeconómicos utilizados na análise. |

## Bibliotecas utilizadas

- Tkinter
- Matplotlib
- CSV
- Pathlib

## Instruções de utilização

1. Ter o Python 3 instalado, com suporte para Tkinter.
2. Instalar a biblioteca Matplotlib, caso seja necessário.
3. Executar o ficheiro `main.py`.
4. Selecionar o ficheiro `pib_portugal.csv`.
5. Escolher o indicador pretendido.
6. Selecionar o tipo de gráfico.
7. Utilizar o botão "Exportar resultados" para guardar a análise
   num ficheiro de texto.

## Fonte dos dados

[Banco de Portugal — BPstat](https://bpstat.bportugal.pt/dominios/11)

Domínio de dados — PIB na ótica da despesa.

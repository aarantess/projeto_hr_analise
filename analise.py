"""
Projeto: Visualização de Dados e Business Intelligence - Módulo 1
Análise Exploratória de Dados (EDA) - Base HR (FreeSQL)

Este script lê os arquivos query_01.csv e query_02.csv (exportados do
FreeSQL) e realiza:
  - Estatísticas descritivas (média, mediana, mínimo, máximo)
  - Comparação de salários por departamento e por cargo
  - Distribuição geográfica dos funcionários
  - Gráficos: histograma e boxplot dos salários

Como executar:
    pip install pandas matplotlib
    python analise.py

Os gráficos gerados são salvos na pasta "graficos/".
"""

import pandas as pd
import matplotlib.pyplot as plt
import os

# ---------------------------------------------------------------
# 0. Configuração de caminhos
# ---------------------------------------------------------------
PASTA_DADOS = "dados"
PASTA_GRAFICOS = "graficos"
os.makedirs(PASTA_GRAFICOS, exist_ok=True)


ARQUIVO_QUERY1 = os.path.join(PASTA_DADOS, "query_01.csv")
ARQUIVO_QUERY2 = os.path.join(PASTA_DADOS, "query_02.csv")


def carregar_dados():
    df1 = pd.read_csv(ARQUIVO_QUERY1)
    df2 = pd.read_csv(ARQUIVO_QUERY2)
    return df1, df2


# ---------------------------------------------------------------
# 1. Estatística descritiva dos salários (Query 1)
# ---------------------------------------------------------------
def estatisticas_salario(df1):
    print("\n===== ESTATÍSTICAS DESCRITIVAS - SALÁRIOS =====")
    media = df1["SALARY"].mean()
    mediana = df1["SALARY"].median()
    minimo = df1["SALARY"].min()
    maximo = df1["SALARY"].max()
    desvio_padrao = df1["SALARY"].std()

    print(f"Média salarial:   {media:,.2f}")
    print(f"Mediana salarial: {mediana:,.2f}")
    print(f"Salário mínimo:   {minimo:,.2f}")
    print(f"Salário máximo:   {maximo:,.2f}")
    print(f"Desvio padrão:    {desvio_padrao:,.2f}")

    return {
        "media": media,
        "mediana": mediana,
        "minimo": minimo,
        "maximo": maximo,
        "desvio_padrao": desvio_padrao,
    }


# ---------------------------------------------------------------
# 2. Comparação de salários por departamento e por cargo
# ---------------------------------------------------------------
def comparacao_departamento_cargo(df1):
    print("\n===== MÉDIA SALARIAL POR DEPARTAMENTO =====")
    media_departamento = (
        df1.groupby("DEPARTMENT_NAME")["SALARY"]
        .mean()
        .sort_values(ascending=False)
    )
    print(media_departamento.round(2))

    print("\n===== MÉDIA SALARIAL POR CARGO =====")
    media_cargo = (
        df1.groupby("JOB_TITLE")["SALARY"]
        .mean()
        .sort_values(ascending=False)
    )
    print(media_cargo.round(2))

    return media_departamento, media_cargo


# ---------------------------------------------------------------
# 3. Distribuição geográfica dos funcionários (Query 2)
# ---------------------------------------------------------------
def distribuicao_geografica(df2):
    print("\n===== FUNCIONÁRIOS POR REGIÃO =====")
    print(df2["REGION_NAME"].value_counts())

    print("\n===== FUNCIONÁRIOS POR PAÍS =====")
    print(df2["COUNTRY_NAME"].value_counts())

    print("\n===== FUNCIONÁRIOS POR CIDADE (TOP 10) =====")
    print(df2["CITY"].value_counts().head(10))


# ---------------------------------------------------------------
# 4. Gráficos: histograma e boxplot
# ---------------------------------------------------------------
def gerar_graficos(df1, media_departamento):
    # Histograma da distribuição de salários
    plt.figure(figsize=(8, 5))
    plt.hist(df1["SALARY"], bins=15, color="#6C5CE7", edgecolor="white")
    plt.title("Distribuição de Salários dos Funcionários")
    plt.xlabel("Salário")
    plt.ylabel("Quantidade de Funcionários")
    plt.tight_layout()
    plt.savefig(os.path.join(PASTA_GRAFICOS, "histograma_salarios.png"), dpi=150)
    plt.close()

    # Boxplot de salários por departamento (mostra outliers)
    plt.figure(figsize=(10, 6))
    departamentos_ordenados = (
        df1.groupby("DEPARTMENT_NAME")["SALARY"].median().sort_values().index
    )
    dados_boxplot = [
        df1[df1["DEPARTMENT_NAME"] == dep]["SALARY"].values
        for dep in departamentos_ordenados
    ]
    plt.boxplot(dados_boxplot, labels=departamentos_ordenados, vert=False)
    plt.title("Salários por Departamento (com Outliers)")
    plt.xlabel("Salário")
    plt.tight_layout()
    plt.savefig(os.path.join(PASTA_GRAFICOS, "boxplot_departamento.png"), dpi=150)
    plt.close()

    # Barras: média salarial por departamento
    plt.figure(figsize=(9, 5))
    media_departamento.sort_values().plot(kind="barh", color="#00B894")
    plt.title("Média Salarial por Departamento")
    plt.xlabel("Salário Médio")
    plt.tight_layout()
    plt.savefig(os.path.join(PASTA_GRAFICOS, "barras_media_departamento.png"), dpi=150)
    plt.close()

    print(f"\nGráficos salvos na pasta '{PASTA_GRAFICOS}/':")
    print(" - histograma_salarios.png")
    print(" - boxplot_departamento.png")
    print(" - barras_media_departamento.png")


# ---------------------------------------------------------------
# 5. Identificação de outliers (IQR)
# ---------------------------------------------------------------
def identificar_outliers(df1):
    q1 = df1["SALARY"].quantile(0.25)
    q3 = df1["SALARY"].quantile(0.75)
    iqr = q3 - q1
    limite_inferior = q1 - 1.5 * iqr
    limite_superior = q3 + 1.5 * iqr

    outliers = df1[(df1["SALARY"] < limite_inferior) | (df1["SALARY"] > limite_superior)]

    print("\n===== OUTLIERS DE SALÁRIO (método IQR) =====")
    print(f"Limite inferior: {limite_inferior:,.2f}")
    print(f"Limite superior: {limite_superior:,.2f}")
    print(f"Quantidade de outliers encontrados: {len(outliers)}")
    if not outliers.empty:
        print(outliers[["FIRST_NAME", "LAST_NAME", "DEPARTMENT_NAME", "JOB_TITLE", "SALARY"]])

    return outliers


# ---------------------------------------------------------------
# MAIN
# ---------------------------------------------------------------
if __name__ == "__main__":
    df1, df2 = carregar_dados()

    estatisticas_salario(df1)
    media_departamento, media_cargo = comparacao_departamento_cargo(df1)
    distribuicao_geografica(df2)
    identificar_outliers(df1)
    gerar_graficos(df1, media_departamento)

    print("\nAnálise concluída. Use os resultados acima e os gráficos gerados")
    print("para preencher a seção de resultados do README.md.")
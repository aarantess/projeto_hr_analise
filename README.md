# Análise de Dados de RH — Salários e Distribuição Geográfica de Funcionários

**Aluno(a):** Aline Daiani Arantes Leonardo  
**Turma:** T1  
**Disciplina:** Visualização de Dados e Business Intelligence — Módulo 1 (Situação de Aprendizagem / Projeto de Recuperação)

---

# 1. Objetivo do Projeto

Este projeto tem como objetivo analisar dados de Recursos Humanos utilizando o banco de dados **FreeSQL (esquema HR)** para identificar:

- Quais departamentos e cargos concentram os maiores salários;
- Como os funcionários estão distribuídos entre cidades, países e regiões.

A análise foi realizada por meio de consultas SQL para extração dos dados e de uma Análise Exploratória de Dados (EDA) em Python, utilizando estatística descritiva e visualizações gráficas.

---

# 2. Tabelas Utilizadas

| Tabela | Descrição |
|---------|-----------|
| EMPLOYEES | Dados dos funcionários (nome, salário, cargo e departamento) |
| DEPARTMENTS | Departamentos da empresa e seus respectivos locais |
| JOBS | Cargos e respectivas faixas salariais |
| LOCATIONS | Cidades e endereços das unidades |
| COUNTRIES | Países onde a empresa possui unidades |
| REGIONS | Regiões geográficas (Américas, Europa, etc.) |

---

# 3. Consultas SQL

## Query 1 — Comparação de Salários por Departamento e Cargo

Relaciona as tabelas **EMPLOYEES**, **DEPARTMENTS** e **JOBS** utilizando `LEFT JOIN`, retornando o salário de cada funcionário juntamente com seu departamento e cargo.

**Filtro aplicado:**

```sql
WHERE SALARY > 3000
```

**Arquivos**

- `query_01.sql`
- `query_01.csv`

---

## Query 2 — Distribuição dos Funcionários por Localidade

Relaciona as tabelas **EMPLOYEES**, **DEPARTMENTS**, **LOCATIONS**, **COUNTRIES** e **REGIONS** para identificar onde cada funcionário está localizado.

**Filtro aplicado:**

```sql
WHERE DEPARTMENT_ID IS NOT NULL
```

**Arquivos**

- `query_02.sql`
- `query_02.csv`

---

# 4. Análise em Python

O script `analise.py` realiza automaticamente:

- cálculo da média, mediana, salário mínimo e máximo;
- média salarial por departamento;
- média salarial por cargo;
- contagem de funcionários por cidade, país e região;
- identificação de outliers utilizando o método IQR;
- geração de gráficos para facilitar a interpretação dos dados.

## Como executar

```bash
pip install pandas matplotlib
python analise.py
```

Os gráficos serão gerados automaticamente na pasta `graficos/`.

---

# 5. Principais Resultados

| Indicador | Resultado |
|-----------|-----------|
| Média salarial geral | **R$ 7.696,49** |
| Mediana salarial | **R$ 7.500,00** |
| Departamento com maior média salarial | **Executive** (R$ 19.333,33) |
| Cargo com maior média salarial | **President** (R$ 24.000,00) |
| Região com maior número de funcionários | **Americas** (70 funcionários) |
| Outliers identificados | **1 funcionário** |

### Gráficos Gerados

- `graficos/histograma_salarios.png`
- `graficos/boxplot_departamento.png`
- `graficos/barras_media_departamento.png`

---

# 6. Insights

A análise revelou que a **média salarial (R$ 7.696,49)** e a **mediana (R$ 7.500,00)** são bastante próximas, indicando que a distribuição dos salários é relativamente equilibrada e pouco influenciada por valores extremos.

O departamento **Executive** apresentou a maior média salarial (**R$ 19.333,33**), valor significativamente superior aos demais departamentos. Esse resultado é esperado, uma vez que concentra cargos de alta liderança e tomada de decisão.

O cargo **President** possui o maior salário da base (**R$ 24.000,00**) e foi identificado como o único **outlier** pelo método IQR. Esse comportamento é coerente com a estrutura organizacional da empresa e não representa inconsistência nos dados.

Em relação à distribuição geográfica, observou-se forte concentração de funcionários nas **Américas**, especialmente nos **Estados Unidos (68 funcionários)**, seguidos pelo **Reino Unido (35 funcionários)**. Canadá e Alemanha possuem participação bastante reduzida, indicando que as operações da empresa estão centralizadas em poucos mercados.

De forma geral, os resultados mostram uma estrutura salarial compatível com a hierarquia organizacional e uma distribuição geográfica concentrada em regiões estratégicas.

---

# 7. Estrutura do Repositório

```
projeto-hr-analise/
│
├── query_01.sql
├── query_02.sql
├── analise.py
├── README.md
│
├── dados/
│   ├── query_01.csv
│   └── query_02.csv
│
└── graficos/
    ├── histograma_salarios.png
    ├── boxplot_departamento.png
    └── barras_media_departamento.png
```

---

# 8. Vídeo de Apresentação

**Link do vídeo:** *(inserir aqui)*

O vídeo apresenta:

- objetivo da análise;
- consultas SQL utilizadas;
- exploração dos dados em Python;
- interpretação dos gráficos;
- principais insights encontrados;
- conclusões obtidas.

---

# 9. Sugestões de Melhorias

Como evolução deste projeto, podem ser implementadas as seguintes melhorias:

- conexão direta do Python ao banco de dados, eliminando a necessidade de exportação manual dos arquivos CSV;
- análise da relação entre tempo de empresa (`HIRE_DATE`) e salário;
- desenvolvimento de um dashboard interativo utilizando Streamlit ou Power BI;
- inclusão da tabela `JOB_HISTORY` para estudar a evolução salarial dos colaboradores ao longo do tempo;
- aplicação de análises preditivas para estimar faixas salariais de futuras contratações.

---
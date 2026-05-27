# 📊 E-Commerce Analysis — UK Retail 2010/2011

Análise completa de dados reais de uma loja de varejo britânica com mais de 500 mil transações, usando Python e Power BI.

![Dashboard](ecommerce_dashboard.png)

---

## 🗂️ Estrutura do projeto

```
analise-ecommerce/
├── ecommerce_analise.py
├── receita_mensal.csv
├── receita_pais.csv
├── ecommerce_dashboard.png
└── README.md
```

---

## 📦 Sobre o Dataset

Dataset público disponível no Kaggle — transações reais de uma loja de e-commerce do Reino Unido entre dezembro de 2010 e dezembro de 2011.

- **541.909 transações** originais
- **8 colunas:** InvoiceNo, StockCode, Description, Quantity, InvoiceDate, UnitPrice, CustomerID, Country
- **37 países** representados

---

## 🧹 Limpeza de Dados

Etapa essencial antes de qualquer análise — dados reais são sempre bagunçados!

```python
# Removendo valores ausentes
df_limpo = df.dropna(subset=['CustomerID', 'Description'])

# Removendo devoluções (quantidade e preço negativos)
df_limpo = df_limpo[df_limpo['Quantity'] > 0]
df_limpo = df_limpo[df_limpo['UnitPrice'] > 0]
```

| Etapa | Linhas |
|---|---|
| Dataset original | 541.909 |
| Após limpeza | 397.884 |
| Removidas | 144.025 |

---

## 🔍 Análises Realizadas

### 1. Top 10 produtos mais vendidos
```python
top_produtos = df_limpo.groupby('Description')['Quantity'].sum()
top_produtos = top_produtos.sort_values(ascending=False).head(10)
```
**Resultado:** PAPER CRAFT e MEDIUM CERAMIC TOP BUTTER DISH lideraram com mais de 80 mil unidades cada.

---

### 2. Receita por país
```python
receita_pais = df_limpo.groupby('Country')['Receita'].sum().reset_index()
receita_pais = receita_pais.sort_values('Receita', ascending=False).head(10)
```
**Resultado:** Reino Unido representa mais de 90% da receita total — oportunidade clara de expansão internacional.

---

### 3. Evolução mensal da receita
```python
receita_mensal = df_limpo.groupby(['Ano', 'Mes'])['Receita'].sum().reset_index()
```
**Resultado:** Novembro/2011 foi o mês de maior receita — típica sazonalidade de Black Friday e compras de Natal.

---

## 📊 Dashboard — Power BI

3 visualizações construídas a partir dos dados processados em Python:

- **Receita por mês** — evolução temporal com pico em novembro
- **Receita por país** — dominância do Reino Unido
- **Top produtos** — produtos com maior volume de vendas

---

## 💡 Principais Insights

- 🇬🇧 **Reino Unido** representa mais de 90% da receita — risco de concentração geográfica
- 📅 **Novembro** foi o mês de pico — sazonalidade de fim de ano bem marcada
- 📦 Produtos de **decoração e presentes** dominam as vendas em volume
- 🌍 **Holanda e Alemanha** são os mercados internacionais com maior potencial

---

## 🛠️ Tecnologias utilizadas

- **Python** (Pandas)
- **Power BI Desktop**
- **Kaggle** (fonte dos dados)

---

## 📚 Conceitos aplicados

`read_csv` · `dropna` · `groupby` · `sort_values` · `reset_index`
`to_datetime` · `dt.month` · `dt.year` · `to_csv`

---

## 👩‍💻 Autora

**Jamilly Oliveira**  
Analista de Dados em formação · Python · SQL · Power BI  
[LinkedIn](https://www.linkedin.com/in/jamilly-oliveira) · [GitHub](https://github.com/jamilly-devs)

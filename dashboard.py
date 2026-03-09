import pandas as pd
import plotly.express as px
import streamlit as st

st.set_page_config(layout="wide")

st.title("Dashboard de Vendas")

# =========================
# Carregar dados
# =========================

df = pd.read_csv("data/vendas.csv")

df["data_pedido"] = pd.to_datetime(df["data_pedido"])

df["faturamento"] = (
    df["quantidade"]
    * df["preco_unitario"]
    * (1 - df["desconto"])
)

# =========================
# SIDEBAR FILTROS
# =========================

st.sidebar.header("Filtros")

regiao = st.sidebar.selectbox(
    "Região",
    df["regiao"].unique()
)

categoria = st.sidebar.selectbox(
    "Categoria",
    df["categoria"].unique()
)

df_filtrado = df[
    (df["regiao"] == regiao)
    & (df["categoria"] == categoria)
]

# =========================
# KPIs
# =========================

faturamento_total = df_filtrado["faturamento"].sum()
quantidade_total = df_filtrado["quantidade"].sum()
total_pedidos = df_filtrado.shape[0]

col1, col2, col3 = st.columns(3)

col1.metric("Faturamento", f"R$ {faturamento_total:,.2f}")
col2.metric("Quantidade", quantidade_total)
col3.metric("Pedidos", total_pedidos)

# =========================
# GRÁFICOS
# =========================

col1, col2 = st.columns(2)

# ----- Categoria

faturamento_categoria = (
    df_filtrado
    .groupby("categoria")["faturamento"]
    .sum()
    .reset_index()
)

fig1 = px.bar(
    faturamento_categoria,
    x="categoria",
    y="faturamento",
    text="faturamento",
    title="Faturamento por Categoria"
)

col1.plotly_chart(fig1, use_container_width=True)

# ----- Região

faturamento_regiao = (
    df_filtrado
    .groupby("regiao")["faturamento"]
    .sum()
    .reset_index()
)

fig2 = px.bar(
    faturamento_regiao,
    x="regiao",
    y="faturamento",
    text="faturamento",
    title="Faturamento por Região"
)

col2.plotly_chart(fig2, use_container_width=True)


# =========================
# LINHA 2
# =========================

col3, col4 = st.columns(2)

# ----- Produto

faturamento_produto = (
    df_filtrado
    .groupby("produto")["faturamento"]
    .sum()
    .reset_index()
)

fig3 = px.bar(
    faturamento_produto,
    x="produto",
    y="faturamento",
    text="faturamento",
    title="Faturamento por Produto"
)

col3.plotly_chart(fig3, use_container_width=True)

# ----- Data

faturamento_data = (
    df_filtrado
    .groupby("data_pedido")["faturamento"]
    .sum()
    .reset_index()
)

fig4 = px.line(
    faturamento_data,
    x="data_pedido",
    y="faturamento",
    markers=True,
    title="Faturamento ao longo do tempo"
)

col4.plotly_chart(fig4, use_container_width=True)
import streamlit as st
import requests
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="Investment Dashboard", layout="wide")

st.title("📊 Social Investment Intelligence")

menu = st.sidebar.selectbox(
    "Menu",
    ["🔍 Analisar Empresa", "📊 Dashboard"]
)

# -----------------------------
# 🔍 TELA 1 - PREDIÇÃO
# -----------------------------
if menu == "🔍 Analisar Empresa":

    st.header("Análise de Empresa")

    capital = st.number_input("💰 Capital Social", min_value=0.0)
    idade = st.number_input("📅 Idade da empresa", min_value=0)

    porte = st.selectbox("🏢 Porte", ["PEQUENA", "MEDIA", "GRANDE"])
    setor = st.selectbox("📌 Setor", ["BANCOS", "ENERGIA", "TECNOLOGIA", "INDUSTRIA", "COMERCIO", "SERVICOS"])
    estado = st.selectbox("📍 Estado", ["SP", "RJ", "MG", "BA", "RS", "PR", "SC", "CE"])

    if st.button("🔍 Analisar"):

        response = requests.post(
            "http://localhost:8000/predict",
            json={
                "capital_social": capital,
                "idade_empresa": idade,
                "porte_empresa": porte,
                "cnae_setor": setor,
                "estado": estado
            }
        )

        result = response.json()

        if "prediction" in result:

            pred = result["prediction"]
            score = result.get("score", 50)

            st.subheader("Resultado")

            if pred == 1:
                st.success("🟢 Alto potencial de investimento")
            else:
                st.warning("🟡 Baixo potencial")

            st.metric("Score", f"{score}%")
            st.progress(score)

# -----------------------------
# 📊 TELA 2 - DASHBOARD
# -----------------------------
elif menu == "📊 Dashboard":

    st.header("📊 Visão Geral do Mercado")

    # carregar dataset do GitHub
    url = "https://raw.githubusercontent.com/jaugustoguerra/gerar-dados/refs/heads/main/dataset_empresas.csv"
    df = pd.read_csv(url)

    # filtros
    st.sidebar.subheader("Filtros")
    estado = st.sidebar.multiselect("Estado", df["estado"].unique(), default=df["estado"].unique())
    porte = st.sidebar.multiselect("Porte", df["porte_empresa"].unique(), default=df["porte_empresa"].unique())

    df = df[df["estado"].isin(estado)]
    df = df[df["porte_empresa"].isin(porte)]

    # KPIs
    col1, col2, col3 = st.columns(3)

    col1.metric("Total de Empresas", len(df))
    col2.metric("Alto Potencial", int(df["empresa_investidora"].sum()))
    col3.metric("Taxa de Investimento", f"{df['empresa_investidora'].mean()*100:.1f}%")

    st.divider()

    # 📊 Gráfico 1 - por setor
    fig1 = px.bar(
        df.groupby("cnae_setor")["empresa_investidora"].mean().reset_index(),
        x="cnae_setor",
        y="empresa_investidora",
        title="Potencial de investimento por setor"
    )
    st.plotly_chart(fig1, use_container_width=True)

    # 📊 Gráfico 2 - por porte
    fig2 = px.pie(
        df,
        names="porte_empresa",
        title="Distribuição por porte"
    )
    st.plotly_chart(fig2, use_container_width=True)

    # 📊 Gráfico 3 - capital vs investimento
    fig3 = px.scatter(
        df,
        x="capital_social",
        y="receita_estimada",
        color="empresa_investidora",
        title="Capital vs Receita"
    )
    st.plotly_chart(fig3, use_container_width=True)

    # 📊 Tabela
    st.subheader("📋 Dados")
    st.dataframe(df.head(100))
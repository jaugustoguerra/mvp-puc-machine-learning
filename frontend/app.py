import streamlit as st
import requests
import pandas as pd
import plotly.express as px
import io

# ─────────────────────────────────────────
#  PAGE CONFIG & GLOBAL STYLE
# ─────────────────────────────────────────
st.set_page_config(page_title="Investment Intelligence", layout="wide", page_icon="📊")

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Syne:wght@400;600;700;800&family=DM+Sans:wght@300;400;500&display=swap');

html, body, [class*="css"] { font-family: 'DM Sans', sans-serif; }
h1, h2, h3, .block-container h1 { font-family: 'Syne', sans-serif !important; }

.stApp { background: #0b0f1a; color: #e8eaf0; }

[data-testid="stSidebar"] { background: #0e1320 !important; border-right: 1px solid #1e2740; }
[data-testid="stSidebar"] * { color: #c5cade !important; }
[data-testid="stSidebar"] .stSelectbox label { color: #6b7a99 !important; font-size: 11px; text-transform: uppercase; letter-spacing: .08em; }

[data-testid="stNumberInput"] input,
[data-testid="stTextInput"] input,
.stSelectbox > div > div {
    background: #131929 !important; border: 1px solid #1e2d4a !important;
    border-radius: 8px !important; color: #e8eaf0 !important;
}

label, .stSelectbox label, [data-testid="stNumberInput"] label {
    color: #6b7a99 !important; font-size: 11px !important;
    text-transform: uppercase !important; letter-spacing: .08em !important; font-weight: 500 !important;
}

.stButton > button {
    background: linear-gradient(135deg, #1d4ed8, #3b82f6) !important;
    color: #fff !important; border: none !important; border-radius: 10px !important;
    padding: 0.65rem 2.2rem !important; font-family: 'Syne', sans-serif !important;
    font-weight: 700 !important; font-size: 14px !important;
    letter-spacing: .06em !important; text-transform: uppercase !important;
    transition: all .2s ease !important;
}
.stButton > button:hover { transform: translateY(-2px) !important; box-shadow: 0 8px 24px rgba(59,130,246,.35) !important; }

.card { background: #131929; border: 1px solid #1e2d4a; border-radius: 16px; padding: 28px 32px; margin-bottom: 20px; }
.card-accent { border-left: 4px solid #3b82f6; }

.result-high { background: linear-gradient(135deg,#052e16,#0f2918); border: 1px solid #16a34a; border-radius: 20px; padding: 36px 40px; text-align: center; }
.result-low  { background: linear-gradient(135deg,#2d1a06,#291708); border: 1px solid #d97706; border-radius: 20px; padding: 36px 40px; text-align: center; }
.result-label   { font-family:'Syne',sans-serif; font-size:13px; font-weight:700; letter-spacing:.12em; text-transform:uppercase; margin-bottom:10px; }
.result-verdict { font-family:'Syne',sans-serif; font-size:26px; font-weight:800; margin-bottom:6px; }
.result-sub     { font-size:13px; color:#8892a4; margin-bottom:28px; }
.score-wrap     { display:flex; flex-direction:column; align-items:center; gap:8px; }
.score-number   { font-family:'Syne',sans-serif; font-size:52px; font-weight:800; line-height:1; }
.score-pct      { font-size:20px; font-weight:400; opacity:.6; }
.score-bar-bg   { width:200px; height:8px; background:#1e2d4a; border-radius:99px; overflow:hidden; margin-top:4px; }
.score-bar-fill { height:100%; border-radius:99px; }
.chip-row       { display:flex; flex-wrap:wrap; gap:8px; justify-content:center; margin-top:20px; }
.chip           { background:#1a2540; border:1px solid #2a3a5e; border-radius:99px; padding:4px 14px; font-size:12px; color:#8892a4; }
.chip span      { color:#c5cade; font-weight:500; }

.section-title { font-family:'Syne',sans-serif; font-size:22px; font-weight:800; color:#e8eaf0; margin-bottom:4px; }
.section-sub   { font-size:13px; color:#4b5673; margin-bottom:24px; }

hr { border-color: #1e2d4a !important; }

[data-testid="stMetric"]      { background:#131929; border:1px solid #1e2d4a; border-radius:12px; padding:18px 22px; }
[data-testid="stMetricLabel"] { color:#4b5673 !important; font-size:11px !important; text-transform:uppercase; letter-spacing:.07em; }
[data-testid="stMetricValue"] { color:#e8eaf0 !important; font-family:'Syne',sans-serif !important; font-size:26px !important; }

[data-testid="stAlert"] { background:#0e1726 !important; border:1px solid #1e2d4a !important; border-radius:10px !important; color:#8892a4 !important; }
</style>
""", unsafe_allow_html=True)

# ─────────────────────────────────────────
#  SIDEBAR
# ─────────────────────────────────────────
st.sidebar.markdown("""
<div style="padding:20px 0 28px;text-align:center;">
  <div style="font-family:'Syne',sans-serif;font-size:18px;font-weight:800;color:#e8eaf0;letter-spacing:.04em;">
    📊 Investment<br><span style="color:#3b82f6;">Intelligence</span>
  </div>
  <div style="font-size:11px;color:#4b5673;margin-top:6px;text-transform:uppercase;letter-spacing:.1em;">Análise preditiva</div>
</div>
""", unsafe_allow_html=True)

menu = st.sidebar.selectbox("Navegação", ["🔍 Analisar Empresa", "📤 Importar CSV", "📊 Dashboard"])

# ═══════════════════════════════════════════
#  TELA 1 — ANALISAR EMPRESA
# ═══════════════════════════════════════════
if menu == "🔍 Analisar Empresa":

    st.markdown('<div class="section-title">Análise de Empresa</div>', unsafe_allow_html=True)
    st.markdown('<div class="section-sub">Preencha os dados abaixo para obter a predição do modelo de classificação</div>', unsafe_allow_html=True)

    col_form, col_result = st.columns([1.1, 0.9], gap="large")

    # ── Formulário ──────────────────────────
    with col_form:
        st.markdown('<div class="card card-accent">', unsafe_allow_html=True)

        st.markdown("##### 💼 Dados Financeiros")
        capital = st.number_input(
            "Capital Social (R$)", min_value=0.0, step=10000.0, format="%.2f",
            help="Valor do capital social registrado na empresa"
        )

        st.markdown("##### 🏢 Perfil da Empresa")
        c1, c2 = st.columns(2)
        with c1:
            idade = st.number_input("Idade da Empresa (anos)", min_value=0, max_value=200)
        with c2:
            porte = st.selectbox("Porte", ["PEQUENA", "MEDIA", "GRANDE"])

        c3, c4 = st.columns(2)
        with c3:
            setor = st.selectbox("Setor (CNAE)", ["BANCOS","ENERGIA","TECNOLOGIA","INDUSTRIA","COMERCIO","SERVICOS"])
        with c4:
            estado = st.selectbox("Estado", ["SP","RJ","MG","BA","RS","PR","SC","CE"])

        st.markdown("</div>", unsafe_allow_html=True)

        analisar = st.button("🔍 Executar Predição", use_container_width=True)

    # ── Resultado ───────────────────────────
    with col_result:

        if analisar:
            with st.spinner("Consultando modelo..."):
                try:
                    response = requests.post(
                        "http://localhost:8000/predict",
                        json={
                            "capital_social": capital,
                            "idade_empresa":  idade,
                            "porte_empresa":  porte,
                            "cnae_setor":     setor,
                            "estado":         estado
                        },
                        timeout=10
                    )
                    result = response.json()
                except Exception as e:
                    st.error(f"❌ Erro ao conectar com a API: {e}")
                    result = {}

            if "prediction" in result:
                pred  = result["prediction"]
                score = result.get("score", 50)

                if pred == 1:
                    css_cls     = "result-high"
                    icon        = "🟢"
                    verdict     = "Alto Potencial"
                    sub         = "Empresa classificada como investidora"
                    bar_color   = "#22c55e"
                    label_color = "#4ade80"
                else:
                    css_cls     = "result-low"
                    icon        = "🟡"
                    verdict     = "Baixo Potencial"
                    sub         = "Empresa classificada como não investidora"
                    bar_color   = "#f59e0b"
                    label_color = "#fbbf24"

                st.markdown(f"""
                <div class="{css_cls}">
                  <div class="result-label" style="color:{label_color};">{icon} Resultado da Classificação</div>
                  <div class="result-verdict">{verdict}</div>
                  <div class="result-sub">{sub}</div>

                  <div class="score-wrap">
                    <div class="score-number" style="color:{label_color};">
                      {score}<span class="score-pct">%</span>
                    </div>
                    <div style="font-size:11px;color:#4b5673;text-transform:uppercase;letter-spacing:.1em;">Score de Confiança</div>
                    <div class="score-bar-bg">
                      <div class="score-bar-fill" style="width:{score}%;background:{bar_color};"></div>
                    </div>
                  </div>

                  <div class="chip-row">
                    <div class="chip">Capital <span>R$ {capital:,.0f}</span></div>
                    <div class="chip">Idade <span>{idade} anos</span></div>
                    <div class="chip">Porte <span>{porte}</span></div>
                    <div class="chip">Setor <span>{setor}</span></div>
                    <div class="chip">Estado <span>{estado}</span></div>
                    <div class="chip">Classe predita <span>{pred}</span></div>
                  </div>
                </div>
                """, unsafe_allow_html=True)

            elif "error" in result:
                st.error(f"❌ Erro do modelo: {result['error']}")

        else:
            st.markdown("""
            <div class="card" style="text-align:center;padding:60px 32px;border-style:dashed;">
              <div style="font-size:40px;margin-bottom:16px;">🤖</div>
              <div style="font-family:'Syne',sans-serif;font-size:16px;font-weight:700;color:#2a3a5e;margin-bottom:8px;">
                Aguardando dados
              </div>
              <div style="font-size:13px;color:#2a3a5e;">
                Preencha o formulário e clique em<br>
                <strong style="color:#3b82f6;">Executar Predição</strong>
              </div>
            </div>
            """, unsafe_allow_html=True)

# ═══════════════════════════════════════════
#  TELA 2 — IMPORTAR CSV
# ═══════════════════════════════════════════
elif menu == "📤 Importar CSV":

    st.markdown('<div class="section-title">Importar Empresas via CSV</div>', unsafe_allow_html=True)
    st.markdown('<div class="section-sub">Envie um arquivo CSV com múltiplas empresas para análise em lote</div>', unsafe_allow_html=True)

    st.info(
        "📋 **Formato esperado:** `capital_social`, `idade_empresa`, `porte_empresa`, `cnae_setor`, `estado`\n\n"
        "Valores: **Porte** → PEQUENA / MEDIA / GRANDE | **Setor** → BANCOS / ENERGIA / TECNOLOGIA / INDUSTRIA / COMERCIO / SERVICOS | **Estado** → SP / RJ / MG / BA / RS / PR / SC / CE"
    )

    template_df = pd.DataFrame([{
        "capital_social": 500000.0, "idade_empresa": 5,
        "porte_empresa": "PEQUENA", "cnae_setor": "TECNOLOGIA", "estado": "SP"
    }])
    st.download_button("⬇️ Baixar template CSV", template_df.to_csv(index=False).encode("utf-8"),
                       "template_empresas.csv", "text/csv")
    st.divider()

    uploaded_file = st.file_uploader("📂 Selecione o arquivo CSV", type=["csv"])

    if uploaded_file is not None:
        try:
            df_upload = pd.read_csv(uploaded_file)
            required_cols = {"capital_social","idade_empresa","porte_empresa","cnae_setor","estado"}
            missing = required_cols - set(df_upload.columns)

            if missing:
                st.error(f"❌ Colunas faltando: {', '.join(missing)}")
            else:
                st.success(f"✅ {len(df_upload)} empresa(s) carregada(s).")
                st.dataframe(df_upload, use_container_width=True)
                st.divider()

                if st.button("🚀 Analisar todas as empresas"):
                    results = []
                    progress_bar = st.progress(0)
                    status_text  = st.empty()

                    for i, row in df_upload.iterrows():
                        status_text.text(f"Analisando empresa {i+1} de {len(df_upload)}...")
                        progress_bar.progress((i+1) / len(df_upload))
                        try:
                            resp = requests.post(
                                "http://localhost:8000/predict",
                                json={
                                    "capital_social": float(row["capital_social"]),
                                    "idade_empresa":  int(row["idade_empresa"]),
                                    "porte_empresa":  str(row["porte_empresa"]),
                                    "cnae_setor":     str(row["cnae_setor"]),
                                    "estado":         str(row["estado"])
                                }, timeout=10)
                            r = resp.json()
                            results.append({**row.to_dict(),
                                            "prediction": r.get("prediction"),
                                            "score":      r.get("score"),
                                            "status":     "✅ OK" if "prediction" in r else "❌ Erro"})
                        except Exception as e:
                            results.append({**row.to_dict(), "prediction": None, "score": None, "status": f"❌ {e}"})

                    status_text.text("✅ Análise concluída!")
                    df_res = pd.DataFrame(results)

                    col1, col2, col3 = st.columns(3)
                    alto = int((df_res["prediction"] == 1).sum())
                    col1.metric("Total", len(df_res))
                    col2.metric("Alto Potencial", alto)
                    col3.metric("Taxa", f"{alto/len(df_res)*100:.1f}%")

                    st.dataframe(df_res, use_container_width=True)
                    st.download_button("⬇️ Baixar resultados", df_res.to_csv(index=False).encode("utf-8"),
                                       "resultados_predicao.csv", "text/csv")

                    if df_res["score"].notna().any():
                        fig = px.histogram(df_res.dropna(subset=["score"]), x="score",
                                           color="porte_empresa", nbins=20,
                                           title="Distribuição dos Scores por Porte",
                                           template="plotly_dark")
                        fig.update_layout(paper_bgcolor="#0b0f1a", plot_bgcolor="#0b0f1a")
                        st.plotly_chart(fig, use_container_width=True)
        except Exception as e:
            st.error(f"❌ Erro ao ler o arquivo: {e}")

# ═══════════════════════════════════════════
#  TELA 3 — DASHBOARD
# ═══════════════════════════════════════════
elif menu == "📊 Dashboard":

    st.markdown('<div class="section-title">Visão Geral do Mercado</div>', unsafe_allow_html=True)
    st.markdown('<div class="section-sub">Panorama analítico das empresas no dataset de referência</div>', unsafe_allow_html=True)

    url = "https://raw.githubusercontent.com/jaugustoguerra/gerar-dados/refs/heads/main/dataset_empresas.csv"
    df  = pd.read_csv(url)

    st.sidebar.subheader("Filtros")
    estado_f = st.sidebar.multiselect("Estado", df["estado"].unique(), default=df["estado"].unique())
    porte_f  = st.sidebar.multiselect("Porte",  df["porte_empresa"].unique(), default=df["porte_empresa"].unique())
    df = df[df["estado"].isin(estado_f) & df["porte_empresa"].isin(porte_f)]

    col1, col2, col3 = st.columns(3)
    col1.metric("Total de Empresas",    len(df))
    col2.metric("Alto Potencial",       int(df["empresa_investidora"].sum()))
    col3.metric("Taxa de Investimento", f"{df['empresa_investidora'].mean()*100:.1f}%")

    st.divider()

    CHART = dict(template="plotly_dark", paper_bgcolor="#0b0f1a", plot_bgcolor="#0b0f1a")

    fig1 = px.bar(df.groupby("cnae_setor")["empresa_investidora"].mean().reset_index(),
                  x="cnae_setor", y="empresa_investidora",
                  title="Potencial de Investimento por Setor",
                  color="empresa_investidora", color_continuous_scale="Blues")
    fig1.update_layout(**CHART)
    st.plotly_chart(fig1, use_container_width=True)

    c1, c2 = st.columns(2)
    with c1:
        fig2 = px.pie(df, names="porte_empresa", title="Distribuição por Porte",
                      color_discrete_sequence=px.colors.sequential.Blues_r)
        fig2.update_layout(**CHART)
        st.plotly_chart(fig2, use_container_width=True)
    with c2:
        fig3 = px.scatter(df, x="capital_social", y="receita_estimada",
                          color="empresa_investidora", title="Capital vs Receita",
                          color_continuous_scale="Blues")
        fig3.update_layout(**CHART)
        st.plotly_chart(fig3, use_container_width=True)

    st.subheader("📋 Dados")
    st.dataframe(df.head(100), use_container_width=True)
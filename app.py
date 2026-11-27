#   oi, Janaína! confesso que não estudei direito para essa prova, então, você desculpa o resultado... mas independente disso,
# queria deixar uma mensagem para você te agradecendo por todo seu empenho e seu carinho durante esse ano. você está entre os(as)
# melhores professores(as) que já tive e que terei na vida, e espero que esteja ciente de quanto faz diferença a atenção que você 
# dá a cada um de seus alunos que querem aprender tanto quanto você quer ensinar. muito obrigado por todo o apoio. ótima vida
# pra você! (e desculpa viu, mas nesse código vai ter emoji...: 💚❕)

import streamlit as st
import pandas as pd
import plotly.express as px

from pathlib import Path

relative_path = Path("dados_transporte_bh.csv")
path = relative_path.absolute()

df_tabela = pd.read_csv(path, sep=";")

df_tabela[" TOTAL USUARIOS"] = pd.to_numeric(df_tabela[" TOTAL USUARIOS"], errors="coerce")

# ==============================================================================

st.title("Painel de viagens do transporte coletivo de Belo Horizonte")

st.sidebar.header("Controles")
opcao = st.sidebar.radio("Selecione a visualização:", ["Tabela", "Gráficos"])

# ==============================================================================

if opcao == "Tabela":
    st.header("Tabela de dados de transporte em Belo Horizonte")
    st.dataframe(df_tabela, use_container_width=True, hide_index=True)

elif opcao == "Gráficos":
    st.header("Gráfico de barras de transporte coletivo em Belo Horizonte")
    fig_barras = px.bar(
        df_tabela,
        x=" TOTAL USUARIOS",
        barmode="group",
        color_discrete_map={"Taquaril": "#FF6B6B", "Santa Ines": "#00F5D4"},
        template="plotly_dark"
    )
    fig_barras.update_xaxes(type="category")
    fig_barras.update_layout(paper_bgcolor="#111827", plot_bgcolor="#111827")
    st.plotly_chart(fig_barras, use_container_width=True)

# ==============================================================================

st.markdown("---")
st.caption("Fonte dos dados: dados abertos da Prefeitura de Belo Horizonte — https://dados.pbh.gov.br/")
from services.predict import predict_label_from_text, predict_top_k_from_text
import streamlit as st

# Configuração da página
st.set_page_config(page_title="Classificador de ARTS", layout="wide")

# Título e subtítulo
st.markdown("## 🎯 Classificador de ARTs")
st.markdown("Insira abaixo a descrição da ART para obter uma previsão automática com base no modelo treinado.")

st.markdown("---")

# Entrada do usuário
input_text = st.text_area("📝 Descrição da ART", height=180, placeholder="Ex: Execução de instalação elétrica predial...")

# Botão de ação
if st.button("🔍 Classificar"):
    if input_text.strip():
        # Obtenção da predição
        # ...existing code...
        results = predict_top_k_from_text(input_text, k=3)
        labels = [label for label, _ in results]
        conf = [confidence for _, confidence in results]
# ...existing code...
        st.markdown("### 🏷️ Resultados da análise")

        engs, pcts = st.columns([0.1, 1])

        with engs:
            st.markdown("**📌 Rótulos previstos:**")
            for label in labels:
                st.markdown(f"<h6 style='color:#4B8BBE'>{label}</h6>", unsafe_allow_html=True)

        with pcts:
            st.markdown("**🌡️ Termômetro de Confiança**")
            for confidence in conf:
                percent = int(confidence * 100)
                color = "green" if percent >= 85 else "yellow" if percent >= 60 else "orange" if percent >= 40 else "red"
                st.markdown(f"""
                    <style>
                    .stProgress .st-cz {{
                        background-color: {color};
                    }}
                    </style>
                """, unsafe_allow_html=True)
                st.progress(percent / 100, text=f"{percent}%")
    else:
        st.warning("⚠️ Por favor, insira uma descrição antes de classificar.")
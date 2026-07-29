import random
import streamlit as st

# Configuração da página para ficar bonita no celular
st.set_page_config(
    page_title="Surpresa para Thai 💕", page_icon="💖", layout="centered"
)

# Estilização em Tons de Rosa via CSS
st.markdown(
    """
    <style>
    .stApp {
        background-color: #FCE4EC;
    }
    div.stButton > button {
        background-color: #E91E63;
        color: white;
        font-weight: bold;
        border-radius: 12px;
        border: none;
        padding: 12px 24px;
        width: 100%;
    }
    div.stButton > button:hover {
        background-color: #D81B60;
        color: white;
    }
    h1 {
        color: #880E4F;
        text-align: center;
        font-family: 'Georgia', serif;
    }
    p {
        color: #AD1457;
        text-align: center;
    }
    </style>
""",
    unsafe_allow_html=True,
)

# Banco de Dados de Frases
MOTIVOS = [
    "Seu sorriso ilumina qualquer dia ruim.",
    "A forma como você cuida de mim.",
    "O seu abraço é o meu lugar favorito no mundo.",
    "Você me faz querer ser uma pessoa melhor todos os dias.",
    "A sua risada é a minha música favorita.",
]

MEMORIAS = [
    "Lembrança: O dia em que a gente ficou conversando até de madrugada.",
    "Lembrança: Nosso primeiro encontro e o quanto eu estava nervoso!",
    "Lembrança: Cada passeio simples que vira uma memória incrível com você.",
]

VALES = [
    "🎟️ VALE: Uma Massagem nas Costas (sem limite de tempo!)",
    "🎟️ VALE: Um Açaí caprichado pago por mim!",
    "🎟️ VALE: Escolher o filme de hoje sem direito a reclamação!",
    "🎟️ VALE: Um Jantar no seu restaurante favorito!",
]

# Cabeçalho
st.title("Baú do Nosso Amor 💕")
st.write("Escolha uma opção abaixo, Thai!")
st.write("---")

# Botões interativos
if st.button("💖 Ver Motivo de Eu Te Amar"):
    st.balloons()  # Efeito visual de balões subindo na tela do celular!
    st.success(f"**Motivo do dia:**\n\n\"{random.choice(MOTIVOS)}\"")

if st.button("📸 Lembrar um Momento Nosso"):
    st.info(f"✨ {random.choice(MEMORIAS)}")

if st.button("🎁 Resgatar um Vale-Mimo"):
    st.snow()  # Efeito visual de fofura
    st.warning(
        f"**Seu Cupom:**\n\n{random.choice(VALES)}\n\n*(Tire print e me envie no WhatsApp!)*"
    )

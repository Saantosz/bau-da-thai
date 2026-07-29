import random
import streamlit as st

# Configuração da página
st.set_page_config(
    page_title="Surpresa para Thai 💕", page_icon="💖", layout="centered"
)

# Estilização CSS com Alto Contraste
st.markdown(
    """
    <style>
    /* Fundo principal da página */
    .stApp {
        background-color: #FCE4EC;
    }
    
    /* Título principal (Vinho escuro para destacar no rosa claro) */
    h1 {
        color: #880E4F !important;
        text-align: center;
        font-family: 'Georgia', serif;
        font-weight: bold;
    }
    
    /* Subtítulo */
    .subtitulo {
        color: #AD1457;
        text-align: center;
        font-size: 18px;
        font-weight: 500;
        margin-bottom: 20px;
    }
    
    /* Estilo dos Botões */
    div.stButton > button {
        background-color: #E91E63 !important;
        color: #FFFFFF !important; /* Texto BRANCO puro */
        font-weight: bold !important;
        font-size: 16px !important;
        border-radius: 12px !important;
        border: none !important;
        padding: 12px 24px !important;
        width: 100% !important;
        box-shadow: 0px 4px 6px rgba(0, 0, 0, 0.1);
    }
    
    /* Efeito ao passar o mouse ou tocar */
    div.stButton > button:hover {
        background-color: #C2185B !important;
        color: #FFFFFF !important;
    }

    /* Estilo das caixas de resultado */
    .caixa-resultado {
        background-color: #FFFFFF;
        border-left: 6px solid #E91E63;
        padding: 15px;
        border-radius: 8px;
        color: #880E4F;
        font-size: 16px;
        font-weight: bold;
        margin-top: 15px;
        box-shadow: 0px 2px 5px rgba(0,0,0,0.05);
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
    "Você faz eu me sentir o cara mais sortudo do mundo.",
    "A sua risada é a minha música favorita.",
]

MEMORIAS = [
    "Lembrança: O dia em que a gente ficou conversando até de madrugada.",
    "Lembrança: Nosso primeiro encontro e o quanto eu estava nervoso!",
    "Lembrança: Cada passeio simples que vira uma memória incrível com você.",
    "Lembrança: Duckbill e como vc tava linda!.",
    "Lembrança: Pijama verdeKKKKKKKK.",
]

VALES = [
    "🎟️ VALE: Uma Massagem nas Costas (sem limite de tempo!)",
    "🎟️ VALE: Um Açaí caprichado pago por mim!",
    "🎟️ VALE: Escolher o filme de hoje sem direito a reclamação!",
    "🎟️ VALE: Um Jantar no seu restaurante favorito!",
]

# Cabeçalho
st.title("Baú do Nosso Amor 💕")
st.markdown(
    '<p class="subtitulo">Escolha uma opção abaixo, Thai!</p>',
    unsafe_allow_html=True,
)

# Botões interativos
if st.button("💖 Ver Motivo de Eu Te Amar"):
    st.balloons()
    motivo = random.choice(MOTIVOS)
    st.markdown(
        f'<div class="caixa-resultado">💖 <b>Motivo do dia:</b><br><br>"{motivo}"</div>',
        unsafe_allow_html=True,
    )

if st.button("📸 Lembrar um Momento Nosso"):
    memoria = random.choice(MEMORIAS)
    st.markdown(
        f'<div class="caixa-resultado">✨ {memoria}</div>',
        unsafe_allow_html=True,
    )

if st.button("🎁 Resgatar um Vale-Mimo"):
    st.snow()
    vale = random.choice(VALES)
    st.markdown(
        f'<div class="caixa-resultado">🎁 <b>Seu Cupom:</b><br><br>{vale}<br><br><small>*(Tire print e me envie no WhatsApp!)*</small></div>',
        unsafe_allow_html=True,
    )

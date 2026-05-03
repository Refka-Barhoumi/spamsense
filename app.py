import streamlit as st

st.set_page_config(
    page_title="SpamSense — Détecteur Intelligent",
    page_icon="🌳",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Load custom CSS
with open("assets/style.css") as f:
    st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

# Sidebar navigation
with st.sidebar:
    st.markdown("""
    <div class="sidebar-logo">
        <div class="logo-icon">🌳</div>
        <div class="logo-text">SpamSense</div>
        <div class="logo-sub">Apprentissage Automatique</div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("---")

    page = st.radio(
        "Navigation",
        options=[
            "🏠 Accueil",
            "🌳 Arbre de Décision",
            "⚗️ Laboratoire",
            "📊 Surapprentissage",
            "🧪 Entraîne ton Modèle",
        ],
        label_visibility="collapsed"
    )

    st.markdown("---")
    st.markdown("""
    <div class="sidebar-info">
        <div class="info-badge">· Fondements de l'IA ·</div>
        
    </div>
    """, unsafe_allow_html=True)

# Page routing
if "🏠" in page:
    from modules import home
    home.show()
elif "🌳" in page:
    from modules import tree_viz
    tree_viz.show()
elif "⚗️" in page:
    from modules import lab
    lab.show()
elif "📊" in page:
    from modules import overfitting
    overfitting.show()
elif "🧪" in page:
    from modules import train
    train.show()

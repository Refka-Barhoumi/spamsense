import streamlit as st


def show():
    st.markdown("""
    <div class="page-header">
        <div class="page-tag">· Apprentissage Automatique</div>
        <h1 class="page-title">Bienvenue sur <span>SpamSense</span></h1>
        <p class="page-desc">
            Un laboratoire interactif pour comprendre comment les machines apprennent à détecter le spam
            à travers les arbres de décision.
        </p>
    </div>
    """, unsafe_allow_html=True)

    # Concept cards
    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown("""
        <div class="card card-accent">
            <div style="font-size:2rem;margin-bottom:0.5rem">🌳</div>
            <div style="font-weight:600;margin-bottom:0.3rem">Arbre de Décision</div>
            <div style="color:#7a8099;font-size:0.85rem">
                Visualise comment l'arbre prend ses décisions étape par étape, comme un vrai détective.
            </div>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div class="card card-blue">
            <div style="font-size:2rem;margin-bottom:0.5rem">⚗️</div>
            <div style="font-weight:600;margin-bottom:0.3rem">Laboratoire</div>
            <div style="color:#7a8099;font-size:0.85rem">
                Teste l'arbre avec tes propres exemples et observe la classification en temps réel.
            </div>
        </div>
        """, unsafe_allow_html=True)

    with col3:
        st.markdown("""
        <div class="card card-danger">
            <div style="font-size:2rem;margin-bottom:0.5rem">📊</div>
            <div style="font-weight:600;margin-bottom:0.3rem">Surapprentissage</div>
            <div style="color:#7a8099;font-size:0.85rem">
                Explore le compromis biais-variance et comprends pourquoi mémoriser ≠ apprendre.
            </div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # Key concepts section
    st.markdown("""
    <div class="card">
        <div style="font-family:'DM Serif Display',serif;font-size:1.3rem;margin-bottom:1rem">
            Les 3 types d'apprentissage
        </div>
    """, unsafe_allow_html=True)

    c1, c2, c3 = st.columns(3)
    with c1:
        st.markdown("""
        <div style="text-align:center;padding:1rem">
            <div style="font-size:1.8rem">🎓</div>
            <div style="font-weight:600;margin:0.4rem 0">Supervisé</div>
            <div class="badge badge-green">Avec étiquettes</div>
            <div style="color:#7a8099;font-size:0.82rem;margin-top:0.6rem">
                Exemples annotés spam/non-spam → le modèle apprend la règle
            </div>
        </div>
        """, unsafe_allow_html=True)
    with c2:
        st.markdown("""
        <div style="text-align:center;padding:1rem">
            <div style="font-size:1.8rem">🔍</div>
            <div style="font-weight:600;margin:0.4rem 0">Non supervisé</div>
            <div class="badge badge-safe">Sans étiquettes</div>
            <div style="color:#7a8099;font-size:0.82rem;margin-top:0.6rem">
                Grouper des clients similaires sans catégories prédéfinies
            </div>
        </div>
        """, unsafe_allow_html=True)
    with c3:
        st.markdown("""
        <div style="text-align:center;padding:1rem">
            <div style="font-size:1.8rem">🤖</div>
            <div style="font-weight:600;margin:0.4rem 0">Renforcement</div>
            <div class="badge badge-spam">Par récompense</div>
            <div style="color:#7a8099;font-size:0.82rem;margin-top:0.6rem">
                Robot qui apprend par essai-erreur grâce au feedback
            </div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("</div>", unsafe_allow_html=True)

    # Quote
    st.markdown("""
    <div style="
        margin:2rem 0;
        padding:1.5rem 2rem;
        border-left:3px solid #4fffb0;
        background:rgba(79,255,176,0.04);
        border-radius:0 10px 10px 0;
    ">
        <div style="font-family:'DM Serif Display',serif;font-size:1.2rem;font-style:italic;color:#e8eaf0">
            « Apprendre, ce n'est pas mémoriser — c'est généraliser. »
        </div>
        <div style="color:#7a8099;font-size:0.8rem;margin-top:0.5rem">
            — Principe fondamental de l'apprentissage automatique 
        </div>
    </div>
    """, unsafe_allow_html=True)

    # Stats row
    col1, col2, col3, col4 = st.columns(4)
    metrics = [
        ("12", "Exemples d'entraînement"),
        ("4", "Attributs analysés"),
        ("100%", "Taux de couverture"),
        ("3", "Nœuds de décision"),
    ]
    for col, (val, label) in zip([col1, col2, col3, col4], metrics):
        with col:
            st.metric(label, val)

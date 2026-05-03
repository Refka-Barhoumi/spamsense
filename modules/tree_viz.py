import streamlit as st
from modules.data import get_dataset, get_tree_path
import pandas as pd


def show():
    st.markdown("""
    <div class="page-header">
        <div class="page-tag">Visualisation Interactive</div>
        <h1 class="page-title">L'<span> Arbre</span> de Décision</h1>
        <p class="page-desc">
            Teste un e-mail et observe comment l'arbre prend sa décision, nœud par nœud.
        </p>
    </div>
    """, unsafe_allow_html=True)

    col_left, col_right = st.columns([1, 1], gap="large")

    with col_left:
        st.markdown("""
        <div class="card card-accent">
            <div style="font-weight:600;font-size:1rem;margin-bottom:1rem;color:#4fffb0">
                🔧 Paramètres de l'e-mail
            </div>
        """, unsafe_allow_html=True)

        auteur = st.selectbox(
            "👤 Auteur",
            options=["inconnu", "connu"],
            help="L'expéditeur est-il dans vos contacts ?"
        )
        majuscule = st.selectbox(
            "🔠 Majuscules excessives",
            options=["non", "oui"],
            help="Le texte contient-il beaucoup de majuscules ?"
        )
        html = st.selectbox(
            "📧 Contenu HTML",
            options=["non", "oui"],
            help="L'e-mail utilise-t-il du formatage HTML ?"
        )
        motcles = st.selectbox(
            "🔑 Mots-clés suspects",
            options=["non", "oui"],
            help="Contient-il des mots comme 'gratuit', 'urgent'..."
        )

        st.markdown("</div>", unsafe_allow_html=True)

        # Dataset preview
        with st.expander("📋 Voir le dataset complet (12 exemples)"):
            df = get_dataset()
            st.dataframe(df, use_container_width=True, hide_index=True)

    with col_right:
        # Run tree
        steps, result = get_tree_path(auteur, majuscule, html)

        # Tree diagram
        st.markdown("""
        <div class="card">
            <div style="font-weight:600;font-size:1rem;margin-bottom:1.2rem;color:#7a8099;text-transform:uppercase;letter-spacing:1px;font-size:0.75rem">
                Parcours de l'arbre
            </div>
        """, unsafe_allow_html=True)

        # Root node
        st.markdown("""
        <div style="text-align:center;margin-bottom:0.5rem">
            <div class="tree-node active" style="display:inline-block;min-width:200px">
                🌳 Auteur connu ?
            </div>
        </div>
        <div style="text-align:center;color:#4a5068;font-size:1.2rem">↓</div>
        """, unsafe_allow_html=True)

        for i, (title, desc, cls) in enumerate(steps):
            st.markdown(f"""
            <div style="text-align:center;margin:0.3rem 0">
                <div class="tree-node {cls}" style="display:inline-block;min-width:220px">
                    {title}<br>
                    <span style="font-size:0.75rem;opacity:0.7">{desc}</span>
                </div>
            </div>
            {"<div style='text-align:center;color:#4a5068;font-size:1.2rem'>↓</div>" if i < len(steps)-1 else ""}
            """, unsafe_allow_html=True)

        st.markdown("</div>", unsafe_allow_html=True)

        # Result
        st.markdown("<br>", unsafe_allow_html=True)
        if result == "oui":
            st.markdown("""
            <div style="
                background:rgba(255,107,107,0.1);
                border:2px solid #ff6b6b;
                border-radius:12px;
                padding:1.5rem;
                text-align:center;
            ">
                <div style="font-size:2.5rem">🚨</div>
                <div style="font-family:'DM Serif Display',serif;font-size:1.5rem;color:#ff6b6b;margin:0.3rem 0">
                    SPAM DÉTECTÉ
                </div>
                <div style="color:#7a8099;font-size:0.85rem">
                    Cet e-mail présente des caractéristiques suspectes
                </div>
            </div>
            """, unsafe_allow_html=True)
        else:
            st.markdown("""
            <div style="
                background:rgba(107,140,255,0.1);
                border:2px solid #6b8cff;
                border-radius:12px;
                padding:1.5rem;
                text-align:center;
            ">
                <div style="font-size:2.5rem">✅</div>
                <div style="font-family:'DM Serif Display',serif;font-size:1.5rem;color:#6b8cff;margin:0.3rem 0">
                    E-MAIL LÉGITIME
                </div>
                <div style="color:#7a8099;font-size:0.85rem">
                    Aucun signal suspect détecté
                </div>
            </div>
            """, unsafe_allow_html=True)

    # Code reference
    st.markdown("<br>", unsafe_allow_html=True)
    with st.expander("💻 Code Python de l'arbre manuel (TP4)"):
        st.markdown("""
        <div class="code-block">
<span class="code-kw">def</span> <span class="code-fn">predict_manual</span>(row):<br>
&nbsp;&nbsp;&nbsp;&nbsp;<span class="code-cm"># Nœud 1 : Auteur</span><br>
&nbsp;&nbsp;&nbsp;&nbsp;<span class="code-kw">if</span> row[<span class="code-str">'Auteur'</span>] == <span class="code-str">'connu'</span>:<br>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<span class="code-kw">return</span> <span class="code-str">'non'</span><br>
&nbsp;&nbsp;&nbsp;&nbsp;<span class="code-cm"># Nœud 2 : Majuscules</span><br>
&nbsp;&nbsp;&nbsp;&nbsp;<span class="code-kw">if</span> row[<span class="code-str">'Majuscule'</span>] == <span class="code-str">'oui'</span>:<br>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<span class="code-kw">return</span> <span class="code-str">'oui'</span><br>
&nbsp;&nbsp;&nbsp;&nbsp;<span class="code-cm"># Nœud 3 : HTML</span><br>
&nbsp;&nbsp;&nbsp;&nbsp;<span class="code-kw">if</span> row[<span class="code-str">'HTML'</span>] == <span class="code-str">'oui'</span>:<br>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<span class="code-kw">return</span> <span class="code-str">'oui'</span><br>
&nbsp;&nbsp;&nbsp;&nbsp;<span class="code-kw">return</span> <span class="code-str">'non'</span>
        </div>
        """, unsafe_allow_html=True)
        st.markdown("""
        > **Note** : L'attribut *MotCles* n'apparaît pas dans l'arbre car les autres attributs
        suffisent déjà à classer correctement les 12 exemples — il n'apporte pas de gain d'information supplémentaire.
        """)

import streamlit as st
import pandas as pd
from sklearn.tree import DecisionTreeClassifier, export_text
from modules.data import get_dataset

def show():
    st.markdown("""
    <div class="page-header">
        <div class="page-tag">Entraînement Interactif</div>
        <h1 class="page-title">Entraîne ton <span>Propre Modèle</span></h1>
        <p class="page-desc">
            Ajoute tes propres exemples d'e-mails et observe comment le modèle évolue en temps réel.
        </p>
    </div>
    """, unsafe_allow_html=True)

    if 'custom_data' not in st.session_state:
        st.session_state.custom_data = get_dataset().to_dict('records')

    col1, col2 = st.columns([1, 1], gap="large")

    with col1:
        st.markdown("""
        <div class="card card-accent">
            <div style="color:#4fffb0;font-weight:600;margin-bottom:1rem">➕ Ajouter un exemple</div>
        """, unsafe_allow_html=True)

        auteur = st.radio("Auteur", ["connu", "inconnu"], horizontal=True, key="t_auteur")
        motcles = st.radio("Mots-clés", ["non", "oui"], horizontal=True, key="t_mk")
        html = st.radio("HTML", ["non", "oui"], horizontal=True, key="t_html")
        maj = st.radio("Majuscules", ["non", "oui"], horizontal=True, key="t_maj")
        spam = st.radio("🏷️ C'est du spam ?", ["non", "oui"], horizontal=True, key="t_spam")

        st.markdown("</div>", unsafe_allow_html=True)

        col_a, col_b = st.columns(2)
        with col_a:
            if st.button("➕ Ajouter", use_container_width=True):
                st.session_state.custom_data.append({
                    'Auteur': auteur, 'MotCles': motcles,
                    'HTML': html, 'Majuscule': maj, 'Spam': spam
                })
                st.rerun()
        with col_b:
            if st.button("🔄 Réinitialiser", use_container_width=True):
                st.session_state.custom_data = get_dataset().to_dict('records')
                st.rerun()

        st.markdown("<br>", unsafe_allow_html=True)
        df_custom = pd.DataFrame(st.session_state.custom_data)
        n_spam = (df_custom['Spam'] == 'oui').sum()
        n_safe = (df_custom['Spam'] == 'non').sum()

        c1, c2, c3 = st.columns(3)
        with c1: st.metric("Total", len(df_custom))
        with c2: st.metric("Spam 🚨", n_spam)
        with c3: st.metric("Légitimes ✅", n_safe)

        st.dataframe(df_custom.tail(8), use_container_width=True, hide_index=True)

    with col2:
        df = pd.DataFrame(st.session_state.custom_data)
        X = pd.get_dummies(df[['Auteur','MotCles','HTML','Majuscule']])
        y = (df['Spam'] == 'oui').astype(int)

        max_depth = st.slider("Profondeur de l'arbre", 1, 8, 3)

        clf = DecisionTreeClassifier(max_depth=max_depth, random_state=0)
        clf.fit(X, y)
        acc = clf.score(X, y)

        st.markdown(f"""
        <div class="card" style="text-align:center;padding:1.5rem">
            <div style="color:#7a8099;font-size:0.75rem;text-transform:uppercase;letter-spacing:1px">Accuracy sur tout le dataset</div>
            <div style="font-family:'DM Serif Display',serif;font-size:3rem;color:#4fffb0">{acc:.0%}</div>
            <div style="color:#7a8099;font-size:0.82rem">{clf.get_n_leaves()} feuilles · {clf.tree_.node_count} nœuds</div>
        </div>
        """, unsafe_allow_html=True)

        st.markdown("<br>", unsafe_allow_html=True)
        st.markdown("""
        <div class="card">
            <div style="color:#7a8099;font-size:0.75rem;text-transform:uppercase;letter-spacing:1px;margin-bottom:0.8rem">
                Structure de l'arbre appris
            </div>
        """, unsafe_allow_html=True)

        tree_text = export_text(clf, feature_names=list(X.columns))
        st.code(tree_text, language="text")
        st.markdown("</div>", unsafe_allow_html=True)

        # Feature importance
        st.markdown("<br>", unsafe_allow_html=True)
        importances = pd.Series(clf.feature_importances_, index=X.columns)
        importances = importances[importances > 0].sort_values(ascending=False)

        if not importances.empty:
            st.markdown("""
            <div class="card card-blue">
                <div style="color:#6b8cff;font-weight:600;margin-bottom:0.8rem">📊 Importance des attributs</div>
            """, unsafe_allow_html=True)
            for feat, imp in importances.items():
                bar_w = int(imp * 100)
                st.markdown(f"""
                <div style="margin-bottom:0.6rem">
                    <div style="display:flex;justify-content:space-between;font-size:0.82rem;margin-bottom:3px">
                        <span style="color:#a8b5d8">{feat}</span>
                        <span style="color:#6b8cff">{imp:.1%}</span>
                    </div>
                    <div style="background:#1a1e2a;border-radius:4px;height:6px">
                        <div style="background:#6b8cff;width:{bar_w}%;height:6px;border-radius:4px"></div>
                    </div>
                </div>
                """, unsafe_allow_html=True)
            st.markdown("</div>", unsafe_allow_html=True)

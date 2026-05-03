import streamlit as st
import pandas as pd
from modules.data import get_dataset, predict_manual

def show():
    st.markdown("""
    <div class="page-header">
        <div class="page-tag">Expérimentation</div>
        <h1 class="page-title">Le <span>Laboratoire</span></h1>
        <p class="page-desc">
            Teste plusieurs e-mails et compare les prédictions de l'arbre manuel vs le modèle Python.
        </p>
    </div>
    """, unsafe_allow_html=True)

    # Initialize session state
    if 'test_emails' not in st.session_state:
        st.session_state.test_emails = []

    tab1, tab2 = st.tabs(["🧪 Tester un e-mail", "📋 Historique des tests"])

    with tab1:
        col1, col2 = st.columns([1, 1], gap="large")

        with col1:
            st.markdown("""
            <div class="card card-blue">
                <div style="font-weight:600;color:#6b8cff;margin-bottom:1rem">Compose ton e-mail test</div>
            """, unsafe_allow_html=True)

            auteur = st.radio("👤 Auteur", ["connu", "inconnu"], horizontal=True)
            motcles = st.radio("🔑 Mots-clés suspects", ["non", "oui"], horizontal=True)
            html = st.radio("📧 HTML", ["non", "oui"], horizontal=True)
            majuscule = st.radio("🔠 Majuscules", ["non", "oui"], horizontal=True)
            label_reel = st.radio("🏷️ Étiquette réelle (pour évaluation)", ["non", "oui"], horizontal=True)

            st.markdown("</div>", unsafe_allow_html=True)

            if st.button("🔍 Analyser cet e-mail", use_container_width=True):
                row = {
                    'Auteur': auteur,
                    'MotCles': motcles,
                    'HTML': html,
                    'Majuscule': majuscule,
                    'Spam_reel': label_reel
                }
                pred = predict_manual(row)
                row['Prediction'] = pred
                row['Correct'] = '✅' if pred == label_reel else '❌'
                st.session_state.test_emails.append(row)
                st.rerun()

        with col2:
            if st.session_state.test_emails:
                last = st.session_state.test_emails[-1]
                pred = last['Prediction']
                correct = last['Correct']

                st.markdown("""
                <div class="card">
                    <div style="color:#7a8099;font-size:0.75rem;text-transform:uppercase;letter-spacing:1px;margin-bottom:1rem">
                        Résultat de l'analyse
                    </div>
                """, unsafe_allow_html=True)

                if pred == "oui":
                    st.markdown(f"""
                    <div style="text-align:center;padding:1.5rem">
                        <div style="font-size:3rem">🚨</div>
                        <div style="font-family:'DM Serif Display',serif;font-size:2rem;color:#ff6b6b">SPAM</div>
                        <div style="margin-top:0.5rem">{correct} {'Correct !' if correct == '✅' else 'Erreur de classification'}</div>
                    </div>
                    """, unsafe_allow_html=True)
                else:
                    st.markdown(f"""
                    <div style="text-align:center;padding:1.5rem">
                        <div style="font-size:3rem">📬</div>
                        <div style="font-family:'DM Serif Display',serif;font-size:2rem;color:#6b8cff">LÉGITIME</div>
                        <div style="margin-top:0.5rem">{correct} {'Correct !' if correct == '✅' else 'Erreur de classification'}</div>
                    </div>
                    """, unsafe_allow_html=True)

                # Decision path
                st.markdown("""
                <div style="margin-top:1rem;padding-top:1rem;border-top:1px solid #242837">
                    <div style="font-size:0.8rem;color:#7a8099;margin-bottom:0.5rem">Chemin décisionnel :</div>
                """, unsafe_allow_html=True)

                path_steps = []
                if last['Auteur'] == 'connu':
                    path_steps.append("Auteur connu → ✅ Fin")
                else:
                    path_steps.append("Auteur inconnu → continuer")
                    if last['Majuscule'] == 'oui':
                        path_steps.append("Majuscules → 🚨 Spam")
                    else:
                        path_steps.append("Pas de majuscules → continuer")
                        if last['HTML'] == 'oui':
                            path_steps.append("HTML détecté → 🚨 Spam")
                        else:
                            path_steps.append("Pas de HTML → ✅ Légitime")

                for step in path_steps:
                    st.markdown(f"<div style='font-size:0.82rem;padding:3px 0;color:#a8b5d8'>→ {step}</div>", unsafe_allow_html=True)

                st.markdown("</div></div>", unsafe_allow_html=True)
            else:
                st.markdown("""
                <div class="card" style="text-align:center;padding:3rem">
                    <div style="font-size:2rem;opacity:0.3">🔍</div>
                    <div style="color:#4a5068;margin-top:0.5rem">Lance une analyse pour voir le résultat</div>
                </div>
                """, unsafe_allow_html=True)

    with tab2:
        if st.session_state.test_emails:
            df_tests = pd.DataFrame(st.session_state.test_emails)
            total = len(df_tests)
            corrects = (df_tests['Correct'] == '✅').sum()
            accuracy = corrects / total * 100

            c1, c2, c3 = st.columns(3)
            with c1:
                st.metric("Tests effectués", total)
            with c2:
                st.metric("Corrects", f"{corrects}/{total}")
            with c3:
                st.metric("Accuracy", f"{accuracy:.0f}%")

            st.markdown("<br>", unsafe_allow_html=True)
            st.dataframe(df_tests, use_container_width=True, hide_index=True)

            if st.button("🗑️ Effacer l'historique"):
                st.session_state.test_emails = []
                st.rerun()
        else:
            st.markdown("""
            <div class="card" style="text-align:center;padding:3rem">
                <div style="font-size:2rem;opacity:0.3">📋</div>
                <div style="color:#4a5068;margin-top:0.5rem">Aucun test enregistré pour l'instant</div>
            </div>
            """, unsafe_allow_html=True)

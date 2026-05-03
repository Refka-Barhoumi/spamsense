import streamlit as st
import pandas as pd
import numpy as np
import plotly.graph_objects as go
from sklearn.tree import DecisionTreeClassifier, export_text
from sklearn.model_selection import train_test_split
from modules.data import get_dataset

def show():
    st.markdown("""
    <div class="page-header">
        <div class="page-tag">Concept Clé</div>
        <h1 class="page-title">Le <span>Surapprentissage</span></h1>
        <p class="page-desc">
            Explore comment la profondeur de l'arbre affecte la généralisation.
            Un modèle qui mémorise ne généralisera pas bien sur de nouvelles données.
        </p>
    </div>
    """, unsafe_allow_html=True)

    df = get_dataset()
    X = pd.get_dummies(df[['Auteur','MotCles','HTML','Majuscule']])
    y = (df['Spam'] == 'oui').astype(int)

    # Generate synthetic extended dataset for better viz
    np.random.seed(42)
    n_synth = 60
    synth_data = []
    for _ in range(n_synth):
        auteur = np.random.choice(['connu','inconnu'])
        motcles = np.random.choice(['oui','non'])
        html = np.random.choice(['oui','non'])
        maj = np.random.choice(['oui','non'])
        # Rule with some noise
        spam = 1 if auteur == 'inconnu' and (maj == 'oui' or html == 'oui') else 0
        if np.random.random() < 0.1:  # 10% noise
            spam = 1 - spam
        synth_data.append([auteur, motcles, html, maj, spam])

    df_synth = pd.DataFrame(synth_data, columns=['Auteur','MotCles','HTML','Majuscule','Spam'])
    X_synth = pd.get_dummies(df_synth[['Auteur','MotCles','HTML','Majuscule']])
    y_synth = df_synth['Spam']

    # Align columns
    for col in X.columns:
        if col not in X_synth.columns:
            X_synth[col] = 0
    X_synth = X_synth[X.columns]

    X_train, X_test, y_train, y_test = train_test_split(X_synth, y_synth, test_size=0.3, random_state=42)

    col_left, col_right = st.columns([1, 2], gap="large")

    with col_left:
        st.markdown("""
        <div class="card card-danger">
            <div style="color:#ff6b6b;font-weight:600;margin-bottom:1rem">⚗️ Paramètre</div>
        """, unsafe_allow_html=True)

        max_depth = st.slider(
            "Profondeur maximale (max_depth)",
            min_value=1,
            max_value=10,
            value=3,
            step=1,
            help="Plus la profondeur est grande, plus l'arbre est complexe"
        )

        # Train model
        clf = DecisionTreeClassifier(max_depth=max_depth, random_state=0)
        clf.fit(X_train, y_train)
        acc_train = clf.score(X_train, y_train)
        acc_test = clf.score(X_test, y_test)
        n_leaves = clf.get_n_leaves()
        n_nodes = clf.tree_.node_count

        st.markdown("</div>", unsafe_allow_html=True)

        # Interpretation
        st.markdown("<br>", unsafe_allow_html=True)
        gap = acc_train - acc_test
        if gap < 0.05:
            status_color = "#4fffb0"
            status_icon = "✅"
            status_text = "Bon équilibre"
            status_desc = "L'arbre généralise bien."
        elif gap < 0.15:
            status_color = "#ffb86c"
            status_icon = "⚠️"
            status_text = "Légère tension"
            status_desc = "Début de surapprentissage."
        else:
            status_color = "#ff6b6b"
            status_icon = "🚨"
            status_text = "Surapprentissage !"
            status_desc = "L'arbre mémorise, il ne généralise pas."

        st.markdown(f"""
        <div class="card" style="border-color:{status_color}40;background:rgba(0,0,0,0.2)">
            <div style="text-align:center;padding:0.5rem">
                <div style="font-size:2rem">{status_icon}</div>
                <div style="font-family:'DM Serif Display',serif;font-size:1.2rem;color:{status_color};margin:0.3rem 0">{status_text}</div>
                <div style="color:#7a8099;font-size:0.82rem">{status_desc}</div>
                <div style="margin-top:1rem">
                    <div style="font-size:0.75rem;color:#7a8099">Écart train/test</div>
                    <div style="font-size:1.5rem;color:{status_color};font-family:'DM Serif Display',serif">{gap:.1%}</div>
                </div>
            </div>
        </div>
        """, unsafe_allow_html=True)

        # Stats
        c1, c2 = st.columns(2)
        with c1:
            st.metric("Nœuds", n_nodes)
        with c2:
            st.metric("Feuilles", n_leaves)

    with col_right:
        # Compute accuracy for all depths
        depths = list(range(1, 11))
        train_accs = []
        test_accs = []
        for d in depths:
            m = DecisionTreeClassifier(max_depth=d, random_state=0)
            m.fit(X_train, y_train)
            train_accs.append(m.score(X_train, y_train))
            test_accs.append(m.score(X_test, y_test))

        # Plotly chart
        fig = go.Figure()

        fig.add_trace(go.Scatter(
            x=depths, y=train_accs,
            name="Train accuracy",
            line=dict(color="#4fffb0", width=2.5),
            mode='lines+markers',
            marker=dict(size=8, color="#4fffb0"),
            fill='tozeroy',
            fillcolor='rgba(79,255,176,0.04)'
        ))

        fig.add_trace(go.Scatter(
            x=depths, y=test_accs,
            name="Test accuracy",
            line=dict(color="#ff6b6b", width=2.5, dash='dot'),
            mode='lines+markers',
            marker=dict(size=8, color="#ff6b6b"),
        ))

        # Current depth marker
        fig.add_vline(
            x=max_depth,
            line_dash="dash",
            line_color="#6b8cff",
            annotation_text=f"depth={max_depth}",
            annotation_font_color="#6b8cff"
        )

        fig.add_annotation(
            x=max_depth, y=acc_train,
            text=f"Train: {acc_train:.0%}",
            showarrow=True, arrowhead=2,
            arrowcolor="#4fffb0", font=dict(color="#4fffb0", size=11),
            ax=30, ay=-30
        )
        fig.add_annotation(
            x=max_depth, y=acc_test,
            text=f"Test: {acc_test:.0%}",
            showarrow=True, arrowhead=2,
            arrowcolor="#ff6b6b", font=dict(color="#ff6b6b", size=11),
            ax=30, ay=30
        )

        fig.update_layout(
            plot_bgcolor='rgba(0,0,0,0)',
            paper_bgcolor='rgba(0,0,0,0)',
            font=dict(family='DM Sans', color='#7a8099'),
            legend=dict(
                bgcolor='rgba(19,22,31,0.8)',
                bordercolor='#242837',
                borderwidth=1,
                font=dict(color='#e8eaf0')
            ),
            xaxis=dict(
                title="Profondeur (max_depth)",
                gridcolor='#1a1e2a',
                zerolinecolor='#242837',
                tickmode='linear',
                tick0=1, dtick=1
            ),
            yaxis=dict(
                title="Accuracy",
                gridcolor='#1a1e2a',
                zerolinecolor='#242837',
                tickformat='.0%',
                range=[0.4, 1.05]
            ),
            margin=dict(l=10, r=10, t=10, b=10),
            height=380
        )

        st.plotly_chart(fig, use_container_width=True)

        # Current metrics
        c1, c2, c3 = st.columns(3)
        with c1:
            st.metric("Train Accuracy", f"{acc_train:.0%}",
                     delta=None if max_depth == 1 else f"{acc_train - train_accs[max_depth-2]:.0%}")
        with c2:
            st.metric("Test Accuracy", f"{acc_test:.0%}")
        with c3:
            st.metric("Écart (overfitting)", f"{gap:.0%}")

    # Explanation cards
    st.markdown("<br>", unsafe_allow_html=True)
    c1, c2 = st.columns(2)
    with c1:
        st.markdown("""
        <div class="card card-accent">
            <div style="font-weight:600;margin-bottom:0.5rem">🌱 Arbre peu profond (depth ≤ 3)</div>
            <div style="color:#7a8099;font-size:0.85rem;line-height:1.6">
                Modèle simple → moins de risque de mémorisation.
                La règle apprise est compréhensible et généralisable.
                Peut souffrir d'un <strong style="color:#4fffb0">sous-apprentissage</strong> si trop limité.
            </div>
        </div>
        """, unsafe_allow_html=True)
    with c2:
        st.markdown("""
        <div class="card card-danger">
            <div style="font-weight:600;margin-bottom:0.5rem">🌲 Arbre très profond (depth ≥ 7)</div>
            <div style="color:#7a8099;font-size:0.85rem;line-height:1.6">
                Modèle complexe → <strong style="color:#ff6b6b">surapprentissage</strong>.
                L'arbre mémorise les exemples d'entraînement mais échoue sur les nouveaux.
                100% train ≠ 100% en production !
            </div>
        </div>
        """, unsafe_allow_html=True)

    # Code block
    with st.expander("💻 Code Python — Entraîner avec max_depth"):
        st.markdown("""
        <div class="code-block">
<span class="code-kw">from</span> sklearn.tree <span class="code-kw">import</span> DecisionTreeClassifier<br>
<span class="code-kw">from</span> sklearn.model_selection <span class="code-kw">import</span> train_test_split<br><br>
X = pd.get_dummies(df[[<span class="code-str">'Auteur'</span>,<span class="code-str">'MotCles'</span>,<span class="code-str">'HTML'</span>,<span class="code-str">'Majuscule'</span>]])<br>
y = df[<span class="code-str">'Spam'</span>]<br><br>
X_train, X_test, y_train, y_test = <span class="code-fn">train_test_split</span>(X, y, test_size=<span class="code-num">0.3</span>)<br><br>
clf = <span class="code-fn">DecisionTreeClassifier</span>(max_depth=<span class="code-num">3</span>, random_state=<span class="code-num">0</span>)<br>
clf.<span class="code-fn">fit</span>(X_train, y_train)<br><br>
<span class="code-fn">print</span>(clf.<span class="code-fn">score</span>(X_train, y_train))  <span class="code-cm"># Train accuracy</span><br>
<span class="code-fn">print</span>(clf.<span class="code-fn">score</span>(X_test, y_test))   <span class="code-cm"># Test accuracy</span>
        </div>
        """, unsafe_allow_html=True)

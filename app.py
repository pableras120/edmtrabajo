
import streamlit as st
import pandas as pd
import geopandas as gpd

# =========================
# 1. LOAD DATA
# =========================
df = gpd.read_file("data/final.gpkg")

# =========================
# 2. SIDEBAR
# =========================
st.sidebar.title("Configuración")

tipo_negocio = st.sidebar.selectbox(
    "Tipo de negocio",
    [
        "Kiosco",
        "Turismo",
        "Restaurante",
        "Cafetería",
        "Floristería",
        "Tienda",
        "Oficina"
    ]
)

show_clusters = st.sidebar.checkbox("Mostrar clusters", value=True)

# =========================
# 3. SCORE MAP
# =========================
score_map = {
    "Kiosco": "score_kiosco",
    "Turismo": "score_turismo",
    "Restaurante": "score_restaurante",
    "Cafetería": "score_cafeteria",
    "Floristería": "score_floristeria",
    "24H": "score_tienda",
    "Oficina": "score_oficina"
}

score_col = score_map[tipo_negocio]

# =========================
# 4. TITLE
# =========================
st.title("Valencia Business Location Advisor")

st.write("""
Aplicación que recomienda barrios óptimos en Valencia
según el tipo de negocio usando datos abiertos y Machine Learning.
""")

# =========================
# 5. EXPLANATION MAP
# =========================
st.subheader("¿Qué muestra el mapa?")

st.write("""
El mapa representa los barrios de Valencia.
Los colores indican la idoneidad del barrio para el tipo de negocio seleccionado:
- Color más intenso → mejor oportunidad
- Color más claro → menor atractivo
""")

# =========================
# 6. TOP RANKING
# =========================
ranking = (df.sort_values(score_col, ascending=False)[["clean", score_col]].head(10))

st.subheader(f"Top 10 barrios para {tipo_negocio}")
st.dataframe(ranking)

mejor = ranking.iloc[0]

st.success(
    f"📍 Mejor barrio recomendado: {mejor['clean']} "
    f"(score: {mejor[score_col]:.3f})"
)

st.bar_chart(ranking.set_index("clean"))

# =========================
# 7. MAP SCORE
# =========================
st.subheader("Mapa de idoneidad")

mapa_score = df.explore(
    column=score_col,
    tooltip=["clean", score_col],
    cmap="viridis"
)

st.components.v1.html(mapa_score._repr_html_(), height=700)

# =========================
# 8. CLUSTER EXPLANATION
# =========================
st.subheader("¿Qué es el clustering?")

st.write("""
El clustering agrupa barrios similares según sus características
(comercio, turismo, equipamientos, etc.).

Cada cluster representa un tipo de zona:
- Cluster 0 → zonas residenciales
- Cluster 1 → zonas comerciales
- Cluster 2 → zonas turísticas
""")

# =========================
# 9. CLUSTER LABELS (MEJOR QUE NÚMEROS)
# =========================

cluster_labels = {
    0: "Residencial",
    1: "Comercial",
    2: "Turística"
}

df["cluster_label"] = df["cluster"].map(cluster_labels)

st.subheader("Barrios por tipo de zona")

st.dataframe(
    df[["clean", "cluster_label"]]
    .sort_values("cluster_label")
)

# =========================
# 10. MAP CLUSTERS
# =========================
if show_clusters:
    st.subheader("Mapa de clusters")

    mapa_cluster = df.explore(
        column="cluster_label",
        categorical=True,
        tooltip=["clean", "cluster_label"],
        cmap = "Set1"
    )

    st.components.v1.html(mapa_cluster._repr_html_(), height=700)

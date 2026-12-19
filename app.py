import streamlit as st

# Configuration de la page
st.set_page_config(
    page_title="Prédiction de l'obésité",
    page_icon="🏥",
    layout="wide"
)

# Titre
st.title("🏥 Système de prédiction de l'obésité")

st.write(
    "Bienvenue dans notre application de prédiction "
    "du niveau d'obésité à partir des caractéristiques d'un individu."
)

st.divider()

# Informations personnelles
st.header("1. Informations personnelles")

col1, col2 = st.columns(2)

with col1:
    age = st.number_input("Âge", min_value=1, max_value=100, value=25)
    sexe = st.selectbox("Sexe", ["Femme", "Homme"])
    taille = st.number_input("Taille (m)", min_value=1.0, max_value=2.5, value=1.65)

with col2:
    poids = st.number_input("Poids (kg)", min_value=20.0, max_value=300.0, value=65.0)
    historique = st.selectbox(
        "Antécédents familiaux de surpoids",
        ["Oui", "Non"]
    )

st.divider()

# Habitudes de vie
st.header("2. Habitudes de vie")

activite = st.selectbox(
    "Fréquence d'activité physique",
    ["Jamais", "Rarement", "Parfois", "Régulièrement"]
)

alimentation = st.selectbox(
    "Fréquence de consommation de légumes",
    ["Faible", "Moyenne", "Élevée"]
)

repas = st.selectbox(
    "Nombre de repas principaux par jour",
    [1, 2, 3, 4, 5]
)

transport = st.selectbox(
    "Moyen de transport habituel",
    ["À pied", "Vélo", "Transport public", "Voiture", "Moto"]
)

st.divider()

# Bouton
if st.button("Lancer la prédiction"):
    st.info(
        "Interface créée ! La connexion au modèle "
        "Gradient Boosting sera ajoutée à l'étape suivante."
    )
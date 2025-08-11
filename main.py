import streamlit as st
from deep_translator import GoogleTranslator

# Configuration de la page
st.set_page_config(page_title="Traducteur Portugais → Français", page_icon="🌍")

st.title("🌍 Traducteur Portugais → Français")
st.write("Entrez un texte en portugais, et je vais le traduire en français.")

# Zone de saisie
texte_portugais = st.text_area("Texte en portugais :", height=200)

# Bouton
if st.button("Traduire"):
    if texte_portugais.strip():
        try:
            traduction = GoogleTranslator(source="pt", target="fr").translate(texte_portugais)
            st.subheader("Traduction en français :")
            st.success(traduction)
        except Exception as e:
            st.error(f"Erreur lors de la traduction : {e}")
    else:
        st.warning("Veuillez entrer un texte en portugais.")

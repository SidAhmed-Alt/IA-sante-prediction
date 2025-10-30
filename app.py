
import streamlit as st
import pandas as pd
import numpy as np

st.title("🩺 IA Santé – Prédiction (Exemple minimal)")

st.write("Cette application illustre un prototype de prédiction basé sur Stress, ICS, SCG, Âge et Poste de nuit.")

stress = st.slider("Stress (1–5)", 1.0, 5.0, 3.0, 0.1)
ics = st.slider("ICS (0–4)", 0, 4, 1, 1)
scg = st.slider("SCG (0–10)", 0.0, 10.0, 7.0, 0.1)
age = st.number_input("Âge", 18, 75, 40)
poste_nuit = st.selectbox("Poste de nuit", ["Non","Oui"])

# Formule simple logistique
z = 0.9*stress + 0.7*ics - 0.45*scg + 0.015*age + (0.35 if poste_nuit=="Oui" else 0) - 1.5
proba = 1/(1+np.exp(-z))

classe = "À risque" if proba >= 0.5 else "Stable"

st.metric("Probabilité de risque", f"{proba*100:.1f}%")
st.metric("Classe", classe)

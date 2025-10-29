import streamlit as st
from tensorflow.keras.models import load_model
import numpy as np
from PIL import Image


st.set_page_config(page_title="Poubelle intelligente", page_icon="♻️", layout="centered")


@st.cache_resource
def load():
    return load_model('best_estimator.keras', compile=False)


# Chargement du modèle
model = load()


def preprocess(upload):
    img = Image.open(upload).convert("RGB")
    img = img.resize((224, 224))
    arr = np.asarray(img, dtype=np.float32) / 255.0
    arr = np.expand_dims(arr, axis=0)
    return arr, img


def predict_prob(upload):
    x, img = preprocess(upload)
    prob = float(model.predict(x, verbose=0)[0][0])
    return prob, img


st.title("Application de Poubelle intelligente")

# Contrôles latéraux
st.sidebar.header("Paramètres")
threshold = st.sidebar.slider("Seuil de décision (%)", min_value=1, max_value=99, value=50, step=1)
st.sidebar.caption("Au-dessus du seuil → recyclable, sinon → non recyclable")

# Méthode d'entrée
source = st.radio("Source de l'image", ["Importer une image", "Prendre une photo"], horizontal=True)

uploaded = None
if source == "Importer une image":
    uploaded = st.file_uploader("Chargez l'image de votre objet", type=['png', 'jpeg', 'jpg'])
else:
    uploaded = st.camera_input("Prenez une photo")

c1, c2 = st.columns(2)

if uploaded:
    try:
        prob, img = predict_prob(uploaded)
        c1.image(img, caption="Image chargée", use_container_width=True)

        pro_rec = int(round(prob * 100))
        decision_recyclable = pro_rec >= threshold

        # Affichage décision + probabilité
        if decision_recyclable:
            c2.success(f"Recyclable avec {pro_rec}% de confiance (seuil {threshold}%).")
        else:
            c2.info(f"Non recyclable avec {100 - pro_rec}% de confiance (seuil {threshold}%).")

        # Barre de confiance
        c2.write("Confiance recyclable")
        c2.progress(pro_rec)
        c2.write(f"Probabilité brute (recyclable) : {prob:.3f}")
    except Exception as e:
        st.error(f"Erreur lors du traitement de l’image : {e}")

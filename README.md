# 🗑️ Poubelle Intelligente

Une application Streamlit qui utilise l'intelligence artificielle pour classer automatiquement les déchets en **recyclables** ou **non recyclables** à partir d'images.

## Fonctionnalités

- 📸 **Prise de photo** en temps réel via la caméra
- 📁 **Import d'images** (PNG, JPEG, JPG)
- 🎯 **Seuil de décision ajustable** (1-99%)
- 📊 **Barre de confiance visuelle** 
- 🔄 **Cache du modèle** pour des performances optimales
- 📱 **Interface responsive** et intuitive

## Installation

### Prérequis
- Python 3.10 ou supérieur
- pip (gestionnaire de paquets Python)

### Étapes d'installation

1. **Cloner le repository**
```bash
git clone <poubelle-intelligente>
cd poubelle-intelligente
```

2. **Créer un environnement virtuel** (recommandé)
```bash
python -m venv env
# Windows
env\Scripts\activate
# Linux/Mac
source env/bin/activate
```

3. **Installer les dépendances**
```bash
pip install -r requirements.txt
```

4. **Télécharger le modèle pré-entraîné**
   - Assurez-vous que le fichier `best_estimator.keras` est présent dans le répertoire principal
   - Ce modèle a été entraîné sur le dataset [Waste Classification Data](https://www.kaggle.com/datasets/techsash/waste-classification-data)

## Utilisation

### Lancer l'application
```bash
streamlit run app.py
```

L'application sera accessible à l'adresse : `http://localhost:8501`

### Comment utiliser

1. **Choisir la source d'image** :
   - 📁 **Importer une image** : cliquez sur "Browse files" et sélectionnez votre image
   - 📸 **Prendre une photo** : cliquez sur "Take a photo" pour utiliser votre caméra

2. **Ajuster le seuil** (optionnel) :
   - Utilisez le slider dans la barre latérale pour modifier le seuil de décision
   - Par défaut : 50% (au-dessus = recyclable, en-dessous = non recyclable)

3. **Interpréter les résultats** :
   - L'image chargée s'affiche à gauche
   - La classification et la confiance s'affichent à droite
   - La barre de progression montre le niveau de confiance

## Modèle IA

- **Architecture** : Modèle de classification binaire (Recyclable/Non-recyclable)
- **Dataset** : [Waste Classification Data](https://www.kaggle.com/datasets/techsash/waste-classification-data)
- **Prétraitement** : Redimensionnement à 224x224 pixels, normalisation (÷255)
- **Format d'entrée** : Images RGB, 224x224x3

## Structure du projet

```
poubelle-intelligente/
├── app.py                    # Application Streamlit principale
├── best_estimator.keras     # Modèle pré-entraîné
├── requirements.txt         # Dépendances Python
├── README.md               # Documentation
├── Poubelle_intelligente.ipynb  # Notebook d'entraînement
└── env/                    # Environnement virtuel (si créé)
```

## Développement

### Notebook d'entraînement
Le fichier `Poubelle_intelligente.ipynb` contient :
- Téléchargement du dataset depuis Kaggle
- Prétraitement des images avec `ImageDataGenerator`
- Entraînement du modèle de classification
- Visualisation des résultats

### Personnalisation
- **Modifier le seuil par défaut** : Changez `value=50` dans `st.sidebar.slider()`
- **Ajouter de nouvelles classes** : Modifiez la logique de prédiction dans `predict_prob()`
- **Changer la taille d'image** : Modifiez `(224, 224)` dans `preprocess()`


## Performance

- **Temps de prédiction** : ~100-500ms par image (selon la machine)
- **Mémoire** : ~200-500MB (modèle + cache)
- **Compatibilité** : Windows, macOS, Linux

## Contribution

Les contributions sont les bienvenues ! N'hésitez pas à :
- Signaler des bugs
- Proposer de nouvelles fonctionnalités
- Améliorer la documentation
- Optimiser les performances

## Remerciements

- Dataset : [Waste Classification Data](https://www.kaggle.com/datasets/techsash/waste-classification-data) par techsash
- Framework : [Streamlit](https://streamlit.io/) et [TensorFlow](https://tensorflow.org/)
- Icônes : [Streamlit Icons](https://streamlit.io/)

---

**Projet réalisé par Abdourahamane LY — Chimiste Environnemental & Data Scientist engagé pour la planète 🌱**


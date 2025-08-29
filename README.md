# Générateur de Cartes Dobble

Ce script Python génère automatiquement des cartes de type Dobble à partir d'images de logo. Chaque carte contient plusieurs symboles avec des rotations et tailles aléatoires.

## Installation

1. Assurez-vous d'avoir Python 3.7+ installé
2. Les packages nécessaires (Pillow, numpy) sont déjà installés dans l'environnement virtuel

## Structure des dossiers

```
projet/
├── config.py                 # Configuration (à modifier selon vos besoins)
├── generateur_dobble.py      # Script principal
├── logos/                    # Dossier contenant vos images de logo
│   ├── logo1.png
│   ├── logo2.jpg
│   └── ...
└── cartes_generees/          # Dossier de sortie (créé automatiquement)
    ├── carte_001.png
    ├── carte_002.png
    └── ...
```

## Utilisation

### 1. Préparer les logos
- Créez un dossier `logos/` dans le répertoire du projet
- Ajoutez vos images de logo (formats supportés : PNG, JPG, JPEG, GIF, BMP, TIFF)
- Assurez-vous d'avoir au moins autant de logos que de symboles par carte

### 2. Configurer le script
Modifiez le fichier `config.py` selon vos besoins :

```python
# Exemple de configuration
NOMBRE_SYMBOLES_PAR_CARTE = 8    # Nombre de symboles par carte
TAILLE_MIN_SYMBOLE = 80          # Taille minimum en pixels
TAILLE_MAX_SYMBOLE = 120         # Taille maximum en pixels
TAILLE_CARTE = (400, 400)        # Taille de la carte
NOMBRE_CARTES = 10               # Nombre de cartes à générer
```

### 3. Lancer la génération
```bash
python generateur_dobble.py
```

## Paramètres configurables

Le fichier `config.py` contient tous les paramètres modifiables :

- **Dossiers** : Chemins des dossiers source et destination
- **Symboles** : Nombre par carte, taille min/max
- **Cartes** : Dimensions, couleur de fond, format de sortie
- **Rotations** : Angle minimum et maximum
- **Placement** : Marges, anti-chevauchement
- **Qualité** : Antialiasing, qualité JPEG

## Fonctionnalités

- ✅ Rotation aléatoire des symboles (0-360°)
- ✅ Taille aléatoire dans une plage définie
- ✅ Placement automatique sans chevauchement
- ✅ Support de multiples formats d'images
- ✅ Configuration séparée facilement modifiable
- ✅ Gestion des transparences
- ✅ Antialiasing pour une meilleure qualité

## Exemples de modification

Pour changer le nombre de symboles par carte :
```python
NOMBRE_SYMBOLES_PAR_CARTE = 6  # Au lieu de 8
```

Pour des cartes plus grandes :
```python
TAILLE_CARTE = (600, 600)  # Au lieu de (400, 400)
```

Pour des rotations limitées :
```python
ROTATION_MIN = -45  # Rotation entre -45° et +45°
ROTATION_MAX = 45
```

## Résolution de problèmes

- **"Le dossier 'logos' n'existe pas"** : Créez le dossier et ajoutez vos images
- **"Pas assez de logos"** : Ajoutez plus d'images ou réduisez `NOMBRE_SYMBOLES_PAR_CARTE`
- **Symboles qui se chevauchent** : Augmentez `TAILLE_CARTE` ou réduisez `TAILLE_MAX_SYMBOLE`
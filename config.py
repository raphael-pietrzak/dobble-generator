# Configuration pour la génération de cartes Dobble
# Modifiez ces valeurs selon vos besoins

# Dossiers
DOSSIER_LOGOS = "logos"  # Dossier contenant les images de logo
DOSSIER_SORTIE = "cartes_generees"  # Dossier de sortie pour les cartes

# Paramètres des symboles
NOMBRE_SYMBOLES_PAR_CARTE = 6  # Nombre de symboles par carte
TAILLE_MIN_SYMBOLE = 60  # Taille minimum d'un symbole en pixels
TAILLE_MAX_SYMBOLE = 80  # Taille maximum d'un symbole en pixels

# Paramètres des cartes
TAILLE_CARTE = (400, 400)  # Taille de la carte (largeur, hauteur) en pixels
COULEUR_FOND = (255, 255, 255, 0)  # Couleur de fond transparente
COULEUR_CARTE = (255, 255, 255)  # Couleur de l'arrière-plan de la carte
FORMAT_SORTIE = "PNG"  # Format des images de sortie (PNG, JPEG, etc.)

# Paramètres de rotation
ROTATION_MIN = 0  # Rotation minimum en degrés
ROTATION_MAX = 360  # Rotation maximum en degrés

# Nombre de cartes à générer
NOMBRE_CARTES = 31

# Extensions d'images acceptées
EXTENSIONS_IMAGES = ['.png', '.jpg', '.jpeg', '.gif', '.bmp', '.tiff', '.svg', '.webp']

# Paramètres de placement en cercle (comme un vrai Dobble)
RAYON_CARTE = 180  # Rayon de la carte ronde en pixels
RAYON_CERCLE_CENTRAL = 60  # Rayon pour le placement du symbole central
RAYON_CERCLE_EXTERIEUR = 140  # Rayon pour le placement des symboles extérieurs
POSITION_CENTRALE = True  # Un symbole au centre de la carte

# Paramètres de qualité
QUALITE_JPEG = 95  # Qualité pour les images JPEG (1-100)
ANTIALIASING = True  # Utiliser l'antialiasing pour les rotations

# Paramètres visuels
BORDURE_CARTE = 3  # Épaisseur de la bordure de la carte en pixels
COULEUR_BORDURE = (200, 200, 200)  # Couleur de la bordure (gris clair)
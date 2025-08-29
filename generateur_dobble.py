#!/usr/bin/env python3
"""
Générateur de cartes Dobble
Génère des cartes avec des logos disposés en cercle comme sur un vrai Dobble.
Utilise la mathématique des plans projectifs pour garantir qu'il y ait exactement
un symbole en commun entre chaque paire de cartes.
"""

import os
import random
import math
from PIL import Image, ImageDraw
import config

class GenerateurCartesDobble:
    def __init__(self):
        self.logos = []
        self.positions_fixes = []
        self.combinaisons_cartes = []
        self.charger_logos()
        self.calculer_positions_fixes()
        self.generer_combinaisons_dobble()
    
    def charger_logos(self):
        """Charge tous les logos du dossier spécifié dans la configuration."""
        if not os.path.exists(config.DOSSIER_LOGOS):
            print(f"Erreur : Le dossier '{config.DOSSIER_LOGOS}' n'existe pas.")
            print(f"Créez le dossier et ajoutez-y vos images de logo.")
            return
        
        for fichier in os.listdir(config.DOSSIER_LOGOS):
            nom, ext = os.path.splitext(fichier.lower())
            if ext in config.EXTENSIONS_IMAGES:
                chemin_logo = os.path.join(config.DOSSIER_LOGOS, fichier)
                try:
                    # Vérifier que l'image peut être ouverte
                    with Image.open(chemin_logo) as img:
                        self.logos.append(chemin_logo)
                        print(f"Logo chargé : {fichier}")
                except Exception as e:
                    print(f"Erreur lors du chargement de {fichier} : {e}")
        
        print(f"Total de {len(self.logos)} logos chargés.")
        
        if len(self.logos) < 31:
            print(f"Attention : Il faut 31 symboles différents pour un jeu Dobble complet. Vous n'en avez que {len(self.logos)}.")
    
    def calculer_positions_fixes(self):
        """Calcule les positions fixes des symboles en cercle (toujours les mêmes positions)."""
        self.positions_fixes = []
        centre = config.TAILLE_CARTE[0] // 2
        
        if config.POSITION_CENTRALE:
            # Position centrale fixe
            self.positions_fixes.append((centre, centre))
            # 5 positions fixes sur le cercle extérieur
            nombre_positions_cercle = 5
        else:
            # 6 positions fixes sur le cercle extérieur
            nombre_positions_cercle = 6
        
        # Calculer les positions fixes sur le cercle extérieur
        for i in range(nombre_positions_cercle):
            angle = (2 * math.pi * i) / nombre_positions_cercle
            x = centre + config.RAYON_CERCLE_EXTERIEUR * math.cos(angle)
            y = centre + config.RAYON_CERCLE_EXTERIEUR * math.sin(angle)
            self.positions_fixes.append((int(x), int(y)))
        
        print(f"Positions fixes calculées : {len(self.positions_fixes)} positions")
    
    def generer_combinaisons_dobble(self):
        """Génère les combinaisons de symboles selon la règle mathématique du Dobble."""
        # Pour un jeu Dobble avec n=6 symboles par carte et q=5 (ordre du plan projectif)
        # On a q²+q+1 = 31 symboles et 31 cartes
        
        q = 5  # Ordre du plan projectif
        nb_symboles = q * q + q + 1  # 31
        nb_cartes = nb_symboles  # 31
        symboles_par_carte = q + 1  # 6
        
        # Initialiser toutes les cartes
        cartes = [set() for _ in range(nb_cartes)]
        
        # Première carte : symboles 0 à 5
        for i in range(symboles_par_carte):
            cartes[0].add(i)
        
        # Cartes 1 à 5 : chacune contient le symbole 0 et forme une "ligne" du plan projectif
        for i in range(1, q + 1):
            cartes[i].add(0)  # Symbole commun avec la première carte
            for j in range(q):
                symbole = q + 1 + (i - 1) * q + j
                cartes[i].add(symbole)
        
        # Cartes 6 à 30 : construction basée sur le plan projectif
        carte_idx = q + 1
        for i in range(1, q + 1):
            for j in range(q):
                cartes[carte_idx].add(i)  # Un symbole de la première carte
                for k in range(q):
                    symbole = q + 1 + k * q + ((j + (i - 1) * k) % q)
                    cartes[carte_idx].add(symbole)
                carte_idx += 1
        
        # Convertir en listes et stocker
        self.combinaisons_cartes = [list(carte) for carte in cartes]
        
        print(f"Combinaisons générées : {len(self.combinaisons_cartes)} cartes avec {len(self.combinaisons_cartes[0])} symboles chacune")
        
        # Vérification : chaque paire de cartes doit avoir exactement 1 symbole en commun
        symboles_communs = []
        for i in range(len(self.combinaisons_cartes)):
            for j in range(i + 1, len(self.combinaisons_cartes)):
                communs = set(self.combinaisons_cartes[i]) & set(self.combinaisons_cartes[j])
                symboles_communs.append(len(communs))
        
        if all(x == 1 for x in symboles_communs):
            print("✓ Vérification réussie : chaque paire de cartes a exactement 1 symbole en commun")
        else:
            print("✗ Erreur dans la génération des combinaisons")
    
    def redimensionner_logo(self, logo, taille_cible):
        """Redimensionne un logo en gardant les proportions."""
        largeur_orig, hauteur_orig = logo.size
        ratio = min(taille_cible / largeur_orig, taille_cible / hauteur_orig)
        
        nouvelle_largeur = int(largeur_orig * ratio)
        nouvelle_hauteur = int(hauteur_orig * ratio)
        
        if config.ANTIALIASING:
            return logo.resize((nouvelle_largeur, nouvelle_hauteur), Image.Resampling.LANCZOS)
        else:
            return logo.resize((nouvelle_largeur, nouvelle_hauteur))
    
    def faire_rotation(self, logo, angle):
        """Applique une rotation à un logo."""
        if config.ANTIALIASING:
            return logo.rotate(angle, expand=True, fillcolor=(255, 255, 255, 0))
        else:
            return logo.rotate(angle, expand=True)
    
    def creer_carte_ronde(self):
        """Crée l'arrière-plan rond de la carte."""
        taille = config.TAILLE_CARTE[0]
        centre = taille // 2
        
        # Créer une image transparente
        carte = Image.new('RGBA', config.TAILLE_CARTE, config.COULEUR_FOND)
        draw = ImageDraw.Draw(carte)
        
        # Dessiner le cercle de fond
        x1 = centre - config.RAYON_CARTE
        y1 = centre - config.RAYON_CARTE
        x2 = centre + config.RAYON_CARTE
        y2 = centre + config.RAYON_CARTE
        
        draw.ellipse([x1, y1, x2, y2], fill=config.COULEUR_CARTE)
        
        # Dessiner la bordure si nécessaire
        if config.BORDURE_CARTE > 0:
            for i in range(config.BORDURE_CARTE):
                draw.ellipse([x1-i, y1-i, x2+i, y2+i], outline=config.COULEUR_BORDURE, width=1)
        
        return carte
    
    def est_dans_cercle(self, x, y, centre_x, centre_y, rayon):
        """Vérifie si un point est dans un cercle."""
        distance = math.sqrt((x - centre_x)**2 + (y - centre_y)**2)
        return distance <= rayon
    
    def generer_carte(self, numero_carte):
        """Génère une carte avec des logos disposés aux positions fixes."""
        if numero_carte > len(self.combinaisons_cartes):
            print(f"Erreur : Numéro de carte {numero_carte} invalide")
            return None
            
        if len(self.logos) < 31:
            print(f"Erreur : Pas assez de logos ({len(self.logos)}) pour générer les 31 symboles nécessaires.")
            return None
        
        # Créer l'arrière-plan rond
        carte = self.creer_carte_ronde()
        
        # Obtenir la combinaison de symboles pour cette carte
        symboles_carte = self.combinaisons_cartes[numero_carte - 1]
        
        for i, indice_symbole in enumerate(symboles_carte):
            try:
                # Utiliser le logo correspondant à l'indice du symbole
                chemin_logo = self.logos[indice_symbole % len(self.logos)]
                position = self.positions_fixes[i]
                
                # Charger le logo
                with Image.open(chemin_logo) as logo_orig:
                    # Convertir en RGBA si nécessaire
                    if logo_orig.mode != 'RGBA':
                        logo = logo_orig.convert('RGBA')
                    else:
                        logo = logo_orig.copy()
                
                # Générer une taille aléatoire (plus petite pour le centre)
                if i == 0 and config.POSITION_CENTRALE:
                    # Symbole central légèrement plus petit
                    taille_symbole = random.randint(
                        int(config.TAILLE_MIN_SYMBOLE * 0.8), 
                        int(config.TAILLE_MAX_SYMBOLE * 0.8)
                    )
                else:
                    taille_symbole = random.randint(config.TAILLE_MIN_SYMBOLE, config.TAILLE_MAX_SYMBOLE)
                
                # Redimensionner
                logo_redimensionne = self.redimensionner_logo(logo, taille_symbole)
                
                # Générer un angle de rotation aléatoire
                angle_rotation = random.randint(config.ROTATION_MIN, config.ROTATION_MAX)
                
                # Appliquer la rotation
                logo_final = self.faire_rotation(logo_redimensionne, angle_rotation)
                
                # Calculer la position de collage (centrer le logo sur la position fixe)
                largeur_logo, hauteur_logo = logo_final.size
                x_coller = position[0] - largeur_logo // 2
                y_coller = position[1] - hauteur_logo // 2
                
                # Vérifier que le logo reste dans les limites de la carte ronde
                centre_carte = config.TAILLE_CARTE[0] // 2
                if self.est_dans_cercle(position[0], position[1], centre_carte, centre_carte, config.RAYON_CARTE - taille_symbole//2):
                    # Coller le logo sur la carte
                    carte.paste(logo_final, (x_coller, y_coller), logo_final)
                
            except Exception as e:
                print(f"Erreur lors du traitement du symbole {indice_symbole} : {e}")
        
        return carte
    
    def generer_toutes_les_cartes(self):
        """Génère toutes les cartes selon la configuration."""
        if not self.logos:
            print("Aucun logo chargé. Impossible de générer des cartes.")
            return
        
        # Créer le dossier de sortie s'il n'existe pas
        os.makedirs(config.DOSSIER_SORTIE, exist_ok=True)
        
        print(f"Génération de {config.NOMBRE_CARTES} cartes...")
        
        for i in range(config.NOMBRE_CARTES):
            print(f"Génération de la carte {i + 1}/{config.NOMBRE_CARTES}...")
            carte = self.generer_carte(i + 1)
            
            if carte:
                nom_fichier = f"carte_{i + 1:03d}.{config.FORMAT_SORTIE.lower()}"
                chemin_fichier = os.path.join(config.DOSSIER_SORTIE, nom_fichier)
                
                # Convertir en RGB si nécessaire pour JPEG
                if config.FORMAT_SORTIE.upper() == 'JPEG':
                    carte_rgb = Image.new('RGB', carte.size, config.COULEUR_CARTE)
                    carte_rgb.paste(carte, mask=carte.split()[-1] if carte.mode == 'RGBA' else None)
                    carte_rgb.save(chemin_fichier, format=config.FORMAT_SORTIE, quality=config.QUALITE_JPEG)
                else:
                    carte.save(chemin_fichier, format=config.FORMAT_SORTIE)
                
                print(f"Carte sauvegardée : {chemin_fichier}")
        
        print(f"Génération terminée ! {config.NOMBRE_CARTES} cartes créées dans le dossier '{config.DOSSIER_SORTIE}'.")

def main():
    """Fonction principale."""
    print("=== Générateur de Cartes Dobble ===")
    print(f"Configuration chargée depuis config.py")
    print(f"Dossier de logos : {config.DOSSIER_LOGOS}")
    print(f"Dossier de sortie : {config.DOSSIER_SORTIE}")
    print(f"Nombre de symboles par carte : {config.NOMBRE_SYMBOLES_PAR_CARTE}")
    print(f"Taille des cartes : {config.TAILLE_CARTE}")
    print(f"Placement en cercle : Rayon {config.RAYON_CARTE} pixels")
    print()
    
    generateur = GenerateurCartesDobble()
    generateur.generer_toutes_les_cartes()

if __name__ == "__main__":
    main()
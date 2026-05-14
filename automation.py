# ==========================================================
#      FILE AUTOMATION SCRIPT - CODEALPHA
# ==========================================================
# Objectif :
# Déplacer automatiquement les fichiers .jpg
# depuis un dossier source vers un dossier Images.
# ==========================================================

import os
import shutil


# 1. DÉFINITION DES DOSSIERS
source_folder = "C:/CodeAlpha_FileAutomation/SourceFiles"
destination_folder = "C:/CodeAlpha_FileAutomation/Images"


# 2. VÉRIFICATION DU DOSSIER SOURCE
if not os.path.exists(source_folder):
    print("Erreur : le dossier source n'existe pas.")
    exit()


# 3. CRÉATION DU DOSSIER DESTINATION
if not os.path.exists(destination_folder):
    os.makedirs(destination_folder)
    print("Dossier Images créé.")


# 4. LECTURE DES FICHIERS
image_files = os.listdir(source_folder)


# 5. COMPTEUR DE FICHIERS
moved_count = 0


# 6. PARCOURS DES FICHIERS
for filename in image_files:

    if filename.endswith(".jpg"):

        source_path = os.path.join(source_folder, filename)
        destination_path = os.path.join(destination_folder, filename)

        shutil.move(source_path, destination_path)

        print("Image déplacée :", filename)

        moved_count += 1


# 7. RÉSUMÉ FINAL
print("\n--- RÉSUMÉ ---")
print("Total images déplacées :", moved_count)
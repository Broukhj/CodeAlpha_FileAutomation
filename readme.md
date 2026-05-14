# 📁 File Automation Tool - CodeAlpha

## 📌 Description
Ce projet est un script Python d’automatisation développé dans le cadre du stage CodeAlpha.

Il permet de trier automatiquement les fichiers d’un dossier en déplaçant les images `.jpg` vers un dossier dédié.

---

## 🚀 Fonctionnalités
- Lecture automatique des fichiers d’un dossier
- Détection des fichiers `.jpg`
- Déplacement automatique vers un dossier Images
- Gestion des autres types de fichiers (affichage simple)
- Création automatique du dossier destination si nécessaire

---

## 🧠 Concepts utilisés
- Python (niveau débutant/intermédiaire)
- Modules `os` et `shutil`
- Gestion de fichiers et dossiers
- Conditions (`if / elif`)
- Boucles (`for`)
- Automatisation de tâches

---

## 📂 Structure du projet

SourceFiles/ → fichiers à traiter
Images/ → fichiers déplacés
automation.py → script principal

---

## 🛠️ Installation

1. Installer Python (si nécessaire)
2. Placer le script dans le dossier principal
3. Créer les dossiers SourceFiles/ et Images/
4. Ajouter des fichiers dans SourceFiles/

---

## ⚙️ Utilisation

Ouvrir un terminal dans le dossier et lancer le script :

```bash
python automation.py
```

Le script va automatiquement :

- Lire tous les fichiers
- Déplacer les `.jpg` dans Images/
- Afficher les autres types

---

## 📊 Résultats

Les fichiers images sont déplacés dans le dossier Images/
Les autres fichiers restent dans SourceFiles/

---

## 📝 Explications détaillées

### Module `os`

```python
import os
# Pour lister les fichiers
os.listdir(source_folder)
# Pour construire les chemins
os.path.join(source_folder, file)
# Pour créer un dossier
os.makedirs(destination_folder, exist_ok=True)
```

### Module `shutil`

```python
import shutil
# Pour déplacer un fichier
shutil.move(source, destination)
```

### Conditions

```python
if file.endswith(".jpg"):
    # Traiter les images
elif file.endswith(".pdf"):
    # Traiter les PDF
```

### Boucle

```python
for file in image_files:
    # Traiter chaque fichier
```

---

## ✅ Améliorations possibles

- Gérer d’autres formats d’images
- Créer des sous-dossiers par type
- Ajouter une interface graphique
- Gérer les erreurs
- Renommer les fichiers

---

## 🌍 Contexte

Ce script a été développé dans le cadre du stage CodeAlpha pour apprendre :

- Les bases de Python
- La manipulation de fichiers
- L’automatisation de tâches simples
- Les outils de développement modernes

---

## 👨‍💻 Développeur

BROU KONAN HENRI-JOEL
Stagiaire en développement

---
Cloner le projet : 

```bash
  git clone https://github.com/Broukhj/CodeAlpha_FileAutomation.git
```

---

## 🔗 Liens utiles

- Python: https://www.python.org/
- os module: https://docs.python.org/3/library/os.html
- shutil module: https://docs.python.org/3/library/shutil.html
- CodeAlpha: https://www.codealpha.tech/
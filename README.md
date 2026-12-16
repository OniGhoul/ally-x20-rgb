# Ally X20 RGB — Plugin Decky Loader

Contrôleur natif des anneaux RGB des joysticks et de la LED du bouton Xbox pour **ASUS ROG Xbox Ally X20 (USB ID `0B05:1B4C`)** sous **SteamOS**.

## Fonctionnalités

- **Roue chromatique HD interactive** : sélection tactile, à la souris (glisser-déposer fluide en temps réel) ou au stick/D-Pad.
- **4 effets lumineux fluides (60 FPS)** avec pastilles de sélection dédiées :
  - **Fixe** : couleur unie personnalisable.
  - **Respiration** : pulsation douce et progressive de la couleur choisie.
  - **Arc-en-ciel** : cycle de couleurs continu.
  - **Vague** : défilement rotatif sur les 4 quadrants des anneaux.
- **Sous-menu de vitesse** : réglage rapide du rythme des animations (*Lent*, *Normal*, *Rapide*).
- **Contrôle de luminosité global** : de l'extinction complète (`0`) à la pleine puissance (`255`).
- **LED du bouton Xbox** : gestion des 4 paliers matériels (`0` = Éteint, `1` = Doux, `2` = Moyen, `3` = Fort).
- **Zéro patch noyau requis** : communique directement avec l'interface HID (`0B05:1B4C`) via le service `root` de Decky Loader, compatible avec les derniers noyaux SteamOS (`7.2.15+`).
- **Persistance automatique** : sauvegarde les réglages et les réapplique automatiquement au démarrage et au réveil de veille.

## Installation (sans terminal)

1. Téléchargez la dernière archive **`Ally-X20-RGB-DeckyPlugin.zip`** depuis l'onglet **[Releases](../../releases)**.
2. Placez l'archive dans le dossier **`Downloads`** de votre console.
3. En Mode Jeu sur SteamOS, ouvrez le menu **Decky Loader** → icône **Paramètres (engrenage)**.
4. Dans l'onglet **Général**, activez le **Mode Développeur**.
5. Ouvrez l'onglet **Développeur** à gauche et cliquez sur **Installer un plugin depuis un fichier ZIP**.
6. Sélectionnez **`Ally-X20-RGB-DeckyPlugin.zip`** et validez.

## Crédits

Projet développé et mis au point en collaboration avec **Gemini** (Google).

## Licence

Distribué sous licence **MIT**. Voir le fichier `LICENSE`.

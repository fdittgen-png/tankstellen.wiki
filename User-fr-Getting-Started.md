# Premiers pas

## 1. Installer

Installe Tankstellen depuis le [Google Play Store](https://play.google.com/store/apps/) ou télécharge un APK de version depuis les [Releases GitHub](https://github.com/fdittgen-png/tankstellen/releases).

**Android minimum :** 7.0 (API 24). **Cible :** Android 15.

iOS est prévu mais pas encore disponible.

## 2. Premier lancement — consentement

Au premier lancement, un écran de consentement s'affiche :

- **Autorisation de localisation** — requise pour trouver les stations près de toi. Choisis *Pendant l'utilisation de l'application*. Tu peux utiliser un code postal à la place si tu préfères ne jamais partager le GPS.
- **Notifications** — nécessaires uniquement si tu veux les alertes de prix.
- **Diagnostics** — optionnel. Rien n'est envoyé sauf si tu appuies explicitement sur *Signaler un problème*.

Si tu refuses la localisation, tu peux quand même chercher par code postal ou en choisissant une ville sur la carte.

## 3. Choisir ton pays

L'application détecte automatiquement ton pays depuis la langue du système. Si la détection est incorrecte, va dans **Paramètres → Pays** et choisis le bon. La liste ne montre que les pays avec une API de prix qui fonctionne.

Changer de pays efface les données de stations mises en cache pour que tu obtiennes des résultats frais pour le nouveau pays.

## 4. Clés API (Allemagne uniquement)

La plupart des pays fonctionnent sans configuration. L'**Allemagne** nécessite une clé API gratuite car le service Tankerkoenig impose une limite de débit par utilisateur.

- Ouvre [creativecommons.tankerkoenig.de](https://creativecommons.tankerkoenig.de/)
- Clique sur *Get an API key* et remplis le (court) formulaire
- Copie la clé — elle ressemble à `00000000-0000-0000-0000-000000000002`
- Dans l'application : **Paramètres → Clés API → Allemagne** → coller → *Enregistrer*

La clé est stockée dans l'Android Keystore (chiffrement matériel) et n'est jamais envoyée ailleurs qu'à l'API Tankerkoenig.

## 5. Ta première recherche

Ouvre l'onglet **Recherche**. Tu as trois modes :

- **À proximité** — utilise le GPS, affiche les stations dans le rayon choisi
- **Par code postal** — saisis un code postal, choisis le carburant, règle le rayon
- **Par ville** — saisis un nom de ville, choisis parmi les suggestions

Appuie sur *Rechercher*. Tu obtiens une liste de stations triées par prix (la moins chère en premier). Appuie sur une station pour voir les détails, les horaires d'ouverture, les moyens de paiement acceptés et obtenir un itinéraire.

## 6. Personnaliser l'écran d'accueil

Va dans **Paramètres → Écran de lancement**. Tu peux choisir ce qui s'ouvre quand tu appuies sur l'icône de l'application :

- **La moins chère à proximité** (par défaut) — recherche instantanée avec tes derniers critères
- **Station la plus proche** — résultat unique, itinéraire le plus rapide
- **Favoris** — direct vers tes stations enregistrées
- **Carte** — carte complète avec marqueurs de regroupement

## 7. Unités

Sous **Paramètres → Unités**, tu peux choisir comment les distances, volumes et prix sont affichés. Les valeurs par défaut sont par pays : métrique (km, L, €/L) en Europe continentale ; impérial (mi, gal) là où c'est approprié.

---

**Suivant :** [Trouver des stations →](User-fr-Finding-Stations)

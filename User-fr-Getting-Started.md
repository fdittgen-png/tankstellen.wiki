# Premiers pas

## 1. Installation

Installez Tankstellen depuis le [Google Play Store](https://play.google.com/store/apps/) ou téléchargez un APK de version depuis les [GitHub Releases](https://github.com/fdittgen-png/tankstellen/releases). La version iPhone est en **bêta TestFlight** — demandez une invitation via les [GitHub Issues](https://github.com/fdittgen-png/tankstellen/issues) tant que la fiche App Store n'est pas en ligne.

**Android minimum :** 7.0 (API 24). **Cible :** Android 15.
**iOS minimum :** 15.5. **Cible :** iOS 18.

## 2. Premier lancement — consentement RGPD

Au tout premier lancement, l'application affiche un **écran dédié au consentement RGPD** avant toute autre interface. Il explique chaque permission et ne poursuit que lorsque vous touchez **Accepter**.

- **Permission de localisation** — nécessaire pour trouver les stations près de vous. Choisissez *Pendant l'utilisation de l'app*. Vous pouvez utiliser un code postal à la place si vous préférez ne jamais partager votre GPS.
- **Notifications** — uniquement nécessaires si vous souhaitez recevoir des alertes de prix.
- **Diagnostics** — optionnel. Rien n'est envoyé tant que vous ne touchez pas explicitement *Signaler un problème*.

Si vous refusez la localisation, vous pouvez toujours rechercher par code postal ou en sélectionnant une ville sur la carte.

## 3. Choisissez votre pays et votre langue

L'application détecte les deux automatiquement à partir de votre locale système. Si la détection est incorrecte :

- **Paramètres → Pays** — choisissez parmi les 17 pays pris en charge.
- **Paramètres → Langue** — choisissez parmi 23 locales traduites (bg, cs, da, de, el, en, es, et, fi, fr, hr, hu, it, lt, lv, nb, nl, pl, pt, ro, sk, sl, sv). Toute l'interface se rafraîchit immédiatement.

Changer de pays efface les données de stations en cache pour vous fournir des résultats frais pour le nouveau pays.

## 4. Choisissez un profil (Basique / Moyen / Complet)

Dans **Paramètres → Profil**, choisissez l'un des trois préréglages — ils regroupent les fonctionnalités pour vous éviter d'activer les options une à une :

- **Basique** — recherche de prix, favoris, alertes, planification d'itinéraire, recharge VE. Pas de suivi de consommation.
- **Moyen** — Basique plus l'onglet **Consommation**. Pleins manuels *et* enregistrement de trajets GPS seul (aucun matériel OBD2 requis). La L/100 km estimée converge après 3 à 8 pleins via la matrice de calibration par véhicule.
- **Complet** — Moyen plus l'enregistrement de trajets OBD2 (adaptateur requis), l'enregistrement automatique, la gamification, les cartes de fidélité et les éco-coaches haptique/glide.

Vous pouvez changer de profil à tout moment, ou activer/désactiver les fonctionnalités une par une dans **Paramètres → Fonctionnalités** pour un mélange Personnalisé.

## 5. Clés API (Allemagne uniquement)

La plupart des pays fonctionnent immédiatement. **L'Allemagne** nécessite une clé API gratuite car le service Tankerkoenig est limité en débit par utilisateur.

- Ouvrez [creativecommons.tankerkoenig.de](https://creativecommons.tankerkoenig.de/)
- Cliquez sur *Get an API key* et remplissez le (court) formulaire
- Copiez la clé — elle ressemble à `00000000-0000-0000-0000-000000000002`
- Dans l'application : **Paramètres → Clés API → Allemagne** → coller → *Enregistrer*

La clé est stockée dans l'Android Keystore (chiffrement à base matérielle) sur Android, ou dans le Keychain iOS sur iPhone, et n'est jamais envoyée ailleurs qu'à l'API Tankerkoenig.

## 6. Votre première recherche

Touchez le **FAB central** dans la barre de navigation du bas — c'est l'unique bouton de recherche présent sur tous les onglets, et il sait quoi faire en fonction de l'endroit où vous êtes :

- Sur l'onglet **Résultats de recherche** ou **Carte** → ouvre la feuille **Critères de recherche** pour choisir le type de carburant, le rayon et la position de départ.
- À l'intérieur de la feuille **Critères de recherche** → un nouveau touché **lance** la recherche.
- Sur tout autre onglet → bascule vers la branche Recherche.

Vous obtenez une liste de stations triée par prix (la moins chère d'abord). Touchez une station pour voir les détails, les horaires d'ouverture, les moyens de paiement acceptés et obtenir un itinéraire. Voir [Trouver des stations](User-fr-Finding-Stations) pour la vue complète.

## 7. Personnaliser l'écran d'accueil

Allez dans **Paramètres → Écran d'arrivée**. Vous pouvez choisir ce qui s'ouvre lorsque vous touchez l'icône de l'app :

- **Les moins chères à proximité** (par défaut) — recherche instantanée avec vos derniers critères
- **Station la plus proche** — résultat unique, itinéraire le plus rapide
- **Favoris** — directement vers vos stations sauvegardées
- **Carte** — carte complète avec marqueurs en grappes

## 8. Unités

Sous **Paramètres → Unités**, vous pouvez choisir comment les distances, volumes et prix sont affichés. Les valeurs par défaut sont propres à chaque pays : métriques (km, L, €/L) en Europe continentale ; pseudo-impériales (mi pour les panneaux de distance au Royaume-Uni, c/L en AU, etc.) là où c'est pertinent.

---

**Suivant :** [Trouver des stations →](User-fr-Finding-Stations)

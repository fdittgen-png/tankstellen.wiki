# Confidentialité, profils et synchro

## Confidentialité par défaut

Tankstellen met la confidentialité en premier. Signification concrète :

- **Pas de Google Play Services.** Pas de Firebase. Pas de Google Analytics.
- **Pas de SDK de pistage tiers.** Vérifie `pubspec.yaml` dans les sources — zéro dépendance d'analytique.
- **Aucun compte requis.** L'application fonctionne entièrement sans inscription.
- **Aucune collecte de données.** Rien ne quitte ton téléphone sauf si tu actives explicitement la synchro ou appuies sur « Signaler un problème ».
- **Open source.** Licence MIT. Vérifie la revendication de confidentialité toi-même.

## Quelles données sont sur ton téléphone

Tout ce que l'application utilise est stocké localement dans des bases Hive chiffrées :

| Box | Contenu | Chiffré ? |
|---|---|---|
| `settings` | Configuration de l'application, pays, langue, unités | Oui (AES) |
| `profiles` | Tes profils de recherche | Oui |
| `favorites` | Stations enregistrées + leurs données | Oui |
| `cache` | Réponses API mises en cache, itinéraires | Oui |
| `priceHistory` | Enregistrements locaux de prix sur 30 jours | Oui |
| `alerts` | Tes règles d'alerte de prix | Oui |
| `obd2Baselines` | Niveaux de consommation de référence par véhicule | Non (non-PII) |
| `obd2TripHistory` | Journaux de trajets OBD2 | Non (non-PII) |

Les clés API (Allemagne, OpenChargeMap, Supabase) sont stockées dans l'Android Keystore (matériel), pas dans Hive.

## Autorisations expliquées

| Autorisation | Pourquoi | Puis-je refuser ? |
|---|---|---|
| **Localisation** (pendant l'utilisation) | Recherche à proximité, départ d'itinéraire | Oui — utilise un code postal à la place |
| **Bluetooth Scan + Connect** | Appairage adaptateur OBD2 | Oui — OBD2 est optionnel |
| **Notifications** | Alertes de prix | Oui — les alertes ne se déclencheront pas |
| **Caméra** | Scan OCR de l'afficheur de pompe | Oui — saisis manuellement |
| **Internet** | Appels API pour les prix | Requis |

L'application **ne** demande **jamais** la localisation en arrière-plan.

## Profils

Un **profil** est un paquet de préférences : pays, type de carburant par défaut, rayon, écran de lancement, unités, services préférés, véhicule. Utilise des profils si tu changes souvent de contexte :

- « Maison » — Allemagne, E10, rayon 10 km, favoris comme écran de lancement
- « Trajet travail » — France, Diesel, rayon 25 km, la moins chère comme écran de lancement
- « Vacances » — Espagne, E95, écran de lancement carte, filtre Apple Pay activé

Change de profil depuis **Paramètres → Profils** ou via la puce de profil en haut à droite.

Tu as toujours au moins un profil — l'application en crée un par défaut au premier lancement.

## TankSync (synchronisation cloud optionnelle)

TankSync est un backend Supabase **optionnel** qui miroir tes favoris, alertes, stations ignorées et notes entre appareils. C'est opt-in. Désactivé = rien ne quitte ton téléphone.

### Deux façons de l'utiliser

1. **Instance communautaire** — un projet Supabase partagé maintenu par la communauté. Authentification anonyme. Configuration simple.
2. **Auto-hébergée** — déploie ta propre instance Supabase (le schéma SQL + Edge Functions sont dans le dépôt). Tu gardes la **pleine propriété des données** et il n'y a pas de tiers du tout.

### Configuration

**Paramètres → TankSync → Activer**. Puis :

- **Communautaire :** scanne le QR code du wiki ou colle l'URL + clé anon manuellement.
- **Auto-hébergée :** colle ton URL de projet + clé anon.

La clé anon est stockée dans l'Android Keystore.

### Ce qui est synchronisé

- Favoris (stations)
- Alertes de prix
- Stations ignorées
- Notes (avec drapeau de confidentialité par note : local / privé-synchronisé / partagé publiquement)

### Résolution de conflit

**Le local gagne toujours.** Si tu modifies un favori sur deux téléphones simultanément, la dernière écriture sur chaque téléphone est canonique pour ce téléphone. La synchro ajoute/modifie mais ne supprime jamais silencieusement — seule ton action de suppression explicite déclenche une suppression serveur.

## Exportation et réinitialisation des données

**Paramètres → Données** :

- **Exporter toutes les données** → un seul JSON que tu peux archiver
- **Exporter l'historique des prix** → CSV
- **Réinitialiser l'application** → efface chaque box locale et vide le stockage sécurisé. Irréversible.

## Droits au titre du RGPD

Puisque aucune donnée personnelle ne quitte l'application par défaut, le droit à l'effacement RGPD est satisfait par la désinstallation ou par **Réinitialiser l'application**. Si tu utilises TankSync, va dans **Paramètres → TankSync → Supprimer le compte** pour effacer tes données côté serveur avant de désinstaller.

Voir [PRIVACY.md](https://github.com/fdittgen-png/tankstellen/blob/master/PRIVACY.md) pour la politique de confidentialité complète.

---

**Suivant :** [Dépannage et FAQ →](User-fr-Troubleshooting-FAQ)

# Planification d'itinéraire

Trouve le bon arrêt carburant pour un trajet planifié — pas juste « la moins chère près de moi », mais « la moins chère sur la route ».

## Démarrer une recherche d'itinéraire

Depuis l'onglet **Recherche**, choisis **Itinéraire**. Saisis :

- **Départ** — ta position GPS actuelle, ou saisis une ville/code postal de départ
- **Destination** — ville, code postal ou coordonnées
- **Type de carburant** — le carburant que tu cherches
- **Longueur de segment** — à quelle distance les stations candidates doivent être espacées (50 à 1000 km)
- **Stratégie de recherche** — voir ci-dessous

L'application interroge le service de routage en données ouvertes (OSRM) pour calculer une polyligne, puis échantillonne les stations candidates près de la polyligne et récupère leurs prix.

## Les trois stratégies

### 🎯 La moins chère

Choisit la station unique au prix le plus bas sur l'ensemble de l'itinéraire.

Idéal pour : les longs trajets où tu ne fais le plein qu'une fois et veux maximiser les économies.

### ⚖️ Équilibré *(par défaut)*

Note chaque candidat selon un mélange de prix et de proximité à la polyligne. Une station à 5 km hors itinéraire mais 10 c/L moins chère peut gagner ; une station à 50 km hors itinéraire doit être bien moins chère pour gagner.

Idéal pour : la plupart des trajets quotidiens où un petit détour est acceptable.

### 📏 Uniforme

Divise l'itinéraire en segments égaux et suggère un arrêt par segment.

Idéal pour : les longs trajets transfrontaliers où tu sais que tu vas faire le plein plusieurs fois.

## Résultats

La liste de résultats affiche :

- **Distance depuis le départ** — à quelle distance le long de l'itinéraire se trouve chaque station
- **Détour** — combien de km supplémentaires tu ajoutes par rapport à la route directe
- **Prix**
- **Économie vs moyenne** — comparé à la moyenne sur l'itinéraire
- **Balayer vers la droite** — ouvrir la station dans ton application de navigation

Bascule sur **Toutes les stations** si tu veux voir toutes les stations le long de l'itinéraire, pas seulement les meilleurs arrêts. La carte affiche la polyligne et toutes les épingles.

## Astuces

- Active **Éviter les autoroutes** dans ton profil si tu veux que le routeur préfère les routes secondaires.
- Pour les très longs itinéraires (>500 km), accorde quelques secondes supplémentaires à la recherche — elle échantillonne beaucoup de stations.
- Si le départ est « GPS auto » et que tu passes hors ligne, la recherche d'itinéraire se replie sur les dernières coordonnées fixées.

## Itinéraires enregistrés

Appuie sur **Enregistrer l'itinéraire** sur l'écran de résultats pour garder l'itinéraire pour plus tard. Les itinéraires enregistrés apparaissent en haut du formulaire de recherche d'itinéraire ; appuie pour relancer la recherche avec des prix frais.

---

**Suivant :** [Recharge électrique →](User-fr-EV-Charging)

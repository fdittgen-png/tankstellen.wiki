# Planification d'itinéraire

Trouvez la bonne étape de ravitaillement pour un trajet planifié — pas seulement « le moins cher près de moi », mais « le moins cher sur la route ».

## Démarrer une recherche d'itinéraire

Touchez le bouton **Recherche** central et basculez la source sur **Itinéraire** dans la feuille Critères de recherche. Saisissez :

- **Départ** — votre position GPS actuelle, ou saisissez une ville/un code postal de départ
- **Destination** — ville, code postal ou coordonnées
- **Type de carburant** — le carburant que vous cherchez
- **Longueur des segments** — l'écart entre les stations candidates (de 50 à 1000 km)
- **Stratégie de recherche** — voir ci-dessous

Le bouton reste grisé tant que la destination et un type de carburant ne sont pas tous deux renseignés ; un second touché lance ensuite la recherche. L'application interroge le service de routage open-data (OSRM) pour calculer un tracé, puis échantillonne les stations candidates près du tracé et récupère leurs prix.

## Les résultats partiels arrivent en flux

Un itinéraire peut traverser plusieurs pays, et une API pays lente ne devrait pas vous faire attendre pour les autres. La recherche d'itinéraire diffuse désormais des **résultats partiels** — à mesure que chaque pays répond, ses stations apparaissent dans la liste et un petit bandeau indique quelles sources sont encore en attente. Vous pouvez toucher un résultat intéressant dès qu'il arrive sans attendre que le pays le plus lent ait terminé.

## Les stratégies

### 🏆 Meilleurs arrêts *(par défaut)*

Met en avant les **3 à 5 stations les moins chères le long de l'itinéraire** sous forme de pastilles classées en haut de la liste de résultats. Les détours restent courts pour que les pastilles soient réellement accessibles. C'est ce que la plupart des conducteurs veulent : une liste courte, ordonnée par prix, prête à être touchée.

### 🎯 La moins chère

Sélectionne la station au prix le plus bas sur l'ensemble de l'itinéraire.

Idéal pour : les longs trajets où vous ne faites le plein qu'une fois et voulez maximiser les économies.

### ⚖️ Équilibré

Note chaque station candidate avec un mélange de prix et de proximité par rapport au tracé. Une station à 5 km du trajet mais 10 c/L moins chère peut l'emporter ; une station à 50 km du trajet doit être beaucoup moins chère pour l'emporter.

Idéal pour : les trajets du quotidien où un petit détour est acceptable.

### 📏 Uniforme

Divise l'itinéraire en segments égaux et propose un arrêt par segment.

Idéal pour : les longues traversées transfrontalières où vous savez que vous referez le plein plusieurs fois.

## Résultats

La liste de résultats affiche :

- **Distance depuis le départ** — à quelle distance le long du trajet se trouve chaque station
- **Détour** — combien de km supplémentaires vous ajoutez par rapport au trajet direct
- **Prix**
- **Économie vs moyenne** — par rapport à la moyenne sur l'itinéraire
- **Balayer vers la droite** — ouvre la station dans votre application de navigation

Basculez sur **Toutes les stations** si vous voulez voir chaque station le long de l'itinéraire, pas seulement les meilleurs arrêts. La carte affiche le tracé et toutes les épingles.

## Astuces

- Activez **Éviter les autoroutes** dans votre profil si vous voulez que le routeur privilégie les routes secondaires.
- Pour les itinéraires très longs (>500 km), accordez quelques secondes supplémentaires à la recherche — elle échantillonne de nombreuses stations par pays.
- Si le départ est « GPS auto » et que vous passez hors ligne, la recherche d'itinéraire bascule sur les dernières coordonnées connues.
- Un itinéraire traversant 3 pays ou plus se remplira progressivement — le bandeau de résultats partiels vous indique quelles API sont encore en train de répondre.

## Itinéraires sauvegardés

Touchez **Enregistrer l'itinéraire** sur l'écran de résultats pour conserver l'itinéraire pour plus tard. Les itinéraires sauvegardés apparaissent en haut du formulaire de recherche d'itinéraire ; touchez-les pour relancer la recherche avec des prix frais.

---

**Voir aussi :** [Trouver des stations](User-fr-Finding-Stations) · [Favoris et alertes](User-fr-Favorites-And-Alerts)
**Suivant :** [Recharge VE →](User-fr-EV-Charging)

# Trouver des stations

Trois façons de rechercher, plus la vue carte.

## Modes de recherche

### À proximité (GPS)
Utilise ta position actuelle. Choisis :
- **Type de carburant** — Diesel, E5, E10, E98, GPL, GNV, ou recharge électrique
- **Rayon** — 1 à 50 km
- **Tri** — par prix (par défaut) ou par distance

La liste de résultats affiche la marque, l'adresse, le statut d'ouverture, la fraîcheur (« il y a 2 min ») et le prix.

### Par code postal
Saisis un code postal correspondant au format de ton pays actif (5 chiffres DE, 5 chiffres FR, etc.). Utile pour vérifier les prix avant un trajet.

### Par ville
Saisis un nom de ville. L'application utilise OpenStreetMap Nominatim pour le géocodage. Les résultats sont mis en cache pendant 24 heures.

## Filtres

Appuie sur l'icône de filtre pour affiner :

- **Ouvert maintenant** — exclut les stations fermées
- **Services** — lavage auto, boutique, toilettes, air, nettoyage haute pression (quand signalés par la source de données)
- **Moyens de paiement acceptés** — Apple Pay, Google Pay, sans contact, applications de marque, etc.
- **Stations ignorées** — les stations précédemment masquées restent masquées dans toutes les recherches

## Indicateur de fraîcheur

Chaque résultat indique quand le prix a été mis à jour pour la dernière fois. Couleurs :

- **Vert** — moins de 5 minutes
- **Jaune** — 5 à 30 minutes
- **Orange** — jusqu'à quelques heures (hors ligne ou cache périmé)
- **Contour rouge** — clairement périmé, plus d'un jour

Si tu vois des données périmées, appuie sur le bouton de rafraîchissement en haut. L'application relancera l'API en direct.

## Vue carte

Bascule sur l'onglet **Carte**. Chaque station visible est une épingle :

- **La couleur** reflète le prix par rapport à la plage visible (vert = bon marché, rouge = cher)
- **Les marqueurs de regroupement** apparaissent en dézoom ; appuie pour zoomer
- **Appuie sur une épingle** pour voir une fiche info compacte avec le prix et un bouton d'action

Appui long sur la carte pour déposer un marqueur personnalisé et lancer une recherche depuis ce point.

La carte utilise OpenStreetMap — gratuite, sans dépendance Google, entièrement respectueuse de la vie privée.

## Actions de balayage sur les cartes de résultats

Sur n'importe quelle carte de station dans la liste :

- **Balayer vers la droite** — ouvrir dans ton application de navigation par défaut (Google Maps, Waze, OsmAnd, Organic Maps)
- **Balayer vers la gauche** — masquer la station des résultats (tu peux la réafficher via **Paramètres → Stations ignorées**)

## Détail de la station

Appuie sur une station pour voir :

- Adresse complète + horaires d'ouverture
- Tous les types de carburant + prix (si signalés)
- Moyens de paiement acceptés (et un raccourci pour lancer l'application de paiement)
- Programmes de fidélité de marque acceptés
- Historique de prix (30 derniers jours, si ton téléphone en a enregistré)
- Recommandation « meilleur moment pour faire le plein » (après la phase d'apprentissage — voir [Historique des prix](User-fr-Price-History-And-Predictions))
- Noter la station (★ 1-5) — privé, privé-avec-synchro, ou partagé
- Ajouter aux favoris
- Définir une alerte de prix

---

**Suivant :** [Favoris et alertes →](User-fr-Favorites-And-Alerts)

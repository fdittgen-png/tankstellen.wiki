# Trouver des stations

## Le FAB de recherche central

Chaque onglet de la barre de navigation du bas s'organise autour d'un grand **FAB de recherche** placé au milieu. C'est l'unique cible de touché pour trouver des stations dans toute l'application :

- **Depuis n'importe quel onglet** → ouvre la branche Recherche.
- **Sur les résultats de recherche ou la vue Carte** → ouvre la feuille **Critères de recherche** (type de carburant, rayon, source, mode itinéraire).
- **À l'intérieur de la feuille Critères de recherche** → un second touché **lance** la recherche.

Le bouton est contextuel : son icône et son info-bulle changent en fonction de ce qu'il va faire, et en mode itinéraire il est grisé tant que vous n'avez pas saisi de destination. Les anciens boutons inline « Rechercher à proximité » et « Rechercher sur l'itinéraire » ont disparu — le FAB s'occupe de tout.

## Modes de recherche

Dans la feuille Critères de recherche, vous choisissez la façon dont l'application cherche les stations :

### À proximité (GPS)
Utilise votre position actuelle. Choisissez :
- **Type de carburant** — Diesel, E5, E10, Super 98, LPG, CNG ou recharge VE (la liste s'adapte à votre pays)
- **Rayon** — de 1 à 50 km
- **Tri** — par prix (par défaut) ou par distance

La liste de résultats affiche la marque, l'adresse, le statut d'ouverture, la fraîcheur (« il y a 2 min ») et le prix.

### Par code postal
Saisissez un code postal au format de votre pays actif (5 chiffres DE, 5 chiffres FR, 4 chiffres AT, etc.). Utile pour vérifier les prix avant un trajet.

### Par ville
Saisissez le nom d'une ville. L'application utilise OpenStreetMap Nominatim pour géocoder. Les résultats sont mis en cache pendant 24 heures.

### Sur un itinéraire
Basculez la source sur **Itinéraire** et saisissez une destination — voir [Planification d'itinéraire](User-fr-Route-Planning) pour le flux complet, y compris le mode « Meilleurs arrêts ».

## Filtres

Dans la feuille Critères de recherche, touchez la rangée des filtres pour affiner :

- **Ouvertes maintenant** — exclut les stations fermées
- **Équipements** — lavage auto, boutique, toilettes, gonflage, jet wash (quand la source de données les renseigne)
- **Moyens de paiement acceptés** — Apple Pay, Google Pay, sans contact, applis de marque, etc.
- **Stations ignorées** — les stations précédemment masquées restent masquées dans toutes les recherches

## Indicateur de fraîcheur

Chaque résultat indique la dernière mise à jour du prix. Couleurs :

- **Vert** — moins de 5 minutes
- **Jaune** — de 5 à 30 minutes
- **Orange** — jusqu'à quelques heures (hors ligne ou cache obsolète)
- **Contour rouge** — clairement obsolète, plus d'un jour

Si vous voyez des données obsolètes, touchez le bouton de rafraîchissement en haut. L'application réessaiera l'API en direct.

## Vue Carte

Basculez sur l'onglet **Carte**. Chaque station visible est une épingle :

- La **couleur** reflète le prix par rapport à la plage visible (vert = pas cher, rouge = cher)
- Des **marqueurs de grappe** apparaissent au dézoom ; touchez pour zoomer
- **Touchez une épingle** pour voir une carte d'info compacte avec le prix et un bouton d'action

Maintenez la carte enfoncée pour déposer un marqueur personnalisé et rechercher depuis ce point.

La carte utilise OpenStreetMap — gratuit, sans dépendance Google, pleinement respectueux de la vie privée.

## Actions par balayage sur les cartes de résultat

Sur n'importe quelle carte de station dans la liste :

- **Balayer vers la droite** — ouvre dans votre application de navigation par défaut (Google Maps, Waze, OsmAnd, Organic Maps)
- **Balayer vers la gauche** — masque la station des résultats (vous pouvez la réafficher via **Paramètres → Stations ignorées**)

## Détail d'une station

Touchez une station pour voir :

- Un **en-tête de marque** bien visible en haut — il se rabat marque → nom → rue, donc un Intermarché dont le champ marque est vide affiche tout de même « Intermarché » en grand plutôt que l'adresse.
- L'adresse complète + horaires d'ouverture
- Tous les carburants + prix (s'ils sont reportés) dans une section prix dédiée
- Les moyens de paiement acceptés (et un raccourci pour lancer l'appli de paiement)
- Les programmes de fidélité de marque acceptés
- L'historique des prix (sur 30 jours, si votre téléphone en a enregistré)
- La recommandation « meilleur moment pour faire le plein » (après la phase d'apprentissage — voir [Historique des prix](User-fr-Price-History-And-Predictions))
- Noter la station (★ 1–5) — privé, privé-synchronisé ou partagé
- Ajouter aux favoris
- Définir une alerte de prix

L'AppBar en haut est volontairement minimale — flèche retour + actions. Le nom de la station et la pastille du prix le moins cher se trouvaient autrefois en haut mais ils doublonnaient l'en-tête de marque dans le corps, ils ont donc disparu. Plus d'animation d'arrivée non plus ; la page se pose proprement.

## Widget d'écran d'accueil

Ajoutez le widget Tankstellen à votre écran d'accueil Android pour voir les prix d'un coup d'œil sans ouvrir l'application.

- Le widget affiche votre favori le moins cher (ou la station la plus proche) et le prix actuel.
- Touchez le widget — ouvre directement le détail de la station. La navigation est correcte que l'application ait été tuée à froid ou soit déjà ouverte en mémoire.
- Touchez l'**icône de rafraîchissement** — récupère les prix en direct en arrière-plan sans ouvrir l'application.
- Les prix en arrière-plan sont rafraîchis automatiquement toutes les 30 min (en charge) ou 1 h (sinon), en respectant Doze.

Si le widget affiche des données obsolètes et que l'icône de rafraîchissement n'aide pas, voir [Dépannage](User-fr-Troubleshooting-FAQ#le-widget-décran-daccueil-ne-se-met-pas-à-jour).

---

**Voir aussi :** [Favoris et alertes](User-fr-Favorites-And-Alerts) · [Planification d'itinéraire](User-fr-Route-Planning)
**Suivant :** [Favoris et alertes →](User-fr-Favorites-And-Alerts)

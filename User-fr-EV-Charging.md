# Recharge VE

Sparkilo n'est pas réservé au carburant — il intègre les données de bornes de recharge VE dans le monde entier via [OpenChargeMap](https://openchargemap.org).

## Activer le VE

Ouvrez **Paramètres → Véhicules** et créez un profil de véhicule VE, ou activez l'interrupteur **Afficher les VE sur la carte** dans la superposition de la carte.

Un profil de véhicule VE comporte :

- **Capacité de batterie** (kWh)
- **Puissance de charge AC max** (kW)
- **Puissance de charge DC max** (kW)
- **Connecteurs pris en charge** — Type 2, CCS, CHAdeMO, Tesla, Schuko, Type 1, prise 3 broches

Lorsque vous lancez une recherche, l'application filtre les stations pour ne garder que celles compatibles avec les connecteurs de votre véhicule.

## OpenChargeMap

Toutes les données de recharge VE de Sparkilo proviennent d'[OpenChargeMap](https://openchargemap.org) (OCM) — le plus grand registre ouvert de bornes de recharge au monde, maintenu par sa communauté.

### Comment Sparkilo l'utilise

Sparkilo interroge l'API POI d'OCM en direct pour la zone que vous regardez :

- **Superposition carte** — avec **Afficher les VE sur la carte** activé, les bornes autour du centre de la carte sont récupérées et dessinées en épingles bleues.
- **Recherche VE** — choisir le type **VE** dans la feuille Critères lance une recherche par rayon sur OpenChargeMap.

Les stations récupérées sont mises en cache sur l'appareil : les derniers résultats restent visibles hors ligne. Si OpenChargeMap est injoignable, l'application bascule sur un petit **jeu de données de démonstration** intégré plutôt que sur une carte vide — si vous voyez partout la même poignée de stations génériques, c'est ce repli qui vous signale que la récupération en direct a échoué (vérifiez la connexion ou la clé API).

### Demander votre propre clé API gratuite

Sparkilo embarque une clé OpenChargeMap partagée : **les données VE fonctionnent d'emblée, sans aucune configuration**. Vous pouvez néanmoins utiliser une clé personnelle : vous obtenez votre propre limite de débit (la clé partagée est limitée pour l'ensemble des utilisateurs) et OpenChargeMap voit l'usage réel de ses données. La clé est gratuite :

1. Créez un compte sur [openchargemap.org](https://openchargemap.org) — **Sign In → Register**.
2. Une fois connecté, ouvrez **My Profile → My Apps** ([map.openchargemap.io/#/profile/applications](https://map.openchargemap.io/#/profile/applications)).
3. Choisissez **Register an Application**, saisissez une courte description (p. ex. « usage personnel dans Sparkilo ») et validez. Votre **clé API** (un UUID du type `123e4567-…`) est générée immédiatement.

### Configurer la clé dans l'application

Copiez la clé et collez-la dans **Paramètres → Clés API → OpenChargeMap**. Elle est rangée dans le stockage sécurisé de l'appareil (le même coffre que la clé Allemagne), ne quitte jamais votre appareil et n'est envoyée qu'à OpenChargeMap. Videz le champ pour revenir à la clé partagée intégrée.

### Contribuer en retour

OpenChargeMap, ce sont des données ouvertes maintenues par leur communauté. Si une borne manque ou est erronée, connectez-vous sur [openchargemap.org](https://openchargemap.org) et ajoutez-la ou corrigez-la — Sparkilo récupère la correction au prochain chargement, comme toutes les autres applications basées sur OCM.

## Recherche

Touchez le bouton **Recherche** central, sélectionnez le type de carburant **VE** dans la feuille Critères de recherche, et lancez la recherche. Vous pouvez aussi utiliser :

- **Recherche par rayon** — comme pour le carburant, mais elle renvoie des bornes de recharge
- **Filtres** : types de connecteur, kW minimum, uniquement les stations actuellement disponibles (statut temps réel quand il est reporté)

Les stations VE apparaissent comme des épingles bleues sur la carte. L'intensité de la couleur reflète la puissance de charge (bleu clair = AC lent, bleu foncé = DC rapide).

## Détail d'une station (VE)

Une page de détail de station VE affiche :

- **Connecteurs** — type, quantité, puissance max par connecteur
- **Tarif** — prix au kWh quand il est connu (tous les opérateurs ne le publient pas)
- **Réseau** — par ex. Ionity, Fastned, Tesla
- **Statut de disponibilité** — temps réel quand il est reporté
- **Équipements** — restauration, toilettes, commerces
- **Horaires d'ouverture** — 24/7 ou spécifiés par l'opérateur
- **Avis** — depuis les utilisateurs d'OpenChargeMap

## Favoris et alertes

Les stations VE peuvent être mises en favori comme les stations carburant. Sur les téléphones en paysage et les tablettes, la liste des favoris et le volet des alertes s'affichent **côte à côte** (voir [Favoris et alertes](User-fr-Favorites-And-Alerts)). Les alertes de prix sont moins utiles pour la recharge car la plupart des opérateurs appliquent un tarif forfaitaire au kWh — mais des alertes de disponibilité de connecteur sont sur la feuille de route.

## Transfrontalier

Les versions précédentes filtraient silencieusement les stations situées hors de votre « pays actif ». Cela a été supprimé intentionnellement — si vous roulez d'Allemagne en France, vous voyez les infrastructures de recharge des deux pays sur la même carte. Avec 17 pays pris en charge et la couverture mondiale d'OpenChargeMap, les road trips transfrontaliers fonctionnent immédiatement.

---

**Voir aussi :** [Trouver des stations](User-fr-Finding-Stations) · [Planification d'itinéraire](User-fr-Route-Planning)
**Suivant :** [Consommation et OBD2 →](User-fr-Consumption-And-OBD2)

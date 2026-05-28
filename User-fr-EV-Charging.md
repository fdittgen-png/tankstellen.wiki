# Recharge VE

Tankstellen n'est pas réservé au carburant — il intègre les données de bornes de recharge VE dans le monde entier via [OpenChargeMap](https://openchargemap.org).

## Activer le VE

Ouvrez **Paramètres → Véhicules** et créez un profil de véhicule VE, ou activez l'interrupteur **Afficher les VE sur la carte** dans la superposition de la carte.

Un profil de véhicule VE comporte :

- **Capacité de batterie** (kWh)
- **Puissance de charge AC max** (kW)
- **Puissance de charge DC max** (kW)
- **Connecteurs pris en charge** — Type 2, CCS, CHAdeMO, Tesla, Schuko, Type 1, prise 3 broches

Lorsque vous lancez une recherche, l'application filtre les stations pour ne garder que celles compatibles avec les connecteurs de votre véhicule.

## Clé API OpenChargeMap *(optionnelle)*

OpenChargeMap fonctionne sans clé à un débit limité. Pour des résultats plus rapides, obtenez une clé gratuite :

- Créez un compte sur [openchargemap.org](https://openchargemap.org).
- **My Profile → My Apps → New API key**.
- Collez dans **Paramètres → Clés API → OpenChargeMap**.

La clé est stockée de façon sécurisée sur l'appareil (même coffre que la clé Allemagne).

## Recherche

Touchez le **FAB de recherche** central, sélectionnez le type de carburant **VE** dans la feuille Critères de recherche, et lancez la recherche. Vous pouvez aussi utiliser :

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

# Recharge électrique

Tankstellen n'est pas seulement pour le carburant — il intègre les données de bornes de recharge dans le monde entier via [OpenChargeMap](https://openchargemap.org).

## Activer l'électrique

Ouvre **Paramètres → Véhicules** et crée un profil de véhicule électrique, ou bascule l'interrupteur **Afficher l'électrique sur la carte** dans la surcouche carte.

Un profil de véhicule électrique comporte :

- **Capacité de batterie** (kWh)
- **Puissance de recharge AC max** (kW)
- **Puissance de recharge DC max** (kW)
- **Connecteurs pris en charge** — Type 2, CCS, CHAdeMO, Tesla, Schuko, Type 1, prise 3 broches

Lorsque tu recherches, l'application filtre les stations pour ne garder que celles compatibles avec les connecteurs de ton véhicule.

## Clé API OpenChargeMap *(optionnelle)*

OpenChargeMap fonctionne sans clé avec une limite de débit lente. Pour des résultats plus rapides, obtiens une clé gratuite :

- Crée un compte sur [openchargemap.org](https://openchargemap.org).
- **My Profile → My Apps → New API key**.
- Colle-la dans **Paramètres → Clés API → OpenChargeMap**.

La clé est stockée de manière sécurisée sur l'appareil (même coffre que la clé Allemagne).

## Recherche

Depuis l'onglet principal **Recherche**, choisis le type de carburant **Électrique**. Tu peux aussi utiliser :

- **Recherche par rayon** — identique au carburant, mais retourne des bornes de recharge
- **Filtres** : types de connecteurs, kW minimum, uniquement les stations actuellement disponibles (statut en temps réel quand signalé)

Les stations électriques apparaissent comme des épingles bleues sur la carte. L'intensité de la couleur reflète la puissance de recharge (bleu clair = AC lent, bleu foncé = DC rapide).

## Détail de la station (électrique)

Une page de détail de borne affiche :

- **Connecteurs** — type, quantité, puissance max par connecteur
- **Tarif** — prix par kWh quand connu (tous les opérateurs ne le publient pas)
- **Réseau** — p. ex. Ionity, Fastned, Tesla
- **Statut de disponibilité** — en temps réel quand signalé
- **Services** — restauration, toilettes, shopping
- **Horaires d'ouverture** — 24/7 ou spécifié par l'opérateur
- **Avis** — issus des utilisateurs d'OpenChargeMap

## Favoris et alertes

Les bornes peuvent être mises en favoris comme les stations-service. Les alertes de prix sont moins utiles pour la recharge car la plupart des opérateurs utilisent des tarifs forfaitaires par kWh — mais les alertes de disponibilité de connecteur sont dans la feuille de route.

## Transfrontalier

Les versions antérieures filtraient silencieusement les stations en dehors de ton « pays actif ». Cela a été retiré intentionnellement — si tu roules d'Allemagne vers la France, tu vois l'infrastructure de recharge des deux pays sur la même carte.

---

**Suivant :** [Consommation et OBD2 →](User-fr-Consumption-And-OBD2)

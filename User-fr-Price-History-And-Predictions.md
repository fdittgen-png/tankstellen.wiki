# Historique des prix et prédictions

## Ce que l'application enregistre

Chaque fois que vous recherchez une station, l'application enregistre le prix actuel localement sur votre téléphone. Au fil du temps, cela constitue un **historique des prix sur 30 jours** par station.

Aucune donnée de prix n'est envoyée nulle part. L'enregistrement se fait uniquement sur votre appareil.

**Déduplication :** un seul enregistrement par station et par heure. Si vous recherchez la même station cinq fois en 10 minutes, l'historique n'obtient qu'une seule entrée.

**Conservation :** les enregistrements de plus de 30 jours sont supprimés automatiquement.

## Visualiser l'historique

Ouvrez une page de détail de station. Sous le bloc du prix actuel, vous verrez :

- **Graphique horaire** — prix moyen pour chaque heure de la journée, sur la base des 30 derniers jours
- **Graphique par jour de la semaine** — prix moyen pour chaque jour de la semaine
- **Min / Max / Moy / Tendance** — statistiques récapitulatives

L'heure / le jour **le moins cher** est mis en évidence en vert, le plus cher en rouge.

## Recommandation « meilleur moment pour faire le plein »

Si l'application a vu suffisamment de variations de prix, elle affiche un bandeau du type :

> 💡 **Les prix baissent généralement le mardi de 18h00 à 20h00** — économisez ~3,2 c/L

C'est une recommandation simple et honnête fondée sur le motif observé dans votre historique, et non une prédiction de l'avenir.

## La phase d'apprentissage

Pour éviter de donner des conseils bruités ou trompeurs, la recommandation n'apparaît qu'une fois que l'application a vu **au moins 10 enregistrements de prix** pour cette station sur les 30 derniers jours. En dessous de ce seuil, le bandeau reste masqué.

Combien de temps avant que le bandeau apparaisse ?

- Si vous recherchez cette station **souvent** (quotidiennement ou depuis vos favoris), prévoyez ~10 jours.
- Si la station fait également partie d'une **alerte de prix**, la tâche en arrière-plan enregistre les prix toutes les 30 à 60 minutes — la phase d'apprentissage se boucle en quelques heures.
- Si la station n'est ni un favori ni une alerte, les enregistrements n'ont lieu que lorsque vous la recherchez manuellement — cela peut prendre des semaines.

**Astuce :** ajoutez une station à vos favoris ou définissez une alerte pour accélérer la phase d'apprentissage.

## Pourquoi n'y a-t-il pas de bandeau pour mon favori ?

Raisons les plus courantes :

1. **Pas encore assez d'historique** — attendez que la tâche en arrière-plan ait fait plusieurs passes.
2. **Les prix n'ont pas varié de façon significative** — si l'écart max-min sur les 30 jours est inférieur à 0,1 c/L, aucune recommandation n'est affichée (cela ne vaudrait pas le coup d'agir).
3. **La station n'a qu'un seul type de carburant enregistré** — le bandeau par type de carburant nécessite au moins 10 échantillons de ce carburant.

## Ce que l'algorithme ne fait *pas*

En toute transparence :

- Ce **n'est pas une prévision**. Il ne prédit pas le prix de demain ; il résume ce qui s'est passé ces 30 derniers jours.
- Il **ne tient pas compte de la météo ni du marché pétrolier**.
- Il **n'utilise pas** les données d'autres utilisateurs. Votre téléphone, votre historique.

Si vous voulez une véritable prévision de marché, suivez l'actualité des prix carburants de votre pays. Le rôle de l'application ici est de repérer des motifs **dans vos données locales** — par ex. votre majoration régionale du lundi matin.

## Export

Allez dans **Paramètres → Données → Exporter l'historique des prix** pour obtenir un CSV de tous les enregistrements : station, carburant, prix, horodatage. Le fichier est enregistré dans le dossier public **Downloads** de votre appareil afin que n'importe quel gestionnaire de fichiers puisse le récupérer.

---

**Voir aussi :** [Trouver des stations](User-fr-Finding-Stations) · [Favoris et alertes](User-fr-Favorites-And-Alerts)
**Suivant :** [Confidentialité, profils et synchronisation →](User-fr-Privacy-Profiles-Sync)

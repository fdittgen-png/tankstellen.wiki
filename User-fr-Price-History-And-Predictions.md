# Historique et prévisions de prix

## Ce que l'application enregistre

Chaque fois que tu recherches une station, l'application enregistre le prix actuel localement sur ton téléphone. Au fil du temps, cela construit un **historique de prix sur 30 jours** par station.

Aucune donnée de prix n'est envoyée où que ce soit. L'enregistrement se fait uniquement sur ton appareil.

**Dédoublonnage :** un seul enregistrement par station par heure. Si tu recherches la même station cinq fois en 10 minutes, l'historique ne reçoit qu'une entrée.

**Rétention :** les enregistrements de plus de 30 jours sont supprimés automatiquement.

## Consulter l'historique

Ouvre la page de détail d'une station. Sous le bloc du prix actuel, tu verras :

- **Graphique horaire** — prix moyen pour chaque heure de la journée, basé sur les 30 derniers jours
- **Graphique par jour de la semaine** — prix moyen pour chaque jour de la semaine
- **Min / Max / Moy / Tendance** — statistiques synthétiques

L'heure/jour **la moins chère** est surlignée en vert, la plus chère en rouge.

## Recommandation « meilleur moment pour faire le plein »

Si l'application a vu suffisamment de variations de prix, elle affichera une bannière du type :

> 💡 **Les prix baissent généralement le mardi 18:00–20:00** — économise ~3,2 c/L

C'est une recommandation simple et honnête basée sur le motif dans ton historique, pas une prédiction du futur.

## La phase d'apprentissage

Pour éviter de donner des conseils bruités ou trompeurs, la recommandation n'apparaît qu'une fois que l'application a vu **au moins 10 enregistrements de prix** pour cette station dans les 30 derniers jours. En dessous de ce seuil, la bannière reste masquée.

Combien de temps avant que la bannière apparaisse ?

- Si tu recherches cette station **souvent** (quotidiennement ou depuis les favoris), compte ~10 jours.
- Si la station fait aussi partie d'une **alerte de prix**, la tâche d'arrière-plan enregistre les prix toutes les 30–60 minutes — la phase d'apprentissage se termine en quelques heures.
- Si la station n'est ni un favori ni une alerte, les enregistrements n'ont lieu que lorsque tu la recherches manuellement — cela peut prendre des semaines.

**Astuce :** ajoute une station à tes favoris ou définis une alerte pour accélérer la phase d'apprentissage.

## Pourquoi n'y a-t-il pas de bannière pour mon favori ?

Raisons les plus courantes :

1. **Pas encore assez d'historique** — attends que la tâche d'arrière-plan effectue plusieurs passages.
2. **Les prix n'ont pas varié de manière significative** — si l'écart max-min sur 30 jours est inférieur à 0,1 c/L, aucune recommandation n'est affichée (ça ne vaudrait pas la peine d'agir).
3. **La station n'a qu'un seul type de carburant enregistré** — la bannière par type de carburant a besoin d'au moins 10 échantillons de ce carburant.

## Ce que l'algorithme *ne* fait *pas*

Divulgation honnête :

- Ce n'est **pas une prévision**. Ça ne prédit pas le prix de demain ; ça résume ce qui s'est passé dans les 30 derniers jours.
- Ce n'est **pas conscient** de la météo ni du marché pétrolier.
- Il n'utilise **pas** les données des autres utilisateurs. Ton téléphone, ton historique.

Si tu veux une véritable prévision de marché, suis l'actualité des prix du carburant dans ton pays. Le rôle de l'application ici est de repérer les motifs **dans tes données locales** — p. ex. la hausse typique du lundi matin dans ta région.

## Exportation

Va dans **Paramètres → Données → Exporter l'historique des prix** pour obtenir un CSV de chaque enregistrement : station, carburant, prix, horodatage. Utile si tu veux construire ta propre analyse.

---

**Suivant :** [Confidentialité, profils et synchro →](User-fr-Privacy-Profiles-Sync)

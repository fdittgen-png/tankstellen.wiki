# Favoris et alertes de prix

L'onglet **Favoris** (l'⭐ à gauche de la barre du bas) est votre liste restreinte — les stations que vous utilisez vraiment, plus les alertes qui les surveillent pour vous.

## Favoris

Marquez n'importe quelle station comme favorite en touchant le ★ sur une carte de résultat ou sur l'écran de détail de la station.

L'onglet **Favoris** affiche toutes vos stations sauvegardées avec leurs derniers prix. Les prix se rafraîchissent à l'ouverture de l'onglet.

### Bornes VE dans les favoris

Vous pouvez aussi mettre des bornes de recharge en favori, et la carte montre d'un coup d'œil ce dont un conducteur VE a besoin :

- la **puissance** de chaque connecteur (kW),
- combien sont **disponibles à l'instant** (par ex. « 2 / 4 disponibles »),
- et les **types de connecteurs** (CCS, Type 2, CHAdeMO…).

### Ce qui est enregistré
Chaque favori stocke l'ID de la station, ses données complètes (adresse, équipements, moyens de paiement acceptés, etc.) et les derniers prix. Ainsi, les favoris fonctionnent **hors ligne** — les derniers prix connus sont affichés même sans connexion réseau.

### Ordre de tri
- Par prix (le moins cher d'abord, par défaut)
- Par distance par rapport à vous
- Alphabétique

### Actions par balayage

Sur une carte favorite :

- **Balayer vers la droite** — ouvre dans votre application de navigation
- **Balayer vers la gauche** — retire des favoris (avec snackbar d'annulation)

### Mise en page paysage et tablette en double volet

Sur les téléphones en portrait, les Favoris et les Alertes de prix se trouvent derrière un sélecteur d'onglets en haut de l'écran. Sur les **téléphones en paysage** et sur **tout appareil de plus de 600 dp de large** (la plupart des tablettes), les deux volets sont affichés **côte à côte** avec un séparateur vertical — les favoris à gauche, les alertes à droite. Aucun changement d'onglet nécessaire.

Cela s'applique aussi bien aux favoris de stations-service qu'aux favoris de recharge VE ; le volet de droite reste la liste des alertes dans les deux cas.

### Synchronisation entre appareils

Si vous activez **TankSync** (voir [Confidentialité, profils et synchronisation](User-fr-Privacy-Profiles-Sync)), vos favoris sont reflétés entre vos appareils. La synchronisation est local-first : vos modifications locales l'emportent toujours en cas de conflit. TankSync est **opt-in** ; rien n'est envoyé tant que vous n'avez pas activé l'interrupteur.

## Alertes de prix

Une alerte de prix demande à votre téléphone de vous prévenir quand le carburant devient pas cher — pour ne jamais rater un bon jour à la pompe. Il en existe deux types.

![Alertes de prix — une alerte par station avec seuil et interrupteur on/off](screenshots/price-alerts.png)

### Alerte par station

Une règle du type « préviens-moi quand le E10 à cette station passe sous 1,65 €/L ». Créez-en une depuis n'importe quelle page de détail de station :

1. Touchez **Définir une alerte** sur le détail de la station.
2. Choisissez le **type de carburant**.
3. Définissez votre **prix cible**.
4. Optionnellement, limitez-la à certaines **heures** (par ex. uniquement en semaine le matin).
5. Enregistrez.

### Alerte par rayon (« n'importe où près de moi »)

Pas envie de choisir une station ? Une **alerte par rayon** surveille *toutes* les stations situées dans une distance autour d'un point que vous choisissez (votre domicile, votre bureau) et vous prévient dès que l'une d'elles passe sous votre prix cible pour un carburant. Idéal pour « préviens-moi dès que le Diesel passe sous 1,60 € dans un rayon de 5 km autour de chez moi ».

### Statistiques des alertes

L'écran des alertes affiche aussi un petit récapitulatif de **statistiques** — combien de fois vos alertes se sont déclenchées, le prix le plus bas capté et combien vous auriez pu économiser — pour voir la fonctionnalité gagner sa place.

### Comment les alertes sont vérifiées

L'application exécute une tâche en arrière-plan :

- Toutes les **30 minutes** si votre téléphone est en charge
- Toutes les **heures** sinon
- Uniquement lorsque le téléphone est connecté au réseau

La tâche en arrière-plan récupère les prix en direct pour toutes les stations sur lesquelles vous avez une alerte, compare chaque prix au seuil, et si un prix passe en dessous, déclenche une **notification locale**. Touchez la notification pour ouvrir directement le détail de la station.

### Impact sur la batterie

Le contrôle représente quelques Ko de trafic réseau, s'exécute dans un créneau d'arrière-plan géré par l'OS et respecte le mode Doze. Le coût batterie attendu est négligeable (< 0,5 % par jour).

### Arrêter de recevoir des alertes

Ouvrez **Paramètres → Alertes**, ou balayez vers la gauche sur la carte d'alerte pour la supprimer. Vous pouvez aussi mettre une alerte en pause (interrupteur) sans la supprimer.

### Remarques et astuces

- **Les alertes n'utilisent pas le GPS** — seulement les coordonnées en cache de la station.
- Les seuils se définissent par **type de carburant**. Une même station peut avoir plusieurs alertes (une pour E10, une autre pour Diesel).
- Si vous avez désactivé les notifications au niveau système, l'interrupteur dans l'app ne déclenchera rien. Réactivez-les dans **Paramètres Android → Applications → Sparkilo → Notifications**.

---

**Voir aussi :** [Trouver des stations](User-fr-Finding-Stations) · [Historique des prix et prédictions](User-fr-Price-History-And-Predictions)
**Suivant :** [Planification d'itinéraire →](User-fr-Route-Planning)

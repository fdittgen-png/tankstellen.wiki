# Favoris et alertes de prix

## Favoris

Marquez n'importe quelle station comme favorite en touchant l'icône ★ sur l'écran de détail ou sur une carte de résultat.

L'onglet **Favoris** affiche toutes vos stations sauvegardées avec les prix en direct. Les prix se rafraîchissent automatiquement à l'ouverture de l'onglet (en respectant le cache API de 5 minutes).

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

Une alerte est une règle du type « préviens-moi quand le E10 à la station X passe sous 1,65 €/L ». Vous pouvez en créer une depuis n'importe quelle page de détail de station.

### Créer une alerte

1. Touchez **Définir une alerte** sur le détail de la station.
2. Choisissez le **type de carburant**.
3. Définissez le **prix seuil**.
4. Optionnellement : **actif entre** certaines heures (par ex. uniquement en semaine de 7 h à 9 h).
5. Enregistrez.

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
- Si vous avez désactivé les notifications au niveau système, l'interrupteur dans l'app ne déclenchera rien. Réactivez-les dans **Paramètres Android → Applications → Tankstellen → Notifications**.

---

**Voir aussi :** [Trouver des stations](User-fr-Finding-Stations) · [Historique des prix et prédictions](User-fr-Price-History-And-Predictions)
**Suivant :** [Planification d'itinéraire →](User-fr-Route-Planning)

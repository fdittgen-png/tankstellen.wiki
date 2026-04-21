# Favoris et alertes de prix

## Favoris

Marque n'importe quelle station comme favorite en appuyant sur l'icône ★ sur l'écran de détail de la station ou sur une carte de résultat de recherche.

L'onglet **Favoris** affiche toutes tes stations enregistrées avec les prix en direct. Les prix se rafraîchissent automatiquement quand tu ouvres l'onglet (dans le respect du cache API de 5 minutes).

### Ce qui est enregistré
Chaque favori stocke l'ID de la station, ses données complètes (adresse, services, moyens de paiement acceptés, etc.) et les derniers prix. Ainsi les favoris fonctionnent **hors ligne** — les derniers prix connus sont affichés même sans connexion réseau.

### Ordre de tri
- Par prix (le moins cher en premier, par défaut)
- Par distance depuis toi
- Alphabétique

### Actions de balayage

Sur une carte de favori :

- **Balayer vers la droite** — ouvrir dans ton application de navigation
- **Balayer vers la gauche** — retirer des favoris (avec snackbar d'annulation)

### Synchronisation multi-appareils

Si tu actives **TankSync** (voir [Confidentialité, profils et synchro](User-fr-Privacy-Profiles-Sync)), tes favoris sont miroir entre appareils. La synchro est « local-first » : tes modifications locales gagnent toujours en cas de conflit.

## Alertes de prix

Une alerte est une règle du type « préviens-moi quand le E10 à la station X descend sous 1,65 €/L ». Tu peux en créer une depuis n'importe quelle page de détail de station.

### Créer une alerte

1. Appuie sur **Définir une alerte** sur le détail de la station.
2. Choisis le **type de carburant**.
3. Règle le **seuil** de prix.
4. Facultatif : **actif entre** telles heures (p. ex. uniquement en semaine 7h–9h).
5. Enregistre.

### Comment les alertes sont vérifiées

L'application exécute une tâche d'arrière-plan :

- Toutes les **30 minutes** si ton téléphone est en charge
- Toutes les **1 heure** sinon
- Uniquement quand le téléphone a une connexion réseau

La tâche d'arrière-plan récupère les prix en direct pour toutes les stations sur lesquelles tu as des alertes, compare chacune au seuil et si un prix descend en dessous, déclenche une **notification locale**. Appuie sur la notification pour aller au détail de la station.

### Impact sur la batterie

La vérification représente quelques Ko de trafic réseau, s'exécute dans un créneau d'arrière-plan géré par l'OS, et respecte le mode Doze. Coût attendu sur la batterie : négligeable (< 0,5 % par jour).

### Arrêter de recevoir des alertes

Ouvre **Paramètres → Alertes**, ou balaye vers la gauche sur la carte d'alerte pour la supprimer. Tu peux aussi mettre une alerte en pause (bascule) sans la supprimer.

### Remarques et astuces

- **Les alertes n'utilisent pas le GPS** — seulement les coordonnées mises en cache de la station.
- Les seuils sont par **type de carburant**. Une seule station peut avoir plusieurs alertes (une pour E10, une autre pour Diesel).
- Si tu as désactivé les notifications au niveau système, la bascule dans l'application ne déclenchera rien. Réactive-les dans **Paramètres Android → Applications → Tankstellen → Notifications**.

---

**Suivant :** [Planification d'itinéraire →](User-fr-Route-Planning)

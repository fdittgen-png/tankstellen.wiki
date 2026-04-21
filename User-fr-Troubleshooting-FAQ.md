# Dépannage et FAQ

## « Aucun prix trouvé »

1. **Vérifie ton pays.** Paramètres → Pays. Un profil enregistré pour l'Allemagne appellera l'API allemande ; si tu voyages en France, change de pays.
2. **Vérifie la connectivité.** Hors ligne → pas de prix en direct. L'application se replie sur les derniers prix connus en cache (marqués périmés en rouge).
3. **Panne d'API pays.** Les API gouvernementales tombent parfois. Réessaie dans quelques minutes. Consulte [downdetector](https://downdetector.com) ou la page [GitHub Issues](https://github.com/fdittgen-png/tankstellen/issues).
4. **Cache périmé.** Tirer-pour-rafraîchir ou appuie sur le bouton de rafraîchissement. L'application relance l'API.

## Allemagne : « Clé API manquante » ou « Clé API invalide »

- Tu as besoin d'une clé API **gratuite** depuis [creativecommons.tankerkoenig.de](https://creativecommons.tankerkoenig.de/).
- Le format de la clé est un UUID : `00000000-0000-0000-0000-000000000002`.
- Colle-la dans **Paramètres → Clés API → Allemagne**.
- Si ça échoue encore, la clé peut avoir été limitée en débit suite à un usage intensif. Le service limite par clé — ne partage pas les clés publiquement.

## La localisation est « inconnue » ou le GPS ne se fixe jamais

- Ouvre Paramètres Android → Localisation → active. Accorde à l'application l'autorisation **Pendant l'utilisation**.
- En intérieur ? Le GPS ne peut pas se fixer en intérieur. Sors ou utilise la recherche par code postal à la place.
- Si l'application dit *« Localisation approximative seulement »* — active la localisation précise dans les paramètres système.

## Le routage est lent ou échoue

- Le service de routage (OSRM) est public et parfois lent.
- Réessaie. L'application met en cache la polyligne donc la deuxième tentative est généralement instantanée.
- Si tu vois régulièrement des délais dépassés, ouvre un ticket avec le départ/arrivée d'itinéraire utilisé.

## L'adaptateur OBD2 ne se connecte pas

**Rien trouvé pendant le scan :**

- Le contact voiture doit être **allumé** (accessoire ou run, pas éteint). Moteur tournant, c'est bon.
- La LED de l'adaptateur doit être allumée et fixe (bleu pour la plupart des modèles). Si elle clignote ou est éteinte, rebranche-le.
- Bluetooth doit être activé sur le téléphone.
- Android 12+ : as-tu accordé **Bluetooth Scan** et **Bluetooth Connect** ? Ouvre Paramètres Android → Applications → Tankstellen → Autorisations.
- Android 11- : l'application a besoin de l'autorisation **Localisation** pour énumérer les appareils BLE (bizarrerie de l'OS — l'application n'enregistre jamais ta localisation pour ça).

**Adaptateur visible mais la connexion échoue :**

- Erreur *« Ne répond pas »* — clone bon marché. Attends 30 s, réessaie. Essaie de démarrer brièvement le moteur.
- Erreur *« Échec init protocole »* — puce ELM327 contrefaite. Essaie un autre modèle d'adaptateur ; le vLinker FS est une option fiable et abordable.
- Erreur *« Autorisation refusée »* — ré-accorde dans les paramètres système ; certains Android oublient les autorisations Bluetooth après redémarrage.

**Se connecte mais le compteur kilométrique affiche 0 ou faux :**

- Ta voiture n'expose peut-être pas le PID A6. L'application réessaie avec le PID 31 et le Mode 22 constructeur (basé sur le VIN).
- Certaines voitures européennes plus anciennes (avant 2008) n'exposent pas du tout le compteur via OBD2. Il faudra saisir manuellement.

## Les notifications ne se déclenchent pas pour les alertes de prix

- Notifications système activées ? Paramètres Android → Applications → Tankstellen → Notifications → **Autoriser**.
- Téléphone en économie d'énergie ultra ? Les économiseurs agressifs d'Android tuent WorkManager. Mets l'application en liste blanche : Paramètres → Batterie → *non restreinte*.
- Le téléphone était hors ligne à l'heure de vérification planifiée. La vérification s'exécute à la prochaine fenêtre réseau.
- Le prix n'est pas encore effectivement descendu sous le seuil.

## Le widget d'écran d'accueil ne se met pas à jour

- Android limite les mises à jour de widget à une fois toutes les 30 min minimum. C'est une politique système.
- Le widget utilise le même cache que l'application. Ouvre l'application et tire-pour-rafraîchir pour forcer une mise à jour.

## L'application plante au lancement

- Vérifie **Paramètres → Vider le cache** (via les paramètres système Android).
- Si le plantage persiste, ouvre un ticket avec : version Android, modèle de téléphone, version de l'application (depuis Paramètres → À propos), et le dernier rapport de plantage (l'application propose **Signaler** au prochain lancement).

## Comment sauvegarder mes données ?

**Paramètres → Données → Exporter toutes les données** → fichier JSON. Stocke-le en lieu sûr. À la réinstallation, *Importer* sur le même écran.

Les utilisateurs TankSync n'ont pas besoin de le faire — les données vivent sur leur instance Supabase.

## La carte affiche des tuiles grises / vides

- Arrive sporadiquement sur les connexions faibles.
- Tire vers le bas pour rafraîchir la carte.
- Si ça persiste après avoir fermé et rouvert l'application, les serveurs de tuiles OpenStreetMap sont peut-être en limitation de débit ; réessaie quelques minutes plus tard.

## Comment supprimer toutes mes données ?

**Paramètres → Données → Réinitialiser l'application**. Efface chaque box Hive locale et vide le stockage sécurisé. Irréversible. Si tu utilises TankSync, supprime d'abord ton compte serveur : **Paramètres → TankSync → Supprimer le compte**.

## Puis-je utiliser l'application hors ligne ?

Partiellement. Les favoris fonctionnent hors ligne (derniers prix connus affichés). Les recherches nécessitent un appel réseau — tu ne peux pas découvrir de nouvelles stations sans. Les cartes mettent en cache les tuiles récemment vues, donc les zones déjà visitées se chargent.

---

## Plus d'aide

- **Signaler un bug :** [github.com/fdittgen-png/tankstellen/issues](https://github.com/fdittgen-png/tankstellen/issues) — utilise le modèle Bug Report.
- **Demander une fonctionnalité :** modèle Feature Request, ou discutes-en d'abord dans les [Discussions](https://github.com/fdittgen-png/tankstellen/discussions).
- **Questions de confidentialité :** voir [PRIVACY.md](https://github.com/fdittgen-png/tankstellen/blob/master/PRIVACY.md).

# Confidentialité, profils et synchronisation

## Confidentialité par défaut

![Tableau de bord Confidentialité — vos données vous appartiennent : voir, exporter ou supprimer tout ce que l'app stocke](screenshots/privacy-dashboard.png)

Sparkilo est privacy-first et conçue **local-first**. Concrètement :

- **Pas de Google Play Services.** Pas de Firebase. Pas de Google Analytics. Pas d'identifiant publicitaire.
- **Pas de SDK de pistage tiers.** Vérifiez `pubspec.yaml` dans le code source — zéro dépendance d'analyse.
- **Aucun compte requis.** L'application fonctionne entièrement sans inscription.
- **Local-first.** Tout ce que l'application sait de vous reste sur votre téléphone. Ne sortent que ce dont une recherche ou une carte a besoin, plus ce que vous activez explicitement :
  - **La recherche** envoie vos coordonnées de recherche (ou votre région) à la source officielle de prix du pays où vous vous trouvez — jamais votre identité. Elles ne sont stockées sur aucun serveur exploité par le développeur.
  - **La carte** charge ses tuiles via un **proxy de tuiles** exploité par le développeur (Supabase, hébergé dans l'UE). Le proxy reçoit la zone affichée et votre adresse IP, récupère les tuiles auprès d'OpenStreetMap et ne conserve rien au-delà des journaux serveur habituels (7 jours). Désactivez-le dans **Paramètres → Confidentialité** (la version F-Droid ne l'utilise jamais) : les tuiles viennent alors directement de tile.openstreetmap.org.
  - **Les logos de marques** sont embarqués dans l'application. Leur chargement depuis Internet (logo.clearbit.com, qui verrait votre adresse IP) est **désactivé** tant que vous ne l'activez pas dans **Paramètres → Confidentialité**.
  - **Les diagnostics** sont **opt-in**. Les rapports de plantage et traces de performance ne partent vers Sentry que si vous activez l'interrupteur *Rapport d'erreurs* ; les traces sont d'abord nettoyées des e-mails, coordonnées et jetons.
  - **TankSync** (synchronisation cloud) est opt-in — voir ci-dessous.
- **Consentement RGPD au premier lancement**, plus une explication en langage clair **avant** la demande système pour l'appareil photo, le Bluetooth et les notifications.
- **Open source.** Licence MIT. Vérifiez chaque affirmation vous-même — les tests de l'application échouent si la politique de confidentialité et le code divergent.

## Qui est responsable (responsable du traitement au sens du RGPD)

Le « responsable du traitement » de vos données au sens du RGPD dépend de la façon dont vous utilisez TankSync :

| Mode | Responsable du traitement |
|---|---|
| **Sans TankSync** (par défaut) | **Vous seul.** Rien n'est stocké sur un serveur exploité par le développeur. |
| **Base de données privée** | **Vous** — vous connectez votre propre projet Supabase ; le développeur ne voit jamais ces données. |
| **Rejoindre un groupe** | **Le propriétaire du groupe** — la personne (famille, amis) qui exploite le projet Supabase partagé que vous rejoignez. |
| **Sparkilo Community** | **Le développeur, Florian DITTGEN** ([fdittgen@gmail.com](mailto:fdittgen@gmail.com)). Supabase, Inc. est sous-traitant ; la base est hébergée dans l'UE (AWS eu-central-1, Francfort). |

L'application vous indique quel cas s'applique avant la connexion, et le rappelle dans **Paramètres → Tableau de bord de confidentialité**.

## Quelles données sont sur votre téléphone

Tout ce qu'utilise l'application est stocké localement dans des bases Hive chiffrées (la clé vit dans l'Android Keystore / le Keychain iOS) :

| Box | Contenu | Chiffrée ? |
|---|---|---|
| `settings` | Configuration de l'app, pays, langue, unités | Oui (AES) |
| `profiles` | Vos profils de recherche | Oui |
| `favorites` | Stations sauvegardées + leurs données | Oui |
| `cache` | Réponses d'API en cache, itinéraires | Oui |
| `priceHistory` | Enregistrements de prix locaux sur 30 jours | Oui |
| `price_snapshots` | Instantanés de prix en cache pour le hors-ligne et le widget | Oui |
| `alerts` | Vos règles d'alerte de prix | Oui |
| `service_reminders` | Vos rappels d'entretien | Oui |
| `obd2Baselines` | Références de consommation par véhicule | Oui (AES) |
| `obd2TripHistory` | Journaux de trajets OBD2 + GPS (itinéraire, vitesse, capteurs) | Oui (AES) |
| `obd2_supported_pids` | Les données OBD2 auxquelles votre voiture répond (cache adaptateur) | Oui |
| `obd2_negotiated_protocol` | Le protocole OBD2 négocié avec votre adaptateur | Oui |

Les clés API (Allemagne, OpenChargeMap, Supabase), votre jeton GitHub et la session TankSync sont stockés dans l'Android Keystore (à base matérielle) ou dans le Keychain iOS, pas dans Hive.

## Permissions expliquées

| Permission | Pourquoi | Puis-je refuser ? |
|---|---|---|
| **Localisation** (pendant l'utilisation) | Recherche à proximité, début d'itinéraire, enregistrement de trajet | Oui — utilisez un code postal à la place |
| **Localisation** (arrière-plan, « Toujours autoriser ») | Uniquement pour l'**enregistrement automatique** OBD2, accordée séparément par véhicule, pour que l'itinéraire continue d'être enregistré écran éteint | Oui — lancez vos trajets manuellement |
| **Bluetooth Scan + Connect** | Appairage d'adaptateur OBD2 | Oui — l'OBD2 est optionnel |
| **Notifications** | Alertes de prix | Oui — les alertes ne se déclencheront pas |
| **Appareil photo** | Scan OCR de l'afficheur de pompe / du ticket (sur l'appareil) | Oui — saisissez manuellement |
| **Internet** | Appels API pour les prix | Requis |

Avant la demande système pour l'**appareil photo**, le **Bluetooth** et les **notifications**, l'application affiche sa propre courte explication : pourquoi elle a besoin de la permission et ce qui se passe si vous refusez — la décision vous revient toujours dans la boîte de dialogue du système. Vous pouvez révoquer n'importe quelle permission plus tard dans les réglages de l'appareil ; la fonctionnalité correspondante s'arrête simplement.

## Profils

Un **profil** est un ensemble de préférences : pays, type de carburant par défaut, rayon, écran d'arrivée, unités, équipements préférés, véhicule, rayon d'approche. Utilisez les profils si vous changez souvent de contexte :

- « Maison » — Allemagne, E10, rayon 10 km, favoris comme écran d'arrivée
- « Trajet domicile-travail » — France, Diesel, rayon 25 km, le moins cher comme écran d'arrivée
- « Vacances » — Espagne, E10, carte en écran d'arrivée, filtre Apple Pay activé

Changez de profil depuis **Paramètres → Profils** ou via la pastille de profil en haut à droite.

Vous avez toujours au moins un profil — l'application en crée un par défaut au premier lancement.

Les profils portent également les préférences d'**overlay d'approche** (rayon en km + la plus proche vs la moins chère dans le rayon). Voir [Consommation et OBD2 → Overlay d'approche](User-fr-Consumption-And-OBD2#overlay-dapproche).

## Tableau de bord de confidentialité

**Paramètres → Tableau de bord de confidentialité** est le seul endroit où vous voyez tout ce que l'application détient à votre sujet — chaque catégorie stockée sur l'appareil et, si TankSync est connecté, chaque ligne de votre base TankSync — et où vivent l'export, la suppression et les surfaces de diagnostic.

### Enregistrer le journal d'erreurs

Le bouton de journal d'erreurs est intitulé **Enregistrer** (il s'appelait autrefois « Copier »). Lorsqu'on le touche, l'application écrit les traces d'erreur récentes — assainies, sans e-mails, sans coordonnées GPS, sans clés API ni jetons — dans un seul fichier de votre dossier public **Downloads** via la feuille système de partage / d'enregistrement. De là, vous pouvez l'attacher à une issue GitHub pour signaler un bug. Rien n'est envoyé automatiquement.

Un repli sur le presse-papiers est utilisé sur les plateformes où l'enregistrement échoue, pour que l'action ne reste jamais silencieusement sans effet.

### Tester l'overlay d'approche

Un bouton intitulé **Tester l'overlay d'approche** injecte un état synthétique « dans le rayon » pendant **30 secondes**. Si un trajet s'enregistre (ou si vous en lancez un), la tuile PiP bascule sur la disposition prix pour cette station de test, vous permet de vérifier qu'elle s'affiche, puis se réinitialise automatiquement.

Utilisez ceci pour confirmer que l'overlay d'approche fonctionne sur votre appareil — pas besoin de passer réellement devant une vraie station pour le tester.

### Les exports vont dans Downloads

Au-delà du bouton Enregistrer, tous les exports de données (le ZIP d'export complet, le CSV d'historique des prix, le GPX de trajets) écrivent dans le dossier public Downloads pour que n'importe quel gestionnaire de fichiers puisse les récupérer. Le snackbar à l'écran confirme l'enregistrement et affiche le nom du fichier.

## TankSync (synchronisation cloud optionnelle)

TankSync est un backend Supabase **optionnel** qui reflète certaines données entre vos appareils. C'est **opt-in**. Désactivé = rien n'est stocké sur aucun serveur. Toute l'interface est traduite dans les 23 locales prises en charge.

### Trois façons de l'utiliser

1. **Sparkilo Community** — la base partagée exploitée par le développeur (Supabase, UE / Francfort). Auth anonyme : votre compte est un UUID aléatoire ; vous pouvez éventuellement lui associer une adresse e-mail pour retrouver le compte depuis un autre appareil. Les signalements de prix communautaires et les notes partagées publiquement sont lisibles par tout utilisateur connecté.
2. **Base de données privée** — déployez votre propre projet Supabase (le schéma SQL + les Edge Functions sont dans le dépôt). Vous êtes le responsable du traitement et conservez la **pleine propriété des données** ; le développeur ne les voit jamais.
3. **Rejoindre un groupe** — connectez le projet Supabase d'une personne que vous connaissez (famille, amis). Cette personne est le responsable du traitement de la base partagée.

### Mise en place

**Paramètres → TankSync → Activer**. Ensuite :

- **Sparkilo Community :** scannez le QR code du wiki ou collez manuellement l'URL + la clé anon.
- **Base privée / groupe :** collez l'URL du projet + la clé anon.

La clé anon et votre session sont stockées dans l'Android Keystore / le Keychain iOS. Les points de terminaison HTTP non chiffrés sont refusés.

### Ce qui est synchronisé

- Favoris (stations)
- Alertes de prix
- Stations ignorées
- Notes (avec drapeau de confidentialité par note : local / privé-synchronisé / partagé publiquement)
- Itinéraires
- Véhicules — y compris le VIN et l'identifiant de l'adaptateur OBD2
- Pleins (date, station, litres, coût, kilométrage) et journaux de recharge
- Références de consommation OBD2
- **Trajets** — trajets OBD2 + GPS **avec leurs échantillons GPS**. **La synchronisation des trajets est opt-in même après l'activation de TankSync** — activez l'interrupteur dans **Paramètres → TankSync → Synchroniser les trajets** si vous souhaitez les refléter. Désactivé par défaut ; si vous l'activez plus tard, seuls les futurs trajets sont synchronisés tant que vous ne touchez pas **Rattraper**. Le serveur conserve les résumés de trajets jusqu'à ce que vous les supprimiez ; les échantillons GPS détaillés sont purgés 90 jours après le trajet.
- Signalements de prix communautaires et signalements de contenu que vous soumettez (stockés sous votre identifiant pseudonyme)

Chaque table est protégée par une sécurité au niveau des lignes : un compte ne peut jamais lire ou supprimer que ses propres lignes. Les notes partagées et les signalements de prix communautaires sont les seules lignes visibles par les autres utilisateurs connectés.

### Résolution des conflits

**Le local l'emporte toujours.** Si vous modifiez un favori sur deux téléphones simultanément, la dernière écriture sur chaque téléphone est canonique pour ce téléphone-là. La synchronisation ajoute / modifie mais ne supprime jamais silencieusement — seule votre action de suppression explicite déclenche une suppression côté serveur, et les suppressions se propagent à vos autres appareils.

## Export et effacement des données

**Paramètres → Tableau de bord de confidentialité** :

- **Exporter toutes mes données** → un seul ZIP avec un JSON lisible par machine par catégorie — favoris, alertes, profils, itinéraires, historique des prix, véhicules, pleins, trajets avec leurs échantillons GPS plus un GPX par trajet, références, rappels d'entretien, journaux de recharge et votre registre de consentement — plus un export JSON de chaque table serveur si TankSync est connecté. Enregistré dans Downloads.
- **Exporter l'historique des prix** → CSV enregistré dans Downloads.
- **Supprimer toutes les données** → efface **tout** sur l'appareil — profils, favoris, alertes, historique des prix, prix en cache, véhicules, pleins, trajets enregistrés et leurs échantillons GPS, références OBD2 et caches d'adaptateur, rappels d'entretien, succès, traces d'erreur, clés API, jetons et données du widget d'écran d'accueil — et ramène l'application à l'état du premier lancement. Irréversible.

## Vos droits sous le RGPD

Chaque droit des articles 15 à 22 du RGPD a un bouton dans l'application — aucune demande au support n'est nécessaire :

- **Accès** — **Paramètres → Tableau de bord de confidentialité** affiche chaque catégorie stockée sur l'appareil et, une fois connecté, chaque ligne de votre base TankSync.
- **Export (portabilité)** — **Tableau de bord de confidentialité → Exporter toutes mes données** (le ZIP décrit ci-dessus).
- **Rectification** — modifiez n'importe quelle entrée directement dans l'application ; la modification se synchronise si TankSync est activé.
- **Effacement**
  - *Sur l'appareil :* **Tableau de bord de confidentialité → Supprimer toutes les données** (voir ci-dessus).
  - *Sur le serveur :* **TankSync → Transparence des données → Supprimer le compte** efface chaque ligne qui vous appartient en **une seule transaction** — favoris, alertes, stations ignorées, signalements de prix, signalements de contenu, véhicules, pleins, itinéraires, références, notes, trajets, partages de trajets donnés ou reçus, pings de temps d'attente, réglages de synchronisation, registres de suppression et votre ligne utilisateur — puis supprime l'identité du compte elle-même, y compris toute adresse e-mail associée. Si une table n'a pas pu être effacée, l'application vous dit **laquelle** au lieu de prétendre au succès. Irréversible.
  - *Éléments individuels :* chaque favori, alerte, véhicule, plein, trajet, signalement de prix et de contenu peut être supprimé isolément ; **Oublier tous les trajets synchronisés** efface uniquement les lignes de trajets en laissant le reste intact.
- **Retirer un consentement** — **Paramètres → Confidentialité et données** liste chaque consentement donné (localisation, TankSync, synchronisation des trajets, diagnostics, décodage VIN en ligne, …) avec la date et la version de la politique que vous avez vue. Désactivez-en un et l'application arrête immédiatement le traitement correspondant ; le traitement antérieur reste licite.
- **Limitation / opposition** — désactivez TankSync, la synchronisation des trajets, le proxy de tuiles ou les diagnostics dans les Paramètres ; révoquez la permission de localisation, Bluetooth, appareil photo ou notifications dans les réglages de l'appareil.
- **Réclamation** — vous pouvez introduire une réclamation auprès d'une autorité de contrôle, en particulier dans l'État membre de l'UE de votre résidence habituelle, de votre lieu de travail ou du lieu de la violation alléguée. Le développeur apprécierait de pouvoir traiter votre préoccupation en premier : [fdittgen@gmail.com](mailto:fdittgen@gmail.com).

Si vous ne pouvez plus accéder à l'application, demandez la suppression par e-mail depuis l'adresse associée à votre compte. Un compte anonyme jamais associé à un e-mail ne peut être identifié par personne — développeur compris — sans l'appareil sur lequel il a été créé.

Le texte complet est la **[Politique de confidentialité v3, 29 août 2026](https://fdittgen-png.github.io/tankstellen/privacy-policy/fr/)** (en français ; [original anglais](https://fdittgen-png.github.io/tankstellen/privacy-policy/) et les 23 langues de l'application). L'application enregistre la version à laquelle vous avez consenti et réaffiche la politique dès qu'elle change.

---

**Voir aussi :** [Premiers pas](User-fr-Getting-Started) (consentement RGPD au premier lancement) · [Consommation et OBD2](User-fr-Consumption-And-OBD2) (overlay d'approche)
**Suivant :** [Dépannage et FAQ →](User-fr-Troubleshooting-FAQ)

# Confidentialité, données et synchronisation

Les promesses de confidentialité de Sparkilo sont vérifiables, et c'est sur cette page qu'on les vérifie.

---

## La confidentialité par défaut

<img src="guide/privacy-dashboard-1.jpg" width="340" alt="En-tête du tableau de bord confidentialité : vos données vous appartiennent, profil, clés API, état de synchronisation">

*Réglages → Confidentialité et données → **Tableau de bord Confidentialité**. Tout ce que l'application détient, sur un écran lisible.*

Concrètement :

- **Pas de Google Play Services. Pas de Firebase. Pas de Google Analytics. Pas d'identifiants publicitaires.**
- **Aucun SDK de traçage tiers** — le `pubspec.yaml` public ne contient aucune dépendance d'analytique.
- **Aucun compte requis.** L'application est pleinement fonctionnelle sans.
- **Local-first.** Tout reste sur votre téléphone tant que vous n'activez rien.
- **Consentement avant traitement**, plus une explication en langage clair *avant* chaque demande système.
- **Open source, MIT.** Les propres tests du projet échouent si la politique de confidentialité et le code divergent.

### Ce qui quitte réellement le téléphone

| Donnée | Vers qui | Quand | Évitable ? |
|---|---|---|---|
| Coordonnées de recherche ou code de région | Le fournisseur officiel de votre pays | À chaque recherche en direct | Chercher par code postal plutôt qu'au GPS |
| Zone de carte + IP | Le proxy de tuiles UE du développeur, qui récupère chez OpenStreetMap | Usage de la carte | Désactiver le proxy — OpenStreetMap voit alors votre IP directement |
| Votre IP | logo.clearbit.com | Uniquement si vous activez les logos en ligne | Laisser désactivé (défaut) |
| Traces de plantage expurgées | Sentry | Uniquement avec *Rapport d'erreurs* activé | Désactivé par défaut |
| Vos lignes synchronisées | La base TankSync que vous avez choisie | Uniquement avec TankSync activé | Désactivé par défaut |

**Votre identité ne fait jamais partie d'une requête de prix**, et le développeur n'exploite aucun serveur qui stocke vos recherches.

---

## Qui est responsable de traitement

Cela dépend entièrement de votre usage de TankSync :

| Mode | Responsable |
|---|---|
| **Sans TankSync** *(défaut)* | **Vous seul.** Rien ne réside sur un serveur exploité par le développeur |
| **Votre projet Supabase** | **Vous** — le développeur ne le voit jamais |
| **La base d'un groupe** | **Le propriétaire du groupe** qui exploite ce projet |
| **Sparkilo Community** | **Le développeur, Florian DITTGEN** ([fdittgen@gmail.com](mailto:fdittgen@gmail.com)) ; Supabase, Inc. est sous-traitant ; hébergement dans l'UE (AWS eu-central-1, Francfort) |

L'application indique le cas qui s'applique **avant** la connexion, puis à nouveau dans le tableau de bord.

---

## Ce qui est stocké sur votre téléphone

<img src="guide/privacy-dashboard-2.jpg" width="340" alt="Données sur cet appareil : favoris, notes, profils de recherche, entrées en cache, clé API, stockage estimé">

*Des compteurs, pas des assurances vagues. « Afficher 5 lignes vides » déplie les catégories actuellement vides.*

Tout réside dans des **bases Hive chiffrées** ; la clé est dans l'Android Keystore / le Trousseau iOS.

| Boîte | Contenu |
|---|---|
| `settings` | Configuration, pays, langue, unités |
| `profiles` | Vos profils de recherche |
| `favorites` | Stations enregistrées avec toutes leurs données |
| `cache` | Réponses d'API et itinéraires en cache |
| `priceHistory` | Les relevés de prix locaux sur 30 jours |
| `price_snapshots` | Instantanés pour l'usage hors ligne et le widget |
| `alerts` | Vos règles d'alerte |
| `service_reminders` | Rappels d'entretien |
| `obd2Baselines` | Baselines de consommation par véhicule |
| `obd2TripHistory` | Trajets : route, vitesse, capteurs |
| `obd2_supported_pids` / `obd2_negotiated_protocol` | Caches des capacités de l'adaptateur |

Les clés API, le jeton GitHub et la session TankSync vivent dans le coffre matériel, pas dans Hive.

<img src="guide/privacy-dashboard-3.jpg" width="340" alt="Suite des compteurs : alertes, stations suivies, itinéraires, entrées en cache, indicateurs de clés">

*Suite — y compris le fait qu'un champ de clé soit rempli, sans jamais montrer la clé.*

---

## Autorisations

| Autorisation | Pourquoi | Refusable ? |
|---|---|---|
| **Position** *(pendant l'utilisation)* | Recherche à proximité, départ d'itinéraire, enregistrement | Oui — utiliser un code postal |
| **Position** *(« Toujours autoriser »)* | **Uniquement** l'enregistrement automatique OBD2, pour que la route continue écran éteint | Oui — démarrer les trajets à la main |
| **Recherche + connexion Bluetooth** | Appairage de l'adaptateur | Oui — l'OBD2 est facultatif |
| **Notifications** | Alertes de prix | Oui — les alertes ne partiront pas |
| **Caméra** | OCR sur appareil des pompes, tickets et QR | Oui — saisir à la main |
| **Internet** | Appels de prix et de carte | Requis |

Jusqu'à Android 11, le système exige la **position** pour tout balayage Bluetooth — une règle de plateforme, pas un choix de traçage. Toute autorisation se révoque ensuite dans les réglages système ; la fonction concernée s'arrête simplement.

---

## Consentements

<img src="guide/sync-and-account.jpg" width="340" alt="Synchronisation et compte avec l'entrée Consentements expliquant où les trajets sont stockés">

*Les consentements sont listés avec la **date à laquelle vous les avez donnés** et la **version de la politique** que vous avez vue — la piste d'audit exigée par le RGPD.*

En retirer un arrête immédiatement le traitement correspondant ; les traitements antérieurs restent licites. Les consentements de synchronisation cloud et de trajets sont rangés avec les autres, pour que l'image complète soit au même endroit.

---

## Utilisateurs bloqués

<img src="guide/privacy-dashboard-4.jpg" width="340" alt="Section utilisateurs bloqués et bloc de synchronisation cloud avec l'interrupteur des profils appris">

*Le contenu partagé par un compte bloqué est masqué sur cet appareil. Le blocage est local — il ne signale pas le compte.*

---

## TankSync (synchronisation cloud facultative)

Sur activation. Désactivé signifie que rien n'est stocké sur aucun serveur, nulle part.

### Trois formes de déploiement

1. **Sparkilo Community** — la base partagée exploitée par le développeur (Supabase, UE/Francfort). Votre compte est un UUID aléatoire ; vous pouvez lier une adresse e-mail pour y accéder depuis un autre appareil. Les signalements communautaires et les notes partagées publiquement sont lisibles par tout utilisateur connecté.
2. **Votre projet Supabase** — le schéma SQL et les Edge Functions sont dans le dépôt. Vous êtes responsable de traitement et gardez la pleine propriété.
3. **La base d'un groupe** — connectez-vous au projet de proches. Cette personne est responsable de traitement.

### Mise en place

**Réglages → Synchronisation et compte → Activer.** Pour Community, scannez le QR du wiki ou collez l'URL et la clé anon ; pour un projet propre ou de groupe, collez l'URL du projet et la clé anon. Les deux sont conservées dans le coffre matériel, et les points d'accès en HTTP simple sont refusés d'emblée.

> **Auto-hébergeurs :** après une mise à jour, l'écran peut avertir que votre **schéma est obsolète**. Rejouez le SQL d'installation proposé — sinon la synchronisation des nouvelles tables échoue **en silence**, ce qui est bien pire qu'une erreur visible.

### Ce qui se synchronise

Favoris · alertes de prix · stations ignorées · notes (avec un indicateur de confidentialité par note : locale / privée synchronisée / partagée publiquement) · itinéraires · véhicules VIN et identifiant d'adaptateur compris · pleins et journaux de recharge · baselines de consommation · signalements communautaires et de contenu que vous soumettez.

**Les trajets sont à part.** Leur synchronisation reste facultative *même après* l'activation de TankSync. Une fois activée, seuls les trajets futurs se synchronisent tant que vous n'avez pas aussi touché **Rattraper**. Côté serveur, les résumés de trajet restent jusqu'à suppression ; les échantillons GPS détaillés sont purgés après 90 jours.

Chaque table est protégée par sécurité au niveau ligne : un compte ne peut lire ou supprimer que ses propres lignes. Les notes partagées et les signalements communautaires sont les seules lignes visibles des autres utilisateurs connectés.

### Conflits

**Le local gagne toujours.** La synchronisation ajoute et met à jour, mais ne supprime jamais en silence — seule votre suppression explicite déclenche une suppression serveur, qui se propage ensuite à vos autres appareils.

---

## Export, sauvegarde et effacement

<img src="guide/privacy-dashboard-5.jpg" width="340" alt="Exporter toutes les données en ZIP, JSON, CSV, enregistrer le journal d'erreurs et tout supprimer">

*Quatre exports et un bouton rouge irréversible, au même endroit.*

| Action | Ce que vous obtenez |
|---|---|
| **Exporter toutes mes données (ZIP)** | Un JSON lisible par machine par catégorie — favoris, alertes, profils, itinéraires, historique des prix, véhicules, pleins, trajets avec échantillons GPS et un GPX par trajet, baselines, rappels d'entretien, journaux de recharge et votre trace de consentement — plus chaque table serveur si TankSync est connecté |
| **Exporter en JSON / CSV** | Le même contenu en un fichier à plat |
| **Enregistrer le journal d'erreurs** | Traces expurgées — sans e-mails, coordonnées, clés ni jetons — écrites dans les Téléchargements pour un rapport de bug. Rien n'est jamais envoyé automatiquement |
| **Tout supprimer** | Efface l'appareil et remet l'application à son état de premier lancement. Irréversible |

Tous les exports atterrissent dans le dossier **Téléchargements public**, pour que n'importe quel gestionnaire de fichiers les trouve ; un message confirme le nom du fichier.

Pour un instantané restaurable plutôt qu'un export de données, voyez **Réglages → Sauvegarde et restauration** — voir [Référence des réglages](User-fr-Settings-Reference#sauvegarde-et-restauration).

---

## Vos droits au titre du RGPD

Chaque droit des articles 15 à 22 a un bouton. Aucune demande d'assistance nécessaire.

- **Accès** — le tableau de bord liste chaque catégorie sur l'appareil et, si connecté, chaque ligne de votre base TankSync.
- **Portabilité** — *Exporter toutes mes données*.
- **Rectification** — modifiez n'importe quelle entrée sur place ; la modification se synchronise si TankSync est actif.
- **Effacement**
  - *Appareil :* **Tout supprimer**.
  - *Serveur :* **Synchronisation et compte → Transparence des données → Supprimer le compte** efface chaque ligne vous appartenant **en une transaction** — favoris, alertes, stations ignorées, signalements de prix et de contenu, véhicules, pleins, itinéraires, baselines, notes, trajets, partages de trajets donnés et reçus, réglages de synchronisation, traces de suppression et votre ligne utilisateur — puis l'identité du compte elle-même, e-mail lié compris. Si une table n'a pas pu être effacée, l'application **vous dit laquelle** au lieu de proclamer le succès.
  - *Éléments isolés :* tout est supprimable individuellement ; **Oublier tous les trajets synchronisés** ne nettoie que les lignes de trajets.
- **Retrait du consentement** — Réglages → Confidentialité et données ; le traitement cesse immédiatement.
- **Limitation / opposition** — désactivez TankSync, la synchronisation des trajets, le proxy de tuiles ou les diagnostics ; révoquez les autorisations dans les réglages système.
- **Réclamation** — auprès d'une autorité de contrôle, notamment celle de votre résidence, de votre lieu de travail ou du lieu de la violation supposée. Le développeur apprécierait de pouvoir corriger d'abord : [fdittgen@gmail.com](mailto:fdittgen@gmail.com).

Si vous ne pouvez plus ouvrir l'application, demandez la suppression par e-mail depuis l'adresse liée au compte. **Un compte anonyme jamais lié à un e-mail ne peut être identifié par personne — y compris le développeur — sans l'appareil qui l'a créé.** C'est le prix de ne pas vous demander de vous inscrire.

Texte intégral : **[Politique de confidentialité v3, 29 août 2026](https://fdittgen-png.github.io/tankstellen/privacy-policy/fr/)**, disponible dans les 23 langues de l'application. L'application retient la version à laquelle vous avez consenti et la réaffiche à chaque changement.

---

<details>
<summary>Vue d'ensemble — tableau de bord confidentialité, page entière</summary>

<img src="guide/full/privacy-dashboard.jpg" width="420" alt="Tableau de bord confidentialité complet assemblé à partir de cinq captures">

</details>

---

**Voir aussi :** [Référence des réglages](User-fr-Settings-Reference) · [Comment fonctionne Sparkilo → Où vivent vos données](User-fr-How-It-Works#où-vivent-vos-données)
**Suite :** [Dépannage et FAQ →](User-fr-Troubleshooting-FAQ)

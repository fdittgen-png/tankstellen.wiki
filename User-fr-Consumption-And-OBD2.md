# Suivi de consommation et OBD2

La moitié « Conduire plus malin » du slogan. Chaque litre que vous ne brûlez pas, c'est de l'argent économisé et du CO₂ évité.

Cette page couvre l'onglet Consommation — pleins manuels, trajets GPS seul, enregistrement de trajets OBD2, overlay Picture-in-Picture, enregistrement automatique et overlay d'approche. Activez l'onglet depuis **Paramètres → Profil** (Moyen ou Complet) ou via les bascules individuelles de fonctionnalités.

## Journal des pleins

Sous l'onglet **Consommation**, touchez **➕ Ajouter un plein**. Saisissez :

- **Date** (auto = maintenant)
- **Véhicule** — thermique ou VE, depuis votre profil de véhicule
- **Type de carburant**
- **Litres / kWh**
- **Coût total**
- **Relevé compteur**
- Optionnel : **station**, **notes**

L'application calcule :

- **L/100 km** (ou MPG, selon vos unités)
- **€/L**
- **€/100 km**
- **CO₂ par trajet** (en utilisant le facteur de combustion officiel de votre carburant)

## Éco-score par plein

Chaque plein reçoit un badge comparant votre **L/100 km** à une moyenne glissante de vos trois derniers pleins du même carburant :

| Écart | Badge | Signification |
|---|---|---|
| ≥ 3 % **mieux** | 🟢 En progrès | Vous avez brûlé sensiblement moins que votre référence |
| à ±3 % | ⚪ Stable | À peu près comme d'habitude |
| ≥ 3 % **pire** | 🟠 En recul | Vous avez consommé plus — vérifiez la pression des pneus, le style de conduite, le froid, le coffre de toit |

**Phase d'apprentissage :** le badge n'apparaît qu'à partir de 4 pleins du même type de carburant, pour que la moyenne glissante soit significative.

## OCR de l'afficheur de pompe

Au lieu de saisir, touchez le bouton **📷 Scanner** et pointez l'appareil photo vers l'afficheur de la pompe. L'application lit les chiffres à 7 segments et pré-remplit :

- Litres distribués
- Coût total
- Prix par litre
- Numéro de pompe (s'il est affiché)

Fonctionne au mieux avec un téléphone stable, une lumière claire et un cadrage horizontal. Si une valeur semble incorrecte, touchez pour modifier — le scan est un raccourci, pas un verrou.

## Trajets — enregistrer un trajet

L'OBD2 est **optionnel**, pas obligatoire. Il y a deux modes d'enregistrement :

### GPS seul (profil Moyen)

Sur le profil Moyen, l'application enregistre les trajets avec le seul GPS du téléphone — sans adaptateur, sans appairage Bluetooth, sans matériel supplémentaire. L'onglet Trajets affiche en direct la distance, le temps écoulé, et une carte de l'itinéraire post-trajet que vous pouvez exporter en GPX.

La valeur L/100 km est **estimée** : l'application calibre une matrice par véhicule à partir de vos pleins récents + des distances de trajets dérivées du GPS. Après **3 à 8 pleins**, l'estimation converge à quelques pourcents près de votre consommation réelle. Jusque-là, le trajet est affiché mais la L/100 km est marquée comme préliminaire.

### Piloté par OBD2 (profil Complet)

Sur le profil Complet, vous appairez une fois un adaptateur OBD2 compatible ELM327, puis vous lancez les trajets directement depuis l'onglet Trajets. Les flux PID en direct (régime, vitesse, débit de carburant, charge moteur, accélérateur) alimentent le coaching en cours de trajet et une L/100 km bien plus précise — sans phase de calibration.

## Enregistrement automatique

Une fois qu'un adaptateur est appairé à un véhicule, l'application peut prendre l'enregistrement entièrement en charge :

- **Auto-appairage** — le premier appairage manuel mémorise l'association adaptateur ↔ véhicule.
- **Auto-connexion à la proximité BLE** — quand l'OS voit l'adaptateur appairé s'annoncer, l'application se reconnecte en arrière-plan.
- **Auto-démarrage au mouvement** — une fois connecté et en mouvement, le trajet démarre tout seul.
- **Auto-sauvegarde à la déconnexion** — lorsque vous coupez le moteur et que l'adaptateur perd l'alimentation, le trajet est finalisé et sauvegardé.

> **Note plateforme :** l'enregistrement automatique est **vérifié sur Android**. Sur iOS, le réveil en arrière-plan au niveau de l'OS nécessaire à « l'auto-connexion à la mise sous tension de l'adaptateur » est encore en chantier (suivi par l'issue #1542). Tant qu'il n'est pas livré, les utilisateurs iOS démarrent les trajets manuellement.

## Overlay Picture-in-Picture

Pendant qu'un trajet s'enregistre, vous pouvez réduire l'application en une petite tuile flottante (Picture-in-Picture Android). La tuile est **adaptative au contexte** — elle affiche le chiffre le plus utile pour l'état courant, suffisamment gros pour être lu d'un coup d'œil :

| Situation | Grand chiffre | Ligne secondaire |
|---|---|---|
| **OBD2 connecté** | **L/100 km** en direct (ou L/h au ralenti) | distance · durée écoulée |
| **GPS seul, en cours de trajet** (distance ≥ 0,1 km) | **Distance** parcourue | durée écoulée |
| **Pré-roll** (GPS en cours de fixation, distance ≈ 0) | **Temps écoulé** | — |

L'en-tête statique « L/100 km » des versions précédentes a disparu. Chaque disposition choisit le chiffre le plus utile en fonction de ce qui est réellement diffusé, pour que la tuile ne gaspille jamais de la place sur un placeholder.

### Overlay d'approche

Lorsqu'un trajet s'enregistre et que vous passez à moins de **`profile.approachRadiusKm`** (1 km par défaut) d'une station, la tuile PiP bascule sur une **disposition prix carburant** géante pour cette station. Vous voyez le prix pour votre carburant actif, la marque et la distance, tout cela suffisamment gros pour être lu d'un coup d'œil.

La station ciblée dépend de **Paramètres → Profil → Overlay d'approche** :

- **La plus proche** (par défaut) — la première station dont vous avez croisé le rayon.
- **La moins chère dans le rayon** — la station la moins chère actuellement à l'intérieur de votre rayon.

Quand vous quittez le rayon, la disposition prix reste affichée pendant un **délai de grâce de 5 secondes** avant de revenir à la tuile par défaut — les courtes incursions dans le rayon ne provoquent pas de scintillement.

### Essayer l'overlay d'approche sans rouler

Vous n'avez pas besoin de passer réellement devant une station pour voir l'overlay fonctionner. Ouvrez **Paramètres → Tableau de bord de confidentialité → Tester l'overlay d'approche**. Le bouton injecte un **état synthétique « dans le rayon »** pendant 30 secondes — la tuile PiP bascule immédiatement sur la disposition prix pour que vous puissiez vérifier qu'elle s'affiche, puis se réinitialise automatiquement.

## Adaptateur OBD2

Un adaptateur OBD2 est un petit boîtier qui se branche sur le port de diagnostic de votre voiture (généralement sous le tableau de bord) et expose en temps réel les données moteur via Bluetooth : régime, vitesse, débit carburant, MAF, charge moteur et l'odomètre précis.

### Adaptateurs pris en charge

Tankstellen reconnaît **16 modèles d'adaptateurs** par leur nom d'annonce Bluetooth. Chaque ligne porte un niveau de compatibilité pour que vous sachiez à quoi vous attendre avant d'acheter :

- ✅ **Testé** — le mainteneur a confirmé qu'il s'appaire et diffuse les données PID en direct sur du matériel réel. Le choix le plus sûr si vous n'en possédez pas déjà un.
- 👤 **Vérifié par utilisateur** — au moins un utilisateur a signalé qu'il fonctionne.
- ⚠️ **Théorique** — le nom de profil et le transport Bluetooth sont corrects, mais il n'y a pas encore eu de vérification de bout en bout. La plupart devraient quand même fonctionner ; si le vôtre fonctionne (ou non), [ouvrez une issue](https://github.com/fdittgen-png/tankstellen/issues) pour que nous puissions le promouvoir.

| Adaptateur | Transport | Notes | Compatibilité |
|---|---|---|---|
| vLinker FS | BT classique | Modèle dominant Amazon-EU ; recommandé | ✅ Testé |
| vLinker BM-Android | BT classique | Variante SPP classique du vLinker BM+ | ✅ Testé |
| SmartOBD (BLE) | BLE | Clone générique ELM327 v1.5 | 👤 Vérifié par utilisateur |
| SmartOBD (Classic) | BT classique | Même marque, variante SPP classique | 👤 Vérifié par utilisateur |
| vLinker FD / MC | BLE | Famille Nordic UART FFF0 | ⚠️ Théorique |
| OBDLink MX+ | BLE | Adaptateur premium Scantool | ⚠️ Théorique |
| Carista OBD2 | BLE | Famille Nordic UART FFF0 | ⚠️ Théorique |
| Veepeak BLE+ | BLE | Famille Nordic UART FFF0 | ⚠️ Théorique |
| ieGeek Scanner | BLE | Clone BLE ELM327 v2.1 | ⚠️ Théorique |
| vLinker BM+ | BLE | Variante BLE-only du vLinker BM | ⚠️ Théorique |
| Konnwei KW902 | BT classique | Clone classique ELM327 v1.5 | ⚠️ Théorique |
| Vgate iCar Pro | BLE | Variante BLE (la variante WiFi n'est pas prise en charge ici) | ⚠️ Théorique |
| Panlong WiFi | — | WiFi-only ; inclus pour que le sélecteur étiquette les entrées mal appairées | ⚠️ Théorique |
| BAFX 34t5 | BT classique | ELM327 v1.5 ancien, principalement vendu aux US | ⚠️ Théorique |
| Generic ELM327 (BLE) | BLE | Fourre-tout pour les clones BLE FFF0 inconnus | ⚠️ Théorique |
| Generic ELM327 (Classic) | BT classique | Fourre-tout pour les clones SPP classiques inconnus | ⚠️ Théorique |

Si votre adaptateur n'est pas dans la liste, le profil ELM327 générique le détecte automatiquement. La plupart des clones ELM327 v1.5 / v2.1 fonctionnent ; les puces plus anciennes ou exotiques peuvent nécessiter un délai d'init plus long (voir *Connexion difficile* dans [Dépannage](User-fr-Troubleshooting-FAQ#ladaptateur-obd2-refuse-de-se-connecter)).

### Appairer un adaptateur

1. Tournez la clé de contact en position « marche » (moteur en route ou contact mis).
2. Branchez l'adaptateur sur le port OBD2.
3. Dans Tankstellen, allez dans **Consommation → Trajets → Démarrer**, ou dans **Paramètres → OBD2 → Appairer**.
4. Accordez les permissions **Bluetooth Scan** et **Bluetooth Connect** quand on vous les demande (Android 12+). Sur Android plus ancien, vous accordez **Localisation** à la place — c'est une exigence de l'OS, pas un choix de pistage.
5. Attendez ~8 secondes pour le scan. La liste affiche tous les adaptateurs compatibles trouvés.
6. Touchez votre adaptateur pour vous connecter. L'application exécute la séquence d'init ELM327 (ATZ, ATE0, ATL0, ATH0, ATSP0) et confirme.

### Ce que l'application lit

Une fois connectée, l'application peut interroger :

- **Odomètre** — essaie d'abord le PID standard A6, retombe sur PID 31 et le Mode 22 constructeur (basé sur le VIN) si votre voiture n'expose pas A6
- **Vitesse** (km/h), **régime**, **charge moteur %**, **accélérateur %**
- **Débit instantané de carburant** (L/h) — via le PID 5E, ou dérivé du MAF (débit massique d'air) si indisponible
- **Niveau de carburant %**

---

**Voir aussi :** [Confidentialité, profils et synchronisation](User-fr-Privacy-Profiles-Sync) (consentement enregistrement automatique + surface de test de l'overlay d'approche) · [Dépannage](User-fr-Troubleshooting-FAQ)
**Suivant :** [Historique des prix et prédictions →](User-fr-Price-History-And-Predictions)

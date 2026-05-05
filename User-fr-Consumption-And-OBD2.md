# Suivi de consommation et OBD2

La moitié « Conduite maligne » du slogan. Chaque litre que tu ne brûles pas, c'est de l'argent économisé et du CO₂ évité.

## Journal des pleins

Sous l'onglet **Consommation** (active-le dans **Paramètres → Afficher la consommation**), appuie sur **➕ Ajouter un plein**. Saisis :

- **Date** (auto = maintenant)
- **Véhicule** — thermique ou électrique, depuis ton profil de véhicule
- **Type de carburant**
- **Litres / kWh**
- **Coût total**
- **Relevé du compteur kilométrique**
- Facultatif : **station**, **notes**

L'application calcule :

- **L/100 km** (ou MPG selon tes unités)
- **€/L**
- **€/100 km**
- **CO₂ par trajet** (en utilisant le facteur de combustion officiel pour ton carburant)

## Éco-score par plein

À partir de la v5.0, chaque plein reçoit un badge comparant ton **L/100 km** à la moyenne glissante de tes trois derniers pleins du même carburant :

| Écart | Badge | Signification |
|---|---|---|
| ≥ 3 % **meilleur** | 🟢 En amélioration | Tu as brûlé sensiblement moins que ton niveau de référence |
| dans les ±3 % | ⚪ Stable | À peu près comme d'habitude |
| ≥ 3 % **pire** | 🟠 En dégradation | Tu as consommé plus — vérifie la pression des pneus, la conduite, le froid, le coffre de toit |

**Phase d'apprentissage** : le badge ne s'affiche qu'une fois que tu as au moins 4 pleins du même type de carburant, pour que la moyenne glissante soit significative.

## OCR de l'afficheur de pompe

Au lieu de saisir, appuie sur le bouton **📷 Scanner** et pointe la caméra vers l'afficheur de la pompe. L'application lit les chiffres 7 segments et pré-remplit :

- Litres distribués
- Coût total
- Prix par litre
- Numéro de pompe (si affiché)

Fonctionne au mieux avec un téléphone stable, un bon éclairage et un cadrage horizontal. Si une valeur semble fausse, appuie pour modifier — le scan est un raccourci, pas un verrou.

## Adaptateur OBD2

Un **adaptateur OBD2** est un petit boîtier qui se branche sur le port de diagnostic de ta voiture (généralement sous le tableau de bord) et expose les données moteur en temps réel via Bluetooth : régime, vitesse, débit de carburant, MAF, charge moteur et le **compteur kilométrique** précis.

### Adaptateurs pris en charge

Tankstellen reconnaît **16 modèles d'adaptateurs** d'après leur nom Bluetooth. Chaque ligne porte un niveau de compatibilité pour que tu saches à quoi t'attendre avant l'achat :

- ✅ **Testé** — le mainteneur a confirmé l'appairage et la lecture PID en direct sur du matériel réel. Choix le plus sûr si tu n'en as pas encore.
- 👤 **Vérifié par un utilisateur** — au moins un utilisateur a signalé que le modèle fonctionne.
- ⚠️ **Théorique** — le profil et le transport Bluetooth sont corrects, mais aucune vérification de bout en bout pour l'instant. La plupart devraient quand même fonctionner ; si le tien marche (ou pas), [ouvre une issue](https://github.com/fdittgen-png/tankstellen/issues) pour qu'on puisse le promouvoir.

| Adaptateur | Transport | Notes | Compatibilité |
|---|---|---|---|
| vLinker FS | Classic BT | Modèle dominant sur Amazon EU ; recommandé | ✅ Testé |
| vLinker BM-Android | Classic BT | Pendant SPP Classic du vLinker BM+ | ✅ Testé |
| SmartOBD (BLE) | BLE | Clone générique ELM327 v1.5 | 👤 Vérifié par un utilisateur |
| SmartOBD (Classic) | Classic BT | Même marque, variante SPP Classic | 👤 Vérifié par un utilisateur |
| vLinker FD / MC | BLE | Famille Nordic UART FFF0 | ⚠️ Théorique |
| OBDLink MX+ | BLE | Adaptateur Scantool haut de gamme | ⚠️ Théorique |
| Carista OBD2 | BLE | Famille Nordic UART FFF0 | ⚠️ Théorique |
| Veepeak BLE+ | BLE | Famille Nordic UART FFF0 | ⚠️ Théorique |
| ieGeek Scanner | BLE | Clone ELM327 v2.1 BLE | ⚠️ Théorique |
| vLinker BM+ | BLE | Pendant BLE-only du vLinker BM | ⚠️ Théorique |
| Konnwei KW902 | Classic BT | Clone ELM327 v1.5 Classic | ⚠️ Théorique |
| Vgate iCar Pro | BLE | Variante BLE (la version WiFi n'est pas gérée ici) | ⚠️ Théorique |
| Panlong WiFi | — | WiFi uniquement ; conservé pour étiqueter les entrées mal appairées | ⚠️ Théorique |
| BAFX 34t5 | Classic BT | ELM327 v1.5 ancien, surtout vendu aux États-Unis | ⚠️ Théorique |
| ELM327 générique (BLE) | BLE | Profil fourre-tout pour les clones BLE FFF0 inconnus | ⚠️ Théorique |
| ELM327 générique (Classic) | Classic BT | Profil fourre-tout pour les clones SPP Classic inconnus | ⚠️ Théorique |

Si ton adaptateur n'est pas dans la liste, le profil ELM327 générique le prend automatiquement en charge. La plupart des clones ELM327 v1.5 / v2.1 fonctionnent ; les puces anciennes ou exotiques peuvent demander un délai d'initialisation plus long (voir *Problème de connexion* plus bas).

### Appairer un adaptateur

1. Tourne le contact sur la position « on » (moteur tournant ou clé en run).
2. Branche l'adaptateur sur le port OBD2.
3. Dans Tankstellen, va dans **Consommation → Ajouter un plein → Compteur via OBD2** (ou **Paramètres → OBD2 → Appairer**).
4. Accorde les autorisations **Bluetooth Scan** et **Bluetooth Connect** à la demande (Android 12+). Sur Android plus ancien, tu accordes **Localisation** à la place — c'est une exigence de l'OS, pas un choix de pistage.
5. Attends ~8 secondes pour le scan. La liste affiche tous les adaptateurs compatibles trouvés.
6. Appuie sur ton adaptateur pour te connecter. L'application exécute la séquence d'initialisation ELM327 (ATZ, ATE0, ATL0, ATH0, ATSP0) et confirme.

### Ce que lit l'application

Une fois connectée, l'application peut interroger :

- **Compteur kilométrique** — essaie le PID standard A6, se rabat sur le PID 31 et le Mode 22 constructeur (basé sur le VIN) si ta voiture n'expose pas A6
- **Vitesse** (km/h), **régime**, **charge moteur %**, **papillon %**
- **Débit de carburant instantané** (L/h) — via le PID 5E, ou dérivé du MAF (débitmètre massique) s'il n'est pas disponible
- **Niveau de carburant %**

### Quand l'utiliser

- **Enregistrer un plein** — appuie sur **Lire le compteur** pour éviter de regarder le tableau de bord
- **Enregistrement de trajet** *(prévu)* — une session en direct qui enregistre vitesse/régime/débit de carburant pour construire un résumé détaillé du trajet

### Problèmes de connexion

Si le scan ne montre rien :

- Contact voiture éteint → mets-le sur on.
- Adaptateur non alimenté → la LED bleue doit être fixe. Rebranche-le.
- Bluetooth éteint sur le téléphone → allume-le.
- Vieux clone ELM327 a besoin d'un délai d'initialisation plus long → attends 30 s, réessaie.

Si le scan trouve l'adaptateur mais la connexion échoue avec « **Ne répond pas** » : essaie un port différent (certaines voitures en ont deux), ou tourne la clé complètement sur « démarrage moteur » un instant.

Voir [Dépannage](User-fr-Troubleshooting-FAQ) pour plus de corrections.

---

**Suivant :** [Historique et prévisions de prix →](User-fr-Price-History-And-Predictions)

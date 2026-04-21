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

Tankstellen reconnaît automatiquement ces adaptateurs :

- **vLinker FS** (Bluetooth Classic SPP) — recommandé, abordable, fiable
- **vLinker FD/MC** (BLE)
- **OBDLink MX+** (BLE, la référence haut de gamme, plus cher)
- **Carista OBD2** (BLE)
- **Veepeak BLE+**
- **ELM327 générique** (BLE ou Classic) — clones bon marché

Tout adaptateur compatible ELM327 devrait fonctionner ; les modèles spécifiques sont auto-détectés pour que l'application applique les bons délais d'initialisation.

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

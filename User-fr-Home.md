# Sparkilo — Guide utilisateur (Français)

> *Payez moins le litre. Brûlez-en moins au kilomètre. Voyez exactement ce que vous avez dépensé.*

Sparkilo est une application gratuite et open-source pour **réduire le coût d'usage de votre voiture** — et sans aucun compte. Elle agit sur trois fronts :

1. **Payer moins à la pompe** — comparaison des prix carburants en temps réel sur **17 pays**, recharge VE comprise, planification d'itinéraire avec « meilleurs arrêts », alertes de prix et un historique sur 30 jours.
2. **Brûler moins au volant** — enregistrez vos trajets avec le simple GPS du téléphone (aucun matériel requis) ou branchez n'importe quel adaptateur OBD-II compatible ELM327 pour un coaching en direct, des scores par trajet et la mise en évidence des moments qui ont gaspillé du carburant.
3. **Voir ce que vous avez réellement dépensé** — un journal des pleins (saisie, scan de l'afficheur de pompe, ou scan du ticket), des statistiques de consommation et de coût, un carnet de trajets complet et un tableau de bord Carbone pour le coût et le CO₂.

Privacy-first, conforme au RGPD, sans publicité, sans traceurs. Pas de Google Play Services. Pas de Firebase. Pas de compte. Vos données vivent sur votre téléphone — une recherche n'envoie que ses coordonnées à la source de prix du pays, la carte charge des tuiles, et tout le reste (synchronisation cloud, diagnostics) est opt-in. Vous pouvez tout exporter et tout supprimer depuis l'application.

<a href="https://play.google.com/store/apps/details?id=de.tankstellen.fuelprices">
  <img alt="Disponible sur Google Play" src="https://play.google.com/intl/en_us/badges/static/images/badges/en_badge_web_generic.png" height="80"/>
</a>

---

## Contenu de ce guide utilisateur

| Page | Ce que vous y apprendrez |
|---|---|
| [Premiers pas](User-fr-Getting-Started) | Installer (sans compte), choisir votre pays, la barre du bas, votre première recherche, le calculateur |
| [Trouver des stations](User-fr-Finding-Stations) | Le bouton Recherche central, lire une carte de station, la carte, les filtres, le calculateur de coût, le widget d'écran d'accueil |
| [Favoris et alertes](User-fr-Favorites-And-Alerts) | Sauvegarder des stations et des bornes VE, alertes par station et par rayon, statistiques d'alertes |
| [Planification d'itinéraire](User-fr-Route-Planning) | « Meilleurs arrêts » le long de votre route, diffusion des résultats partiels |
| [Recharge VE](User-fr-EV-Charging) | Trouver des bornes, filtrer par connecteur (CCS / Type 2) et puissance |
| [Consommation et OBD2](User-fr-Consumption-And-OBD2) | L'onglet Carburant, pleins + OCR, le tableau de bord Carbone, le carnet de trajets, l'éco-coaching, enregistrement OBD2 et GPS seul |
| [Historique des prix et prédictions](User-fr-Price-History-And-Predictions) | Graphiques sur 30 jours, recommandations « meilleur moment pour faire le plein » |
| [Confidentialité, profils et synchronisation](User-fr-Privacy-Profiles-Sync) | Profils, préréglages Basique/Moyen/Complet, le Tableau de bord Confidentialité, TankSync (opt-in), droits RGPD : tout exporter et tout supprimer depuis l'app |
| [Dépannage et FAQ](User-fr-Troubleshooting-FAQ) | Pas de prix affichés ? Erreur de clé API ? OBD2 qui refuse de se connecter ? |

---

## Les 17 pays pris en charge

🇩🇪 Allemagne · 🇫🇷 France · 🇦🇹 Autriche · 🇪🇸 Espagne · 🇮🇹 Italie · 🇩🇰 Danemark · 🇵🇹 Portugal · 🇱🇺 Luxembourg · 🇸🇮 Slovénie · 🇬🇧 Royaume-Uni · 🇦🇷 Argentine · 🇦🇺 Australie · 🇲🇽 Mexique · 🇰🇷 Corée du Sud · 🇨🇱 Chili · 🇬🇷 Grèce · 🇷🇴 Roumanie

Les prix sont récupérés depuis la source officielle d'open-data du gouvernement de chaque pays. L'Allemagne nécessite une clé API gratuite (auprès de [tankerkoenig.de](https://creativecommons.tankerkoenig.de/)) ; les autres fonctionnent immédiatement.

L'application est également traduite en **23 langues** — bg, cs, da, de, el, en, es, et, fi, fr, hr, hu, it, lt, lv, nb, nl, pl, pt, ro, sk, sl, sv — et sélectionne automatiquement la bonne d'après votre locale système.

---

## Première utilisation ? Commencez ici

1. Installez l'application depuis le Play Store ou un APK direct — sans compte, sans e-mail.
2. Acceptez le consentement de confidentialité (affiché au premier lancement).
3. Choisissez votre pays (détecté automatiquement d'après la langue du téléphone).
4. Saisissez la clé gratuite pour l'Allemagne si c'est votre pays (tous les autres fonctionnent immédiatement).
5. Touchez le grand bouton **Recherche** au centre de la barre du bas pour trouver la station la moins chère près de vous.
6. *(Optionnel, mais c'est là que les économies se cumulent vraiment)* — passez en **Moyen** ou **Complet** dans Paramètres → Mode d'utilisation et commencez à enregistrer vos pleins et vos trajets. Un adaptateur OBD2 n'est nécessaire qu'en Complet ; le mode Moyen enregistre les trajets avec le seul GPS du téléphone.

Continuez avec [Premiers pas →](User-fr-Getting-Started)

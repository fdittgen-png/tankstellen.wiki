# Tankstellen — Guide utilisateur (Français)

> *Payez moins le litre. Brûlez-en moins au kilomètre. Voyez exactement ce que vous avez dépensé.*

Tankstellen est une application gratuite et open-source pour **réduire le coût d'usage de votre voiture**. Elle agit sur trois fronts :

1. **Payer moins à la pompe** — comparaison des prix carburants en temps réel sur **17 pays**, planification d'itinéraire avec « meilleurs arrêts », alertes de prix et historique sur 30 jours.
2. **Brûler moins au volant** — enregistrez vos trajets avec le simple GPS du téléphone (aucun matériel requis) ou branchez n'importe quel adaptateur OBD-II compatible ELM327 pour un coaching en direct, des scores par trajet et la mise en évidence des moments qui ont gaspillé du carburant.
3. **Voir ce que vous avez réellement dépensé** — journal des pleins (saisie manuelle, OCR ticket, OCR afficheur de pompe, ou import automatique à la déconnexion OBD-II), historique complet des trajets avec coût par trajet, tableau de bord CO₂, projections de budget carburant.

Pas de publicité. Pas de pistage. Pas de Google Play Services. Pas de Firebase. Vos données restent sur votre téléphone tant que vous n'activez pas explicitement la synchronisation dans le cloud.

<a href="https://play.google.com/store/apps/details?id=de.tankstellen.fuelprices">
  <img alt="Disponible sur Google Play" src="https://play.google.com/intl/en_us/badges/static/images/badges/en_badge_web_generic.png" height="80"/>
</a>

---

## Contenu de ce guide utilisateur

| Page | Ce que vous y apprendrez |
|---|---|
| [Premiers pas](User-fr-Getting-Started) | Installer l'app, choisir votre pays, configurer au premier lancement |
| [Trouver des stations](User-fr-Finding-Stations) | Le FAB de recherche central, la carte, les filtres, le widget d'écran d'accueil |
| [Favoris et alertes](User-fr-Favorites-And-Alerts) | Sauvegarder des stations, définir des seuils de prix, mise en page paysage en double volet |
| [Planification d'itinéraire](User-fr-Route-Planning) | « Meilleurs arrêts » le long de votre route, diffusion des résultats partiels |
| [Recharge VE](User-fr-EV-Charging) | Trouver des bornes de recharge, filtrer par connecteur et puissance |
| [Consommation et OBD2](User-fr-Consumption-And-OBD2) | Trajets GPS seul, enregistrement OBD2, overlay PiP, enregistrement automatique, overlay d'approche |
| [Historique des prix et prédictions](User-fr-Price-History-And-Predictions) | Graphiques sur 30 jours, recommandations « meilleur moment pour faire le plein » |
| [Confidentialité, profils et synchronisation](User-fr-Privacy-Profiles-Sync) | Multi-profils, consentement RGPD, TankSync (opt-in), export des données |
| [Dépannage et FAQ](User-fr-Troubleshooting-FAQ) | Pas de prix affichés ? Erreur de clé API ? OBD2 qui refuse de se connecter ? |

---

## Les 17 pays pris en charge

🇩🇪 Allemagne · 🇫🇷 France · 🇦🇹 Autriche · 🇪🇸 Espagne · 🇮🇹 Italie · 🇩🇰 Danemark · 🇵🇹 Portugal · 🇱🇺 Luxembourg · 🇸🇮 Slovénie · 🇬🇧 Royaume-Uni · 🇦🇷 Argentine · 🇦🇺 Australie · 🇲🇽 Mexique · 🇰🇷 Corée du Sud · 🇨🇱 Chili · 🇬🇷 Grèce · 🇷🇴 Roumanie

Les prix sont récupérés depuis la source officielle d'open-data du gouvernement de chaque pays. L'Allemagne nécessite une clé API gratuite (auprès de [tankerkoenig.de](https://creativecommons.tankerkoenig.de/)) ; les autres fonctionnent immédiatement.

L'application est également traduite en **23 langues** — bg, cs, da, de, el, en, es, et, fi, fr, hr, hu, it, lt, lv, nb, nl, pl, pt, ro, sk, sl, sv — et sélectionne automatiquement la bonne d'après votre locale système.

---

## Première utilisation ? Commencez ici

1. Installez l'application depuis le Play Store ou un APK direct.
2. Acceptez le consentement RGPD / confidentialité (affiché au premier lancement).
3. Choisissez votre pays (détecté automatiquement à partir de la locale système).
4. Saisissez les clés API nécessaires (Allemagne).
5. Touchez le **FAB de recherche central** dans la barre du bas pour trouver la station la moins chère près de vous.
6. *(Optionnel, mais c'est là que les économies se cumulent vraiment)* — ouvrez l'onglet **Consommation** et commencez à enregistrer des trajets. Vous n'avez besoin d'un adaptateur OBD2 que sur le profil Complet ; le profil Moyen enregistre les trajets avec le seul GPS du téléphone.

Continuez avec [Premiers pas →](User-fr-Getting-Started)

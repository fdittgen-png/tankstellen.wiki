# Primeros pasos

## 1. Instalar

Instala Tankstellen desde la [Google Play Store](https://play.google.com/store/apps/) o descarga un APK de publicación desde [GitHub Releases](https://github.com/fdittgen-png/tankstellen/releases).

**Android mínimo:** 7.0 (API 24). **Objetivo:** Android 15.

La versión iOS está planificada pero aún no está disponible.

## 2. Primer arranque — consentimiento

En el primer arranque verás una pantalla de consentimiento:

- **Permiso de ubicación** — necesario para localizar estaciones cerca de ti. Elige *Mientras se usa la app*. Puedes usar un código postal si prefieres no compartir nunca tu GPS.
- **Notificaciones** — solo necesarias si quieres alertas de precio.
- **Diagnóstico** — opcional. No se envía nada salvo que pulses explícitamente *Informar de un problema*.

Si rechazas la ubicación, aún podrás buscar por código postal o seleccionando una ciudad en el mapa.

## 3. Elige tu país

La app detecta automáticamente tu país desde el idioma del sistema. Si la detección es incorrecta, ve a **Ajustes → País** y elige el correcto. La lista solo muestra países con una API de precios funcional.

Cambiar de país borra los datos de estaciones en caché para obtener resultados frescos del nuevo país.

## 4. Claves API (solo Alemania)

La mayoría de los países funcionan sin configuración. **Alemania** requiere una clave API gratuita porque el servicio Tankerkoenig tiene límite de peticiones por usuario.

- Abre [creativecommons.tankerkoenig.de](https://creativecommons.tankerkoenig.de/)
- Pulsa *Get an API key* y rellena el (corto) formulario
- Copia la clave — tiene el aspecto de `00000000-0000-0000-0000-000000000002`
- En la app: **Ajustes → Claves API → Alemania** → pegar → *Guardar*

La clave se almacena en el Android Keystore (cifrado respaldado por hardware) y nunca se envía a ningún sitio salvo a la API de Tankerkoenig.

## 5. Tu primera búsqueda

Abre la pestaña **Búsqueda**. Tienes tres modos:

- **Cercanas** — usa el GPS, muestra estaciones dentro del radio elegido
- **Por código postal** — escribe un código postal, elige tipo de combustible y fija el radio
- **Por ciudad** — escribe el nombre de una ciudad y elige una sugerencia

Pulsa *Buscar*. Obtendrás una lista de estaciones ordenadas por precio (más baratas primero). Pulsa cualquier estación para ver detalles, horario, pagos aceptados y obtener direcciones.

## 6. Personaliza la pantalla de inicio

Ve a **Ajustes → Pantalla de inicio**. Puedes elegir qué se abre al pulsar el icono de la app:

- **Más barata cercana** (por defecto) — búsqueda instantánea con tus últimos criterios
- **Estación más cercana** — un único resultado, ruta más rápida
- **Favoritos** — directo a tus estaciones guardadas
- **Mapa** — mapa completo con marcadores agrupados

## 7. Unidades

En **Ajustes → Unidades** puedes elegir cómo se muestran las distancias, volúmenes y precios. Los valores por defecto dependen del país: métrico (km, L, €/L) en Europa continental; imperial (mi, gal) donde corresponde.

---

**Siguiente:** [Buscar estaciones →](User-es-Finding-Stations)

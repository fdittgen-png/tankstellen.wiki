# Primeros pasos

## 1. Instalación

### Google Play (Android)

Instala Sparkilo desde la **[Google Play Store](https://play.google.com/store/apps/details?id=de.tankstellen.fuelprices)** — la versión de producción pública.

> **¿Vienes de la beta?** Si te uniste al programa Open Testing (beta), Google Play te sigue sirviendo compilaciones beta — la ficha muestra el nombre de la app con una etiqueta *(beta)* y una nota de "Eres un tester de la versión beta". Para cambiar a la versión de **producción pública**:
>
> 1. Abre la [ficha de Play](https://play.google.com/store/apps/details?id=de.tankstellen.fuelprices) → en **"Eres un tester de la versión beta"**, pulsa **Salir del programa**.
> 2. **Desinstala** la compilación beta y luego vuelve a instalarla desde Play.
>
> **¿Quieres las novedades primero?** Quédate en el programa beta — las nuevas compilaciones llegan al **canal beta antes que a producción**, así que los testers reciben cada actualización antes.

### F-Droid (Android, sin Google)

Sparkilo también ofrece una compilación totalmente **sin GMS** a través de su propio repositorio F-Droid (mapas de OpenStreetMap, sin servicios de Google, sin rastreo). En la app F-Droid abre **Ajustes → Repositorios → +** y añade:

```
https://fdittgen-png.github.io/tankstellen/fdroid/repo
```

Luego busca **Sparkilo** e instálala. (Si ya tienes instalada la compilación de Play, desinstálala primero — la compilación de F-Droid está firmada con una clave distinta, por lo que no puede actualizar sobre la versión de Play.)

### Otras formas de obtenerla

- **APK** — descarga un APK de versión desde las [GitHub Releases](https://github.com/fdittgen-png/tankstellen/releases).
- **iPhone** — la compilación para iOS está en **beta de TestFlight**; solicita una invitación en [GitHub Issues](https://github.com/fdittgen-png/tankstellen/issues) hasta que la ficha de la App Store esté publicada.

Sin cuenta, sin registro, sin correo — la app funciona plenamente en cuanto se instala.

**Mínimo Android:** 7.0 (API 24). **Objetivo:** Android 15.
**Mínimo iOS:** 15.5. **Objetivo:** iOS 18.

## 2. Primer arranque — consentimiento RGPD

En el primerísimo arranque la app muestra una **pantalla de consentimiento RGPD** dedicada antes que cualquier otra interfaz. Explica cada permiso y solo continúa cuando pulsas **Aceptar**.

- **Permiso de ubicación** — necesario para encontrar estaciones cercanas. Elige *Mientras se usa la app*. Si prefieres no compartir el GPS nunca, puedes usar el código postal.
- **Notificaciones** — solo si quieres recibir alertas de precio.
- **Diagnóstico** — opcional y **desactivado por defecto**. Los informes de fallos solo van a Sentry si activas *Informe de errores*; si no, no se envía nada, y siempre puedes *guardar* el registro de errores tú mismo y adjuntarlo a una issue de GitHub.

La app también muestra su propia explicación breve **antes** del aviso del sistema para cámara, Bluetooth y notificaciones, para que sepas por qué se pide cada permiso. Cada consentimiento aparece después en **Ajustes → Privacidad y datos**, donde puedes retirarlo en cualquier momento. Política completa: [Política de privacidad v3, 29 de agosto de 2026](https://fdittgen-png.github.io/tankstellen/privacy-policy/es/).

Si rechazas la ubicación, sigues pudiendo buscar por código postal o eligiendo una ciudad en el mapa.

## 3. Elige país e idioma

La app detecta ambos automáticamente desde el idioma del sistema. Si la detección falla:

- **Ajustes → País** — elige entre los 17 países soportados.
- **Ajustes → Idioma** — elige entre 23 idiomas traducidos (bg, cs, da, de, el, en, es, et, fi, fr, hr, hu, it, lt, lv, nb, nl, pl, pt, ro, sk, sl, sv). Toda la interfaz se refresca al instante.

Cambiar de país borra la caché de estaciones para que recibas resultados frescos del nuevo país.

## 4. Elige un perfil (Básico / Medio / Completo)

En **Ajustes → Perfil** elige uno de los tres preajustes — agrupan funciones para que no tengas que activar interruptores uno a uno:

- **Básico** — búsqueda de precios, favoritos, alertas, planificación de ruta y carga eléctrica. Sin seguimiento de consumo.
- **Medio** — Básico más la pestaña **Consumo**. Repostajes manuales *y* registro de trayectos solo con GPS (sin hardware OBD2). El L/100 km estimado converge tras 3–8 repostajes mediante la matriz de calibración por vehículo.
- **Completo** — Medio más registro de trayectos OBD2 (adaptador requerido), grabación automática, gamificación, tarjetas de fidelidad y los eco-coaches háptico y de planeo.

Puedes cambiar de perfil cuando quieras, o activar funciones sueltas en **Ajustes → Funciones** para una mezcla Personalizada.

## 5. Claves API (solo Alemania)

La mayoría de países funcionan sin configuración. **Alemania** requiere una clave API gratuita porque el servicio Tankerkoenig limita la frecuencia por usuario.

- Abre [creativecommons.tankerkoenig.de](https://creativecommons.tankerkoenig.de/)
- Pulsa *Get an API key* y rellena el (breve) formulario
- Copia la clave — tiene el aspecto `00000000-0000-0000-0000-000000000002`
- En la app: **Ajustes → Claves API → Alemania** → pega → *Guardar*

La clave se guarda en el Android Keystore (cifrado respaldado por hardware) en Android, o en el iOS Keychain en iPhone, y nunca se envía a ningún sitio salvo a la API de Tankerkoenig.

## 6. Tu primera búsqueda

Pulsa el **FAB central** en la barra de navegación inferior — es el único botón de búsqueda en todas las pestañas y sabe qué hacer según dónde estés:

- En la pestaña **Resultados de búsqueda** o **Mapa** → abre la hoja de **Criterios** para escoger tipo de combustible, radio y ubicación de origen.
- Dentro de la hoja de **Criterios** → un segundo toque **lanza** la búsqueda.
- En cualquier otra pestaña → salta a la rama de Búsqueda.

Obtienes una lista de estaciones ordenadas por precio (más barata primero). Pulsa una estación para ver detalles, horario, métodos de pago aceptados y direcciones. Consulta [Buscar estaciones](User-es-Finding-Stations) para todos los detalles.

## 7. Personaliza la pantalla de inicio

Ve a **Ajustes → Pantalla de inicio**. Puedes elegir qué se abre cuando pulsas el icono de la app:

- **Más barata cerca** (por defecto) — búsqueda inmediata con tus últimos criterios
- **Estación más cercana** — un único resultado, ruta más rápida
- **Favoritos** — directo a tus estaciones guardadas
- **Mapa** — mapa completo con marcadores de clúster

## 8. Unidades

En **Ajustes → Unidades** puedes elegir cómo se muestran las distancias, volúmenes y precios. Los valores por defecto son por país: métrico (km, L, €/L) en Europa continental; tipo imperial (mi para señales de distancia en el Reino Unido, c/L para AU, etc.) donde corresponda. La unidad de consumo (L/100 km, km/L, mpg) es un ajuste propio en **Unidades y visualización**.

## 9. Los ajustes de un vistazo

Los ajustes son un **árbol de dos niveles**: una raíz de tarjetas por tema — **Perfiles y región · Vehículos y OBD2 · Conducción y consumo · Precios y alertas · Unidades y visualización · Funciones y modo de uso · Fuentes de datos y ubicación · Sincronización y cuenta · Privacidad y datos · Copia de seguridad y restauración · Avanzado y desarrollador · Acerca de** — y una pantalla por tema. Un **campo de búsqueda** arriba filtra las tarjetas por palabra clave (prueba «radio», «OBD2», «tema»). Cada parámetro tiene exactamente **un solo lugar**, y cada tarjeta lleva una etiqueta de alcance — *este perfil*, *todos los perfiles* o *este vehículo* — para saber a qué afecta un cambio.

Dos ajustes que conviene conocer desde el primer día: **Unidades y visualización → Unidad de consumo** (automática por país — mpg en Reino Unido/EE. UU., L/100 km en el resto — o tu elección: L/100 km, km/L, mpg) y **Conducción y consumo → Ventana de consumo en directo** (la cifra «Últimos 5 s» de la pantalla de grabación; 3, 5, 10 o 30 s).
---

**Siguiente:** [Buscar estaciones →](User-es-Finding-Stations)

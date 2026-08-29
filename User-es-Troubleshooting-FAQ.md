# Solución de problemas y FAQ

## "No se han encontrado precios"

1. **Comprueba tu país.** Ajustes → País. Un perfil guardado para Alemania llamará a la API alemana; si viajas a Francia, cambia de país. La app soporta 17 países — asegúrate de haber elegido el correcto.
2. **Comprueba la conectividad.** Sin conexión → sin precios en vivo. La app recurre a los últimos precios conocidos en caché (marcados como obsoletos en rojo).
3. **Caída de la API del país.** Las APIs gubernamentales caen a veces. Vuelve a intentarlo en unos minutos. Revisa [downdetector](https://downdetector.com) o la página de [GitHub Issues](https://github.com/fdittgen-png/tankstellen/issues).
4. **Caché obsoleta.** Tira para refrescar o pulsa el botón de refresco. La app reintenta la API.

## No encuentro el botón de búsqueda

La app tiene un único **FAB central** en la barra de navegación inferior — es el único disparador de búsqueda en todas las pestañas.

- En cualquier pestaña → pulsa para saltar a la rama de Búsqueda.
- En la vista de Resultados o Mapa → abre la hoja de **Criterios** (combustible, radio, origen).
- Dentro de la hoja de Criterios → un segundo toque **lanza** la búsqueda.

Los antiguos botones "Buscar cerca" y "Buscar a lo largo de la ruta" dentro de la lista de resultados se han quitado. Si el FAB se ve atenuado, suele significar que estás en modo ruta sin haber rellenado un destino.

## Alemania: "Falta clave API" o "Clave API no válida"

- Necesitas una clave API **gratuita** de [creativecommons.tankerkoenig.de](https://creativecommons.tankerkoenig.de/).
- El formato de la clave es un UUID: `00000000-0000-0000-0000-000000000002`.
- Pégala en **Ajustes → Claves API → Alemania**.
- Si sigue fallando, puede que la clave esté limitada por uso intensivo. El servicio limita la frecuencia por clave — no compartas claves públicamente.

## La ubicación es "desconocida" o el GPS no fija nunca

- Abre Ajustes de Android → Ubicación → actívala. Da a la app permiso **Mientras se usa**.
- ¿Dentro de un edificio? El GPS no fija en interiores. Sal a la calle o usa la búsqueda por código postal.
- Si la app dice *"Solo ubicación aproximada"* — activa la ubicación precisa en los ajustes del sistema.

## El routing es lento o falla

- El servicio de routing (OSRM) es público y a veces lento.
- Una ruta de varios países puede emitir **resultados parciales** — el banner de arriba te dice qué países siguen respondiendo. Puedes pulsar un resultado en cuanto aparezca.
- Reintenta. La app cachea la polilínea, así que el segundo intento suele ser instantáneo.
- Si ves timeouts consistentemente, abre una issue indicando el origen y destino que usaste.

## El adaptador OBD2 no conecta

**No se encuentra nada durante el escaneo:**

- El contacto del coche debe estar en **on** (accesorio o marcha, no apagado). El motor en marcha está bien.
- El LED del adaptador debe estar encendido y fijo (azul en la mayoría). Si parpadea o está apagado, vuelve a encajarlo.
- El Bluetooth debe estar activo en el móvil.
- Android 12+: ¿concediste **Bluetooth Scan** y **Bluetooth Connect**? Abre Ajustes de Android → Aplicaciones → Tankstellen → Permisos.
- Android 11 o anterior: la app necesita el permiso **Ubicación** para enumerar dispositivos BLE (una particularidad del sistema operativo — la app nunca registra tu ubicación para esto).

**El adaptador es visible pero la conexión falla:**

- Error *"Sin respuesta"* — clon barato. Espera 30 s y reintenta. Intenta arrancar del todo el motor brevemente.
- Error *"Fallo de init de protocolo"* — chip ELM327 falsificado. Prueba otro modelo de adaptador; vLinker FS es una opción barata fiable.
- Error *"Permiso denegado"* — vuelve a conceder en los ajustes del sistema; algunos Android olvidan los permisos Bluetooth tras reiniciar.

**Conecta pero el cuentakilómetros marca 0 o un valor incorrecto:**

- Es posible que tu coche no exponga el PID A6. La app reintenta con el PID 31 y con el Mode 22 del fabricante (basado en VIN).
- Algunos coches europeos antiguos (anteriores a 2008) no exponen el cuentakilómetros por OBD2. Tendrás que teclearlo.

## La grabación automática no se ha disparado

La grabación automática requiere:

1. **Adaptador emparejado a un vehículo** — el primer emparejamiento manual crea la asociación.
2. **Grabación automática activada** en Ajustes → OBD2 → Grabación automática.
3. **Bluetooth del móvil activo**, con la optimización de batería del sistema sin matar la app.

> **iOS:** la activación en segundo plano a nivel del sistema operativo necesaria para "auto-conectar cuando el adaptador se enciende" está aún en curso (#1542). Hasta entonces, los usuarios de iOS inician los trayectos manualmente desde la pestaña Trayectos. Android gestiona el flujo manos libres completo a día de hoy.

## La superposición PiP no muestra la disposición de precio

La superposición de aproximación solo se dispara mientras se está **grabando un trayecto** *y* estás dentro de `profile.approachRadiusKm` (1 km por defecto) de una estación. Si quieres verificar que la interfaz cambia correctamente sin conducir, abre **Ajustes → Panel de privacidad → Probar superposición de aproximación** — el botón emite un estado sintético "dentro del radio" durante 30 s. Consulta [Consumo y OBD2 → Superposición de aproximación](User-es-Consumption-And-OBD2#superposición-de-aproximación) para la configuración completa.

## Las notificaciones de alerta de precio no se disparan

- ¿Notificaciones del sistema activadas? Ajustes de Android → Aplicaciones → Tankstellen → Notificaciones → **Permitir**.
- ¿Móvil en ultra-ahorro de batería? Los ahorradores agresivos de Android matan WorkManager. Pon la app en lista blanca: Ajustes → Batería → *Sin restricciones*.
- El móvil estaba sin conexión a la hora de la comprobación. La comprobación se ejecuta en la siguiente ventana de red.
- El precio aún no ha bajado por debajo del umbral.

## El widget de pantalla de inicio no se actualiza

- Android limita las actualizaciones de widget a una cada ~30 min como mínimo. Es una política del sistema.
- El widget usa la misma caché que la app. Pulsa el **icono de refresco del propio widget** — vuelve a obtener precios en segundo plano sin abrir la app.
- Pulsar el widget abre la estación correcta tanto si la app estaba cerrada en frío como si seguía caliente en memoria; si no es así, abre una issue indicando modelo de móvil y versión de Android.

## Favoritos EV y alertas se solapan en horizontal

En móviles en horizontal y en tabletas (anchura ≥ 600 dp), la pantalla de Favoritos muestra la lista de favoritos y la de alertas **lado a lado** con un divisor vertical. No hay selector de pestañas en esa disposición porque ambos paneles son visibles a la vez. Vuelve a vertical si prefieres el selector de pestañas.

## "Guardar registro de errores" no escribe el archivo

- El botón está en **Ajustes → Panel de privacidad** (antes decía "Copiar" — ahora es "Guardar" y realmente escribe en Descargas).
- Comprueba que hayas concedido el permiso de acceso a archivos en el primer guardado.
- Si el guardado falla, la app recurre a copiar el registro al portapapeles para que la acción nunca quede en silencio sin hacer nada.

## La app se cierra al arrancar

- Prueba **Ajustes → Borrar caché** (mediante los ajustes del sistema Android).
- Si el cierre persiste, abre una issue indicando: versión de Android, modelo de móvil, versión de la app (en Ajustes → Acerca de) y el último informe de fallo (la app ofrece **Guardar** al siguiente arranque — el archivo está en Descargas).

## ¿Cómo hago copia de seguridad de mis datos?

**Ajustes → Panel de privacidad → Exportar todos mis datos** → un único ZIP (un JSON por categoría, más un GPX por viaje) escrito en la carpeta pública **Descargas**. Guárdalo en lugar seguro. Al reinstalar, usa *Importar* en la misma pantalla.

Los usuarios de TankSync no necesitan hacer esto — los datos viven en tu instancia Supabase. Ten en cuenta que los trayectos solo se sincronizan si también has activado **Sincronizar trayectos** en los ajustes de TankSync (es opt-in).

## El mapa muestra teselas grises / en blanco

- Ocurre puntualmente en conexiones débiles.
- Desliza hacia abajo para refrescar el mapa.
- Si persiste tras cerrar y reabrir la app, puede que los servidores de teselas de OpenStreetMap estén limitando la frecuencia; inténtalo unos minutos después.

## ¿Cómo ejerzo mis derechos RGPD / elimino todo?

Todo se hace dentro de la app — sin necesidad de contactar con soporte. El punto de partida es **Ajustes → Panel de privacidad**:

- **Ver** cada categoría que la app guarda (y cada fila del servidor si TankSync está conectado).
- **Exportar todos mis datos** → un único ZIP con cada categoría (favoritos, alertas, perfiles, itinerarios, histórico de precios, vehículos, repostajes, viajes + GPX, líneas base, recordatorios de mantenimiento, registros de carga, registro de consentimientos) más cada tabla del servidor.
- **Eliminar todos los datos** → borra **todo** en el dispositivo — incluidos viajes, líneas base, cachés, trazas de error, claves API y tokens — y devuelve la app al estado del primer arranque. Irreversible.
- Si usas TankSync, elimina **primero** el lado del servidor: **TankSync → Transparencia de datos → Eliminar cuenta** borra cada fila que te pertenece en una sola transacción — incluida la propia cuenta y cualquier correo vinculado — y te avisa si alguna tabla no pudo borrarse. **Olvidar todos los trayectos sincronizados** limpia solo las filas de viajes.
- **Retirar un consentimiento** en cualquier momento en **Ajustes → Privacidad y datos** — la app detiene ese tratamiento de inmediato.

Todos los detalles, incluido el derecho a reclamar ante una autoridad de control: [Privacidad, perfiles y sincronización → Tus derechos bajo el RGPD](User-es-Privacy-Profiles-Sync#tus-derechos-bajo-el-rgpd) y la [Política de privacidad v3, 29 de agosto de 2026](https://fdittgen-png.github.io/tankstellen/privacy-policy/es/).

## ¿Puedo usar la app sin conexión?

Parcialmente. Los favoritos funcionan sin conexión (se muestran los últimos precios conocidos). Las búsquedas requieren una llamada de red — no puedes descubrir estaciones nuevas sin ella. Los mapas cachean las teselas que has visto recientemente, así que las zonas que ya hayas visitado cargan.

---

## Más ayuda

- **Reportar un bug:** [github.com/fdittgen-png/tankstellen/issues](https://github.com/fdittgen-png/tankstellen/issues) — usa la plantilla Bug Report. Adjunta el registro de errores guardado desde el Panel de privacidad.
- **Solicitar una función:** plantilla Feature Request, o discútelo antes en [Discussions](https://github.com/fdittgen-png/tankstellen/discussions).
- **Preguntas de privacidad:** consulta la [Política de privacidad v3, 29 de agosto de 2026](https://fdittgen-png.github.io/tankstellen/privacy-policy/es/) o escribe al desarrollador a fdittgen@gmail.com.

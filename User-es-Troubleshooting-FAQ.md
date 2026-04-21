# Solución de problemas y FAQ

## «No se encontraron precios»

1. **Comprueba tu país.** Ajustes → País. Un perfil guardado para Alemania llamará a la API alemana; si viajas a Francia, cambia de país.
2. **Comprueba la conexión.** Sin conexión → no hay precios en vivo. La app recurre a los últimos precios conocidos en caché (marcados como obsoletos en rojo).
3. **Caída de la API del país.** Las APIs gubernamentales se caen a veces. Inténtalo de nuevo en unos minutos. Revisa [downdetector](https://downdetector.com) o la página de [GitHub Issues](https://github.com/fdittgen-png/tankstellen/issues).
4. **Caché obsoleta.** Tira hacia abajo para refrescar o pulsa el botón de actualizar. La app reintenta la API.

## Alemania: «Falta la clave API» o «Clave API inválida»

- Necesitas una clave API **gratuita** de [creativecommons.tankerkoenig.de](https://creativecommons.tankerkoenig.de/).
- El formato de la clave es un UUID: `00000000-0000-0000-0000-000000000002`.
- Pégala en **Ajustes → Claves API → Alemania**.
- Si sigue fallando, la clave puede haber sido limitada por uso intensivo. El servicio limita peticiones por clave — no compartas claves públicamente.

## La ubicación es «desconocida» o el GPS no fija nunca

- Abre Ajustes de Android → Ubicación → actívala. Concede a la app el permiso **Mientras se usa**.
- ¿En interior? El GPS no puede fijar en interior. Sal fuera o usa la búsqueda por código postal.
- Si la app dice *«Solo ubicación aproximada»* — activa la ubicación precisa en los ajustes del sistema.

## El enrutamiento es lento o falla

- El servicio de enrutamiento (OSRM) es público y a veces lento.
- Reintenta. La app cachea la polilínea, así que el segundo intento suele ser instantáneo.
- Si ves timeouts de forma persistente, abre una incidencia indicando el origen/destino usado.

## El adaptador OBD2 no conecta

**No se detecta nada durante el escaneo:**

- El contacto del coche debe estar **encendido** (accesorio o run, no off). El motor en marcha está bien.
- El LED del adaptador debe estar encendido y fijo (azul en la mayoría de modelos). Si parpadea o está apagado, vuelve a enchufarlo.
- El Bluetooth debe estar activado en el teléfono.
- Android 12+: ¿has concedido **Bluetooth Scan** y **Bluetooth Connect**? Abre Ajustes de Android → Aplicaciones → Tankstellen → Permisos.
- Android 11 o inferior: la app necesita el permiso de **Ubicación** para enumerar dispositivos BLE (una peculiaridad del sistema operativo — la app nunca registra tu ubicación para esto).

**El adaptador es visible pero la conexión falla:**

- Error *«No responde»* — clon barato. Espera 30 s y reintenta. Intenta arrancar brevemente el motor.
- Error *«Fallo de inicialización de protocolo»* — chip ELM327 falsificado. Prueba otro modelo de adaptador; vLinker FS es una opción barata y fiable.
- Error *«Permiso denegado»* — vuelve a concederlo en los ajustes del sistema; algunos Android olvidan los permisos de Bluetooth tras reiniciar.

**Conecta pero el cuentakilómetros marca 0 o un valor incorrecto:**

- Es posible que tu coche no exponga el PID A6. La app reintenta con el PID 31 y el Modo 22 del fabricante (basado en VIN).
- Algunos coches europeos más antiguos (anteriores a 2008) no exponen el cuentakilómetros por OBD2 en absoluto. Tendrás que teclearlo.

## Las notificaciones no llegan para las alertas de precio

- ¿Notificaciones del sistema activadas? Ajustes de Android → Aplicaciones → Tankstellen → Notificaciones → **Permitir**.
- ¿Teléfono en ahorro de batería ultra? Los ahorradores agresivos de Android matan WorkManager. Añade la app a la lista blanca: Ajustes → Batería → *no restringida*.
- El teléfono estaba sin conexión a la hora de la comprobación programada. La comprobación se ejecuta en la próxima ventana de red.
- El precio aún no ha bajado realmente del umbral.

## El widget de pantalla de inicio no se actualiza

- Android limita las actualizaciones del widget a una vez cada 30 min como mínimo. Es una política del sistema.
- El widget usa la misma caché que la app. Abre la app y tira para refrescar para forzar una actualización.

## La app se cierra al abrirla

- Prueba **Ajustes → Borrar caché** (vía los ajustes del sistema de Android).
- Si el fallo persiste, abre una incidencia con: versión de Android, modelo de teléfono, versión de la app (desde Ajustes → Acerca de) y el último informe de fallo (la app ofrece **Informar** en el siguiente arranque).

## ¿Cómo hago copia de seguridad de mis datos?

**Ajustes → Datos → Exportar todos los datos** → archivo JSON. Guárdalo en un lugar seguro. Al reinstalar, *Importar* en la misma pantalla.

Los usuarios de TankSync no necesitan hacer esto — los datos viven en tu instancia de Supabase.

## El mapa muestra teselas grises / en blanco

- Ocurre de forma esporádica con conexiones débiles.
- Desliza hacia abajo para refrescar el mapa.
- Si persiste después de cerrar y reabrir la app, es posible que los servidores de teselas de OpenStreetMap estén limitando peticiones; inténtalo unos minutos más tarde.

## ¿Cómo borro todos mis datos?

**Ajustes → Datos → Restablecer app**. Borra todas las cajas Hive locales y limpia el almacenamiento seguro. Irreversible. Si usas TankSync, borra primero tu cuenta del servidor: **Ajustes → TankSync → Eliminar cuenta**.

## ¿Puedo usar la app sin conexión?

Parcialmente. Los favoritos funcionan sin conexión (se muestran los últimos precios conocidos). Las búsquedas requieren una llamada de red — no puedes descubrir nuevas estaciones sin ella. Los mapas cachean las teselas que has visto recientemente, así que las zonas que ya hayas visitado se cargan.

---

## Más ayuda

- **Reportar un bug:** [github.com/fdittgen-png/tankstellen/issues](https://github.com/fdittgen-png/tankstellen/issues) — usa la plantilla Bug Report.
- **Solicitar una función:** plantilla Feature Request, o discútelo primero en [Discussions](https://github.com/fdittgen-png/tankstellen/discussions).
- **Preguntas de privacidad:** consulta [PRIVACY.md](https://github.com/fdittgen-png/tankstellen/blob/master/PRIVACY.md).

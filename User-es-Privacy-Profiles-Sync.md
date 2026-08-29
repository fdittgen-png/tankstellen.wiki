# Privacidad, perfiles y sincronización

## Privacidad por defecto

Sparkilo pone la privacidad primero y está construida **local-first**. En concreto:

- **Sin Google Play Services.** Sin Firebase. Sin Google Analytics. Sin identificadores publicitarios.
- **Sin SDKs de rastreo de terceros.** Revisa `pubspec.yaml` en el código fuente — cero dependencias de analítica.
- **Sin cuenta obligatoria.** La app funciona del todo sin registro.
- **Local-first.** Todo lo que la app sabe de ti vive en tu móvil. Solo sale lo que una búsqueda o un mapa necesitan, más lo que actives explícitamente:
  - **La búsqueda** envía tus coordenadas de búsqueda (o la región) a la fuente oficial de precios del país en el que estás — nunca tu identidad. No se guardan en ningún servidor operado por el desarrollador.
  - **El mapa** carga sus teselas a través de un **proxy de teselas** operado por el desarrollador (Supabase, alojado en la UE). El proxy recibe la zona visible y tu dirección IP, obtiene las teselas de OpenStreetMap y no conserva nada más allá de los registros habituales del servidor (7 días). Desactívalo en **Ajustes → Privacidad** (la build de F-Droid nunca lo usa) y las teselas llegarán directamente de tile.openstreetmap.org.
  - **Los logotipos de marcas** van incluidos en la app. Cargarlos de internet (logo.clearbit.com, que vería tu dirección IP) está **desactivado** salvo que lo actives en **Ajustes → Privacidad**.
  - **El diagnóstico** es **opt-in**. Los informes de fallos y las trazas de rendimiento solo van a Sentry si activas el interruptor *Informe de errores*; antes se limpian de correos, coordenadas y tokens.
  - **TankSync** (sincronización en la nube) es opt-in — ver abajo.
- **Consentimiento RGPD en el primer arranque**, más una explicación en lenguaje claro **antes** del aviso del sistema para cámara, Bluetooth y notificaciones.
- **Código abierto.** Licencia MIT. Verifica cada afirmación por ti mismo — los propios tests de la app fallan si la política de privacidad y el código se desvían.

## Quién es responsable (responsable del tratamiento RGPD)

Quién es el "responsable del tratamiento" de tus datos según el RGPD depende de cómo uses TankSync:

| Modo | Responsable del tratamiento |
|---|---|
| **Sin TankSync** (por defecto) | **Solo tú.** No se guarda nada en ningún servidor operado por el desarrollador. |
| **Base de datos privada** | **Tú** — conectas tu propio proyecto Supabase; el desarrollador nunca ve esos datos. |
| **Unirse a un grupo** | **El propietario del grupo** — la persona (familia, amigos) que opera el proyecto Supabase compartido al que te unes. |
| **Sparkilo Community** | **El desarrollador, Florian DITTGEN** ([fdittgen@gmail.com](mailto:fdittgen@gmail.com)). Supabase, Inc. es el encargado del tratamiento; la base de datos está alojada en la UE (AWS eu-central-1, Fráncfort). |

La app te indica qué caso aplica antes de conectar y lo vuelve a mostrar en **Ajustes → Panel de privacidad**.

## Qué datos hay en tu móvil

Todo lo que la app utiliza se guarda localmente en bases de datos Hive cifradas (la clave vive en el Android Keystore / iOS Keychain):

| Caja | Contenido | ¿Cifrada? |
|---|---|---|
| `settings` | Configuración de la app, país, idioma, unidades | Sí (AES) |
| `profiles` | Tus perfiles de búsqueda | Sí |
| `favorites` | Estaciones guardadas + sus datos | Sí |
| `cache` | Respuestas de API en caché, itinerarios | Sí |
| `priceHistory` | Registros locales de precio de 30 días | Sí |
| `price_snapshots` | Instantáneas de precios en caché para el modo sin conexión y el widget | Sí |
| `alerts` | Tus reglas de alerta de precio | Sí |
| `service_reminders` | Tus recordatorios de mantenimiento | Sí |
| `obd2Baselines` | Líneas base de consumo por vehículo | Sí (AES) |
| `obd2TripHistory` | Registros de trayecto OBD2 + GPS (ruta, velocidad, sensores) | Sí (AES) |
| `obd2_supported_pids` | Qué datos OBD2 responde tu coche (caché del adaptador) | Sí |
| `obd2_negotiated_protocol` | El protocolo OBD2 negociado con tu adaptador | Sí |

Las claves API (Alemania, OpenChargeMap, Supabase), tu token de GitHub y la sesión de TankSync se guardan en el Android Keystore (respaldado por hardware) o en el iOS Keychain, no en Hive.

## Permisos explicados

| Permiso | Para qué | ¿Puedo denegarlo? |
|---|---|---|
| **Ubicación** (en uso) | Búsqueda cerca, inicio de ruta, registro de trayecto | Sí — usa el código postal en su lugar |
| **Ubicación** (segundo plano, "Permitir siempre") | Solo para la **grabación automática** OBD2, concedida por separado para cada vehículo, para que la ruta siga grabándose con la pantalla apagada | Sí — inicia los trayectos a mano |
| **Bluetooth Scan + Connect** | Emparejamiento del adaptador OBD2 | Sí — el OBD2 es opcional |
| **Notificaciones** | Alertas de precio | Sí — las alertas no dispararán |
| **Cámara** | OCR del panel del surtidor / del tique (en el dispositivo) | Sí — teclea manualmente |
| **Internet** | Llamadas a APIs de precios | Obligatorio |

Antes del aviso del sistema para **cámara**, **Bluetooth** y **notificaciones**, la app muestra su propia explicación breve: por qué necesita el permiso y qué pasa si lo rechazas — la decisión siempre es tuya en el diálogo del sistema. Puedes revocar cualquier permiso más tarde en los ajustes del dispositivo; la función correspondiente simplemente deja de funcionar.

## Perfiles

Un **perfil** es un paquete de preferencias: país, combustible por defecto, radio, pantalla de inicio, unidades, servicios preferidos, vehículo, radio de aproximación. Usa perfiles si cambias de contexto a menudo:

- "Casa" — Alemania, E10, 10 km de radio, favoritos como pantalla de inicio
- "Trayecto al trabajo" — Francia, Diesel, 25 km de radio, más barata como inicio
- "Vacaciones" — España, E10, inicio en mapa, filtro Apple Pay activo

Cambia de perfil desde **Ajustes → Perfiles** o mediante el chip de perfil arriba a la derecha.

Siempre tienes al menos un perfil — la app crea uno por defecto en el primer arranque.

Los perfiles también llevan las preferencias de **superposición de aproximación** (radio en km + más cercana vs. más barata en el radio). Consulta [Consumo y OBD2 → Superposición de aproximación](User-es-Consumption-And-OBD2#superposición-de-aproximación).

## Panel de privacidad

**Ajustes → Panel de privacidad** es el único sitio donde ves todo lo que la app guarda de ti — cada categoría almacenada en el dispositivo y, con TankSync conectado, cada fila de tu base de datos TankSync — y donde viven la exportación, el borrado y las superficies de diagnóstico.

### Guardar registro de errores

El botón de registro de errores se llama **Guardar** (antes decía "Copiar"). Al pulsarlo, la app escribe las trazas de error recientes — saneadas, sin correos, sin coordenadas GPS, sin claves API ni tokens — en un único archivo en tu carpeta pública **Descargas** mediante la hoja del sistema para compartir/guardar. Desde ahí puedes adjuntarlo a una issue de GitHub cuando reportes un bug. Nada se sube automáticamente.

Se usa un fallback al portapapeles en plataformas donde la operación de guardado falla, para que la acción nunca se quede en silencio sin hacer nada.

### Probar superposición de aproximación

Un botón llamado **Probar superposición de aproximación** emite un estado sintético "dentro del radio" durante **30 segundos**. Si se está grabando un trayecto (o inicias uno), la pieza PiP cambia a la disposición de precio para esa estación de prueba, te deja verificar que se renderiza y se limpia automáticamente.

Usa esto para confirmar que la superposición de aproximación funciona en tu dispositivo — sin necesidad de conducir realmente cerca de una estación real para probarla.

### Las exportaciones van a Descargas

Más allá del botón Guardar, todas las exportaciones de datos (el ZIP de exportación completa, el CSV del histórico de precios, el GPX de trayectos) escriben en la carpeta pública Descargas para que cualquier gestor de archivos pueda recogerlas. El snackbar en pantalla confirma el guardado y muestra el nombre del archivo.

## TankSync (sincronización opcional en la nube)

TankSync es un backend Supabase **opcional** que replica datos seleccionados entre tus dispositivos. Es **opt-in**. Si lo dejas desactivado, no se guarda nada en ningún servidor. Toda la interfaz está traducida a los 23 idiomas soportados.

### Tres formas de usarlo

1. **Sparkilo Community** — la base de datos compartida operada por el desarrollador (Supabase, UE / Fráncfort). Autenticación anónima: tu cuenta es un UUID aleatorio; opcionalmente puedes vincular una dirección de correo para recuperar la cuenta desde otro dispositivo. Los reportes de precio de la comunidad y las valoraciones compartidas públicamente son legibles por cualquier usuario conectado.
2. **Base de datos privada** — despliega tu propio proyecto Supabase (el esquema SQL + Edge Functions están en el repositorio). Tú eres el responsable del tratamiento y conservas la **plena propiedad de los datos**; el desarrollador nunca los ve.
3. **Unirse a un grupo** — conecta el proyecto Supabase de alguien que conoces (familia, amigos). Esa persona es la responsable de la base de datos compartida.

### Configuración

**Ajustes → TankSync → Activar**. Después:

- **Sparkilo Community:** escanea el código QR del wiki o pega la URL + clave anon manualmente.
- **Base de datos privada / grupo:** pega la URL del proyecto + clave anon.

La clave anon y tu sesión se guardan en el Android Keystore / iOS Keychain. Los endpoints HTTP sin cifrar se rechazan.

### Qué se sincroniza

- Favoritos (estaciones)
- Alertas de precio
- Estaciones ignoradas
- Valoraciones (con marca de privacidad por valoración: local / privado-sincronizado / compartido públicamente)
- Itinerarios
- Vehículos — incluido el VIN y el identificador del adaptador OBD2
- Repostajes (fecha, estación, litros, coste, odómetro) y registros de carga
- Líneas base de consumo OBD2
- **Trayectos** — viajes OBD2 + GPS **con sus muestras GPS**. **La sincronización de trayectos es opcional incluso con TankSync activado** — activa el interruptor en **Ajustes → TankSync → Sincronizar trayectos** si quieres que se repliquen. Desactivado por defecto; si lo activas más tarde, solo se sincronizan los viajes futuros hasta que pulses también **Backfill**. El servidor conserva los resúmenes de viaje hasta que los borres; las muestras GPS detalladas se purgan 90 días después del viaje.
- Reportes de precio de la comunidad y reportes de contenido que envíes (guardados bajo tu ID seudónimo)

Cada tabla está protegida por seguridad a nivel de fila: una cuenta solo puede leer o borrar sus propias filas. Las valoraciones compartidas y los reportes de precio de la comunidad son las únicas filas que ven los demás usuarios conectados.

### Resolución de conflictos

**Local siempre gana.** Si cambias un favorito en dos móviles a la vez, la última escritura en cada móvil es la canónica para ese móvil. La sincronización añade y modifica, pero nunca borra en silencio — solo tu acción explícita de borrado dispara un borrado en el servidor, y los borrados se propagan a tus otros dispositivos.

## Exportación y borrado de datos

**Ajustes → Panel de privacidad**:

- **Exportar todos mis datos** → un único ZIP con un JSON legible por máquina por categoría — favoritos, alertas, perfiles, itinerarios, histórico de precios, vehículos, repostajes, viajes con sus muestras GPS más un GPX por viaje, líneas base, recordatorios de mantenimiento, registros de carga y tu registro de consentimientos — más una exportación JSON de cada tabla del servidor si TankSync está conectado. Guardado en Descargas.
- **Exportar histórico de precios** → CSV guardado en Descargas.
- **Eliminar todos los datos** → borra **todo** en el dispositivo — perfiles, favoritos, alertas, histórico de precios, precios en caché, vehículos, repostajes, viajes grabados y sus muestras GPS, líneas base OBD2 y cachés del adaptador, recordatorios de mantenimiento, logros, trazas de error, claves API, tokens y los datos del widget de la pantalla de inicio — y devuelve la app al estado del primer arranque. Irreversible.

## Tus derechos bajo el RGPD

Cada derecho de los artículos 15–22 del RGPD tiene un botón en la app — sin necesidad de contactar con soporte:

- **Acceso** — **Ajustes → Panel de privacidad** muestra cada categoría guardada en el dispositivo y, si estás conectado, cada fila de tu base de datos TankSync.
- **Exportación (portabilidad)** — **Panel de privacidad → Exportar todos mis datos** (el ZIP descrito arriba).
- **Rectificación** — edita cualquier entrada directamente en la app; el cambio se sincroniza si TankSync está activo.
- **Supresión**
  - *En el dispositivo:* **Panel de privacidad → Eliminar todos los datos** (ver arriba).
  - *En el servidor:* **TankSync → Transparencia de datos → Eliminar cuenta** borra cada fila que te pertenece en **una sola transacción** — favoritos, alertas, estaciones ignoradas, reportes de precio, reportes de contenido, vehículos, repostajes, itinerarios, líneas base, valoraciones, viajes, viajes compartidos que diste o recibiste, pings de tiempo de espera, ajustes de sincronización, registros de borrado y tu fila de usuario — y después elimina la propia identidad de la cuenta, incluida cualquier dirección de correo vinculada. Si alguna tabla no pudo borrarse, la app te dice **cuál** en lugar de afirmar que todo fue bien. No se puede deshacer.
  - *Elementos individuales:* cada favorito, alerta, vehículo, repostaje, trayecto, reporte de precio y de contenido puede borrarse por separado; **Olvidar todos los trayectos sincronizados** elimina solo las filas de trayectos dejando el resto intacto.
- **Retirar el consentimiento** — **Ajustes → Privacidad y datos** lista cada consentimiento que diste (ubicación, TankSync, sincronización de trayectos, diagnóstico, decodificación de VIN en línea, …) con la fecha y la versión de la política que viste. Desactiva uno y la app detiene de inmediato el tratamiento correspondiente; el tratamiento anterior sigue siendo lícito.
- **Limitación / oposición** — desactiva TankSync, la sincronización de trayectos, el proxy de teselas o el diagnóstico en Ajustes; revoca el permiso de ubicación, Bluetooth, cámara o notificaciones en los ajustes del dispositivo.
- **Reclamación** — puedes presentar una reclamación ante una autoridad de control, en particular en el Estado miembro de la UE de tu residencia habitual, tu lugar de trabajo o el lugar de la supuesta infracción. El desarrollador agradecería la oportunidad de atender tu inquietud primero: [fdittgen@gmail.com](mailto:fdittgen@gmail.com).

Si ya no puedes acceder a la app, solicita el borrado por correo desde la dirección vinculada a tu cuenta. Una cuenta anónima que nunca se vinculó a un correo no puede ser identificada por nadie — ni por el desarrollador — sin el dispositivo en el que se creó.

El texto completo es la **[Política de privacidad v3, 29 de agosto de 2026](https://fdittgen-png.github.io/tankstellen/privacy-policy/es/)** (en español; [original en inglés](https://fdittgen-png.github.io/tankstellen/privacy-policy/) y los 23 idiomas de la app). La app registra la versión a la que diste tu consentimiento y vuelve a mostrar la política cuando cambia.

---

**Ver también:** [Primeros pasos](User-es-Getting-Started) (consentimiento RGPD en el primer arranque) · [Consumo y OBD2](User-es-Consumption-And-OBD2) (superposición de aproximación)
**Siguiente:** [Solución de problemas y FAQ →](User-es-Troubleshooting-FAQ)

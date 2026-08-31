# Privacidad, datos y sincronización

Las promesas de privacidad de Sparkilo son comprobables, y esta es la página donde las compruebas.

---

## Privacidad por defecto

<img src="guide/privacy-dashboard-1.jpg" width="340" alt="Cabecera del panel de privacidad: tus datos te pertenecen, perfil, claves API, estado de sincronización">

*Ajustes → Privacidad y datos → **Panel de privacidad**. Todo lo que la app guarda, en una pantalla legible.*

En concreto:

- **Sin Google Play Services. Sin Firebase. Sin Google Analytics. Sin identificadores publicitarios.**
- **Sin SDK de rastreo de terceros** — el `pubspec.yaml` público no tiene dependencias de analítica.
- **Sin cuenta necesaria.** La app es plenamente funcional sin ella.
- **Local-first.** Todo se queda en el teléfono hasta que actives algo.
- **Consentimiento antes del tratamiento**, más una explicación en lenguaje claro *antes* de cada solicitud del sistema.
- **Código abierto, MIT.** Las propias pruebas del proyecto fallan si la política y el código divergen.

### Qué sale realmente del teléfono

| Dato | A quién | Cuándo | ¿Evitable? |
|---|---|---|---|
| Coordenadas de búsqueda o código de región | El proveedor oficial de tu país | En cada búsqueda en vivo | Buscar por código postal en vez de GPS |
| Área del mapa + IP | El proxy UE de teselas del desarrollador, que recupera de OpenStreetMap | Uso del mapa | Desactivar el proxy — entonces OpenStreetMap ve tu IP directamente |
| Tu IP | logo.clearbit.com | Solo si activas los logotipos en línea | Dejarlo apagado (por defecto) |
| Trazas de fallo depuradas | Sentry | Solo con *Informe de errores* activado | Apagado por defecto |
| Tus filas sincronizadas | La base TankSync que hayas elegido | Solo con TankSync activo | Apagado por defecto |

**Tu identidad nunca forma parte de una consulta de precios**, y el desarrollador no opera ningún servidor que almacene tus búsquedas.

---

## Quién es el responsable del tratamiento

Depende enteramente de cómo uses TankSync:

| Modo | Responsable |
|---|---|
| **Sin TankSync** *(por defecto)* | **Solo tú.** Nada reside en ningún servidor operado por el desarrollador |
| **Tu proyecto Supabase** | **Tú** — el desarrollador nunca lo ve |
| **La base de un grupo** | **El propietario del grupo** que opera ese proyecto |
| **Sparkilo Community** | **El desarrollador, Florian DITTGEN** ([fdittgen@gmail.com](mailto:fdittgen@gmail.com)); Supabase, Inc. es el encargado; alojado en la UE (AWS eu-central-1, Fráncfort) |

La app indica el caso aplicable **antes** de conectar, y de nuevo en el panel.

---

## Qué se guarda en tu teléfono

<img src="guide/privacy-dashboard-2.jpg" width="340" alt="Datos en este dispositivo: favoritos, notas, perfiles de búsqueda, entradas en caché, clave API, almacenamiento estimado">

*Contadores, no tranquilizaciones vagas. « Mostrar 5 filas vacías » despliega las categorías que ahora no contienen nada.*

Todo reside en **bases Hive cifradas**; la clave está en el Android Keystore / Llavero de iOS.

| Caja | Contenido |
|---|---|
| `settings` | Configuración, país, idioma, unidades |
| `profiles` | Tus perfiles de búsqueda |
| `favorites` | Estaciones guardadas con todos sus datos |
| `cache` | Respuestas de API e itinerarios en caché |
| `priceHistory` | Los registros locales de precios de 30 días |
| `price_snapshots` | Instantáneas para el uso sin conexión y el widget |
| `alerts` | Tus reglas de alerta |
| `service_reminders` | Recordatorios de mantenimiento |
| `obd2Baselines` | Referencias de consumo por vehículo |
| `obd2TripHistory` | Viajes: ruta, velocidad, sensores |
| `obd2_supported_pids` / `obd2_negotiated_protocol` | Cachés de capacidades del adaptador |

Las claves API, el token de GitHub y la sesión de TankSync viven en la caja fuerte de hardware, no en Hive.

<img src="guide/privacy-dashboard-3.jpg" width="340" alt="Siguen los contadores: alertas, estaciones seguidas, itinerarios, entradas en caché, indicadores de claves">

*Continúa — incluido si un campo de clave está relleno, sin mostrar nunca la clave.*

---

## Permisos

| Permiso | Para qué | ¿Rechazable? |
|---|---|---|
| **Ubicación** *(mientras se usa)* | Búsqueda cercana, inicio de ruta, grabación | Sí — usar un código postal |
| **Ubicación** *(« Permitir siempre »)* | **Solo** la grabación automática OBD2, para que la ruta siga con la pantalla apagada | Sí — iniciar los viajes a mano |
| **Búsqueda + conexión Bluetooth** | Emparejamiento del adaptador | Sí — el OBD2 es opcional |
| **Notificaciones** | Alertas de precio | Sí — las alertas no saltarán |
| **Cámara** | OCR en el dispositivo de surtidores, recibos y QR | Sí — teclear a mano |
| **Internet** | Llamadas de precios y mapa | Necesario |

Hasta Android 11 el sistema exige la **ubicación** para cualquier barrido Bluetooth — regla de plataforma, no una decisión de rastreo. Cualquier permiso se revoca luego en los ajustes del sistema; la función correspondiente simplemente se detiene.

---

## Consentimientos

<img src="guide/sync-and-account.jpg" width="340" alt="Sincronización y cuenta con la entrada Consentimientos explicando dónde se guardan los viajes">

*Los consentimientos se listan con la **fecha en que los diste** y la **versión de la política** que viste — la traza de auditoría que exige el RGPD.*

Retirar uno detiene ese tratamiento de inmediato; los tratamientos anteriores siguen siendo lícitos. Los consentimientos de sincronización en la nube y de viajes están junto a los demás, para que el cuadro completo esté en un mismo sitio.

---

## Usuarios bloqueados

<img src="guide/privacy-dashboard-4.jpg" width="340" alt="Sección de usuarios bloqueados y bloque de sincronización con el interruptor de perfiles aprendidos">

*El contenido compartido por una cuenta bloqueada se oculta en este dispositivo. El bloqueo es local — no denuncia la cuenta.*

---

## TankSync (sincronización en la nube opcional)

Bajo activación. Desactivado significa que nada se guarda en ningún servidor, en ningún sitio.

### Tres formas de despliegue

1. **Sparkilo Community** — la base compartida que opera el desarrollador (Supabase, UE/Fráncfort). Tu cuenta es un UUID aleatorio; puedes vincular un correo para alcanzarla desde otro dispositivo. Los informes comunitarios y las valoraciones compartidas públicamente son legibles por cualquier usuario conectado.
2. **Tu proyecto Supabase** — el esquema SQL y las Edge Functions están en el repositorio. Tú eres el responsable y conservas la plena propiedad.
3. **La base de un grupo** — conéctate al proyecto de familiares o amigos. Esa persona es la responsable.

### Configuración

**Ajustes → Sincronización y cuenta → Activar.** Para Community, escanea el QR del wiki o pega URL y clave anon; para un proyecto propio o de grupo, pega URL del proyecto y clave anon. Ambos se guardan en la caja fuerte de hardware, y los endpoints en HTTP simple se rechazan.

> **Quien se autoaloja:** tras una actualización la pantalla puede avisar de que tu **esquema está obsoleto**. Reejecuta el SQL de instalación que ofrece — de lo contrario la sincronización de las tablas nuevas falla **en silencio**, lo que es mucho peor que un error visible.

### Qué se sincroniza

Favoritos · alertas de precio · estaciones ignoradas · valoraciones (con indicador de privacidad por valoración: local / privada sincronizada / compartida públicamente) · itinerarios · vehículos incluidos VIN e identificador del adaptador · repostajes y registros de recarga · referencias de consumo · informes comunitarios y de contenido que envíes.

**Los viajes van aparte.** Su sincronización sigue siendo opcional *incluso después* de activar TankSync. Una vez activada, solo se sincronizan los viajes futuros hasta que toques además **Recuperar**. En el servidor los resúmenes permanecen hasta que los borres; las muestras GPS detalladas se purgan a los 90 días.

Cada tabla está protegida por seguridad a nivel de fila: una cuenta solo puede leer o borrar sus propias filas. Las valoraciones compartidas y los informes comunitarios son las únicas filas visibles para otros usuarios conectados.

### Conflictos

**Lo local siempre gana.** La sincronización añade y actualiza, pero nunca borra en silencio — solo tu borrado explícito provoca un borrado en el servidor, que luego se propaga a tus otros dispositivos.

---

## Exportación, copia y borrado

<img src="guide/privacy-dashboard-5.jpg" width="340" alt="Exportar todos los datos en ZIP, JSON, CSV, guardar el registro de errores y borrarlo todo">

*Cuatro exportaciones y un botón rojo irreversible, en el mismo sitio.*

| Acción | Qué obtienes |
|---|---|
| **Exportar todos mis datos (ZIP)** | Un JSON legible por máquina por categoría — favoritos, alertas, perfiles, itinerarios, historial de precios, vehículos, repostajes, viajes con muestras GPS y un GPX por viaje, referencias, recordatorios, registros de recarga y tu traza de consentimiento — más cada tabla del servidor si TankSync está conectado |
| **Exportar en JSON / CSV** | El mismo contenido en un fichero plano |
| **Guardar el registro de errores** | Trazas depuradas — sin correos, coordenadas, claves ni tokens — escritas en Descargas para un informe. Nunca se envía nada automáticamente |
| **Borrarlo todo** | Deja el dispositivo limpio y devuelve la app a su estado de primer arranque. Irreversible |

Todas las exportaciones aterrizan en la carpeta **pública de Descargas**, para que cualquier gestor de archivos las encuentre; un mensaje confirma el nombre.

Para una instantánea restaurable en vez de una exportación de datos, usa **Ajustes → Copia de seguridad y restauración** — ver [Referencia de ajustes](User-es-Settings-Reference#copia-de-seguridad-y-restauración).

---

## Tus derechos según el RGPD

Cada derecho de los artículos 15–22 tiene un botón. Sin necesidad de solicitud de soporte.

- **Acceso** — el panel lista cada categoría del dispositivo y, si está conectado, cada fila de tu base TankSync.
- **Portabilidad** — *Exportar todos mis datos*.
- **Rectificación** — edita cualquier entrada en el sitio; el cambio se sincroniza si TankSync está activo.
- **Supresión**
  - *Dispositivo:* **Borrarlo todo**.
  - *Servidor:* **Sincronización y cuenta → Transparencia de datos → Eliminar cuenta** borra cada fila de tu propiedad **en una transacción** — favoritos, alertas, estaciones ignoradas, informes de precio y contenido, vehículos, repostajes, itinerarios, referencias, valoraciones, viajes, compartidos de viaje dados y recibidos, ajustes de sincronización, trazas de borrado y tu fila de usuario — y luego la propia identidad de la cuenta, correo vinculado incluido. Si alguna tabla no pudo borrarse, la app **te dice cuál** en lugar de proclamar el éxito.
  - *Elementos sueltos:* todo es borrable por separado; **Olvidar todos los viajes sincronizados** limpia solo las filas de viajes.
- **Retirada del consentimiento** — Ajustes → Privacidad y datos; el tratamiento cesa de inmediato.
- **Limitación / oposición** — desactiva TankSync, la sincronización de viajes, el proxy de teselas o el diagnóstico; revoca permisos en los ajustes del sistema.
- **Reclamación** — ante una autoridad de control, en particular la de tu residencia, lugar de trabajo o de la supuesta infracción. Al desarrollador le gustaría poder resolverlo antes: [fdittgen@gmail.com](mailto:fdittgen@gmail.com).

Si ya no puedes abrir la app, pide la supresión por correo desde la dirección vinculada a la cuenta. **Una cuenta anónima nunca vinculada a un correo no puede ser identificada por nadie — ni por el desarrollador — sin el dispositivo que la creó.** Es el precio de no pedirte registro.

Texto completo: **[Política de privacidad v3, 29 de agosto de 2026](https://fdittgen-png.github.io/tankstellen/privacy-policy/)**, disponible en los 23 idiomas de la app. La app recuerda a qué versión consentiste y la vuelve a mostrar cuando cambia.

---

<details>
<summary>Vista completa — panel de privacidad, página entera</summary>

<img src="guide/full/privacy-dashboard.jpg" width="420" alt="Panel de privacidad completo ensamblado a partir de cinco capturas">

</details>

---

**Ver también:** [Referencia de ajustes](User-es-Settings-Reference) · [Cómo funciona Sparkilo → Dónde viven tus datos](User-es-How-It-Works#dónde-viven-tus-datos)
**Siguiente:** [Solución de problemas y FAQ →](User-es-Troubleshooting-FAQ)

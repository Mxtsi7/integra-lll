# Botones de la web — Panel, calendario, agenda, informes, recomendaciones y asistente

[← Índice de botones de la web](../BOTONES-WEB.md)

52 controles en 6 pantallas y componentes. Cómo leer cada ficha está en el [índice](../BOTONES-WEB.md#cómo-leer-cada-control); lo común a toda la web, en [comunes.md](comunes.md); y el paso a paso de cada ruta dentro del backend, en [backend.md](backend.md).

## Pantallas de esta área

- Panel
- Calendario (vista Mes)
- Calendario (vista Agenda)
- Informes
- Consejos y Recomendaciones
- Asistente financiero

## Controles por pantalla

### Panel

- **Ruta de la web:** /dashboard
- **Archivo:** frontend/web/src/pages/DashboardPage.tsx

**Archivos que arman esta pantalla:** `pages/DashboardPage.tsx`, `components/presupuesto/SeccionPresupuesto.tsx`, `components/Dashboard/TileCategorias.tsx`, `components/Dashboard/TileHub.tsx`, `components/Dashboard/TileListas.tsx`, `components/Dashboard/TileProximo.tsx`, `components/Dashboard/TileResumen.tsx`, `components/Dashboard/estadoDelMes.ts`, `components/Dashboard/TileSalud.tsx`, `components/Informes/GraficoDeGastos.tsx`, `components/Informes/periodosDeInforme.ts`, `hooks/useInformeMensual.ts`, `hooks/useMesEnUrl.ts`, `utils/exportarCsv.ts`, `utils/calendario.ts`, `hooks/usePresupuestoMensual.ts`, `components/presupuesto/ComparacionDelPresupuesto.tsx`, `components/presupuesto/FormularioDePresupuesto.tsx`, `components/presupuesto/presentacionDePresupuesto.ts`, `hooks/useConteo.ts`, `components/subscriptions/presentacion.ts`, `utils/fechas.ts`, `components/Dashboard/Medidores.tsx`, `components/Spinner.tsx`, `utils/mensajes.ts`, `components/presupuesto/montoDePresupuesto.ts`

**De dónde salen los datos**

| Dato o llamada | De dónde sale | Función que lo trae | Dónde se usa |
|---|---|---|---|
| parámetro `?moneda=` de la URL | la barra de direcciones (React Router) | — | `pages/DashboardPage.tsx:33` |
| GET `/api/suscripciones/` | servicio `subscriptions` | `getSuscripciones()` · shared/src/api/suscripciones.ts:124 | `pages/DashboardPage.tsx:45` |
| GET `/api/suscripciones/resumen/` | servicio `subscriptions` | `getResumenDelMes()` · shared/src/api/informes.ts:27 | `hooks/useInformeMensual.ts:36` |
| parámetro `?mes=` de la URL | la barra de direcciones (React Router) | — | `hooks/useMesEnUrl.ts:15` |
| GET `/api/suscripciones/presupuesto/` | servicio `subscriptions` | `getComparacionDePresupuesto()` · shared/src/api/presupuesto.ts:69 | `hooks/usePresupuestoMensual.ts:83` |
| POST `/api/suscripciones/presupuesto/` | servicio `subscriptions` | `guardarPresupuesto()` · shared/src/api/presupuesto.ts:84 | `hooks/usePresupuestoMensual.ts:121` |
| POST `/api/auth/login/` | servicio `auth` · pública | `login()` · shared/src/auth.ts:156 | `App.tsx:70 la pasa por props` |
| POST `/api/auth/password-reset/` | servicio `auth` · pública | `solicitarRecuperacion()` · shared/src/auth.ts:607 | `App.tsx:82 la pasa por props (envuelta en `pedirEnlaceRecuperacion`)` |
| POST `/api/auth/password-reset/confirm/` | servicio `auth` · pública | `restablecerContrasena()` · shared/src/auth.ts:622 | `App.tsx:86 la pasa por props (envuelta en `cambiarContrasena`)` |
| POST `/api/auth/change-password/` | servicio `auth` | `cambiarContrasena()` · shared/src/api/usuarios.ts:62 | `App.tsx:86 la pasa por props` |
| GET `/api/conectores/` | servicio `connectors` | `getCuentasConectadas()` · shared/src/api/cuentas.ts:15 | `App.tsx:129 la pasa por props` |
| POST `/api/conectores/autorizaciones/` | servicio `connectors` | `iniciarAutorizacionCorreo()` · shared/src/api/cuentas.ts:42 | `App.tsx:129 la pasa por props (envuelta en `iniciarFlujoCorreo`)` |
| DELETE `/api/conectores/{id}/` | servicio `connectors` | `desconectarCuenta()` · shared/src/api/cuentas.ts:54 | `App.tsx:129 la pasa por props` |

**Variables**

| Variable | Qué es | Valor inicial | Dónde se define | Quién la cambia |
|---|---|---|---|---|
| `estado` | estado (useState) | { tipo: 'cargando' } | `pages/DashboardPage.tsx:31` | `setEstado` en líneas 47, 51 |
| `parametros` | parámetros de la URL (useSearchParams) | claves leídas aquí: `?moneda=` | `pages/DashboardPage.tsx:33` | `setParametros` en líneas 36 |
| `{ datos: catalogos }` | viene del hook o contexto `useCatalogos` | lo entrega `useCatalogos` | `pages/DashboardPage.tsx:29` | la cambia `useCatalogos` por dentro |
| `{ usuario }` | viene del hook o contexto `useAuth` | lo entrega `useAuth` | `pages/DashboardPage.tsx:30` | la cambia `useAuth` por dentro |
| `{ mes }` | viene del hook o contexto `useMesEnUrl` | lo entrega `useMesEnUrl` | `pages/DashboardPage.tsx:71` | la cambia `useMesEnUrl` por dentro |
| `{ carga: informe, reintentar: reintentarInforme }` | viene del hook o contexto `useInformeMensual` | lo entrega `useInformeMensual` | `pages/DashboardPage.tsx:72` | la cambia `useInformeMensual` por dentro |
| `{ mes, irAMes }` | viene del hook o contexto `useMesEnUrl` | lo entrega `useMesEnUrl` | `components/presupuesto/SeccionPresupuesto.tsx:22` | la cambia `useMesEnUrl` por dentro |
| `{ carga, reintentar, edicion, montoGuardado, abrirEdicion, cancelarEdicion, guardar }` | viene del hook o contexto `usePresupuestoMensual` | lo entrega `usePresupuestoMensual` | `components/presupuesto/SeccionPresupuesto.tsx:23` | la cambia `usePresupuestoMensual` por dentro |
| `categoriaVisual` | viene del hook o contexto `usePresentacionCategoria` | lo entrega `usePresentacionCategoria` | `components/Dashboard/TileCategorias.tsx:17` | la cambia `usePresentacionCategoria` por dentro |
| `totalMostrado` | viene del hook o contexto `useConteo` | lo entrega `useConteo` | `components/Dashboard/TileCategorias.tsx:35` | la cambia `useConteo` por dentro |
| `suscripciones, moneda` | props (`TileCategoriasProps`) | las pasa el componente que lo monta | `components/Dashboard/TileCategorias.tsx:7` | las cambia el componente padre |
| `angosto` | estado (useState) | () => typeof window !== 'undefined' && typeof window.matchM… | `components/Dashboard/TileHub.tsx:40` | `setAngosto` en líneas 48 |
| `pestana` | estado (useState) | null | `components/Dashboard/TileHub.tsx:61` | `setPestana` en líneas 94 |
| `categoriaVisual` | viene del hook o contexto `usePresentacionCategoria` | lo entrega `usePresentacionCategoria` | `components/Dashboard/TileHub.tsx:60` | la cambia `usePresentacionCategoria` por dentro |
| `angosto` | viene del hook o contexto `useEsAngosto` | lo entrega `useEsAngosto` | `components/Dashboard/TileHub.tsx:62` | la cambia `useEsAngosto` por dentro |
| `LUGARES_ANCHO` | constante del archivo | (lista; ver el código) | `components/Dashboard/TileHub.tsx:20` | fija en el código |
| `LUGARES_ANGOSTO` | constante del archivo | (lista; ver el código) | `components/Dashboard/TileHub.tsx:28` | fija en el código |
| `CENTRO` | constante del archivo | [50, 50] | `components/Dashboard/TileHub.tsx:36` | fija en el código |
| `suscripciones, moneda, alExportar` | props (`TileHubProps`) | las pasa el componente que lo monta | `components/Dashboard/TileHub.tsx:10` | las cambia el componente padre |
| `categoriaVisual` | viene del hook o contexto `usePresentacionCategoria` | lo entrega `usePresentacionCategoria` | `components/Dashboard/TileListas.tsx:13` | la cambia `usePresentacionCategoria` por dentro |
| `categoriaVisual` | viene del hook o contexto `usePresentacionCategoria` | lo entrega `usePresentacionCategoria` | `components/Dashboard/TileListas.tsx:63` | la cambia `usePresentacionCategoria` por dentro |
| `indice` | estado (useState) | 0 | `components/Dashboard/TileProximo.tsx:25` | `setIndice` en líneas 73, 86 |
| `VENTANA_DIAS` | constante del archivo | 30 | `components/Dashboard/TileProximo.tsx:14` | fija en el código |
| `suscripciones` | props (`TileProximoProps`) | las pasa el componente que lo monta | `components/Dashboard/TileProximo.tsx:10` | las cambia el componente padre |
| `totalMostrado` | viene del hook o contexto `useConteo` | lo entrega `useConteo` | `components/Dashboard/TileResumen.tsx:43` | la cambia `useConteo` por dentro |
| `suscripciones, moneda, nombreHogar, estado` | props (`TileResumenProps`) | las pasa el componente que lo monta | `components/Dashboard/TileResumen.tsx:11` | las cambia el componente padre |
| `suscripciones, moneda` | props (`TileSaludProps`) | las pasa el componente que lo monta | `components/Dashboard/TileSalud.tsx:7` | las cambia el componente padre |
| `meses, mesElegido` | props (`GraficoDeGastosProps`) | las pasa el componente que lo monta | `components/Informes/GraficoDeGastos.tsx:6` | las cambia el componente padre |
| `MESES_DEL_INFORME` | constante del archivo | 6 | `components/Informes/periodosDeInforme.ts:10` | fija en el código |
| `sesion` | estado (useState) | capturarSesion | `hooks/useInformeMensual.ts:27` | no tiene función para cambiarla |
| `intento` | estado (useState) | 0 | `hooks/useInformeMensual.ts:28` | `setIntento` en líneas 50 |
| `{ capturarSesion }` | viene del hook o contexto `useAuth` | lo entrega `useAuth` | `hooks/useInformeMensual.ts:25` | la cambia `useAuth` por dentro |
| `MENSAJE_ERROR_INFORME` | constante del archivo | 'No pudimos cargar tus gastos. Intenta de nuevo.' | `hooks/useInformeMensual.ts:7` | fija en el código |
| `parametros` | parámetros de la URL (useSearchParams) | claves leídas aquí: `?mes=` | `hooks/useMesEnUrl.ts:15` | `setParametros` en líneas 21 |
| `COLUMNAS` | constante del archivo | ['nombre', 'monto', 'moneda', 'frecuencia', 'fecha_proximo_cobro', 'c… | `utils/exportarCsv.ts:3` | fija en el código |
| `sesion` | estado (useState) | capturarSesion | `hooks/usePresupuestoMensual.ts:65` | no tiene función para cambiarla |
| `intento` | estado (useState) | 0 | `hooks/usePresupuestoMensual.ts:67` | `setIntento` en líneas 100, 124 |
| `panel` | estado (useState) | () => panelCerrado(pedido) | `hooks/usePresupuestoMensual.ts:69` | `setPanel` en líneas 76, 104, 108, 119, 123, 127 |
| `pedidoVigente` | referencia (useRef) | pedido | `hooks/usePresupuestoMensual.ts:70` | `.current` asignado en líneas 74 |
| `pedidosGuardandose` | referencia (useRef) | new Set<string>() | `hooks/usePresupuestoMensual.ts:71` | no se asigna aquí (la llena React o un hijo) |
| `{ capturarSesion }` | viene del hook o contexto `useAuth` | lo entrega `useAuth` | `hooks/usePresupuestoMensual.ts:63` | la cambia `useAuth` por dentro |
| `MENSAJE_ERROR_AL_CARGAR_PRESUPUESTO` | constante del archivo | 'No pudimos cargar tu presupuesto. Intenta de nuevo.' | `hooks/usePresupuestoMensual.ts:11` | fija en el código |
| `MENSAJE_ERROR_AL_GUARDAR_PRESUPUESTO` | constante del archivo | 'No pudimos guardar tu presupuesto. Inténtalo de nuevo.' | `hooks/usePresupuestoMensual.ts:12` | fija en el código |
| `MENSAJE_SIN_PERMISO_PARA_GUARDAR` | constante del archivo | 'No tienes permiso para guardar el presupuesto de esta organización.' | `hooks/usePresupuestoMensual.ts:13` | fija en el código |
| `ESTADO_HTTP_SIN_PERMISO` | constante del archivo | 403 | `hooks/usePresupuestoMensual.ts:15` | fija en el código |
| `ESTADO_HTTP_DATOS_INVALIDOS` | constante del archivo | 400 | `hooks/usePresupuestoMensual.ts:16` | fija en el código |
| `textoDelMonto` | estado (useState) | montoActual === null ? '' : montoParaEditar(montoActual) | `components/presupuesto/FormularioDePresupuesto.tsx:36` | `setTextoDelMonto` en líneas 61 |
| `errorDelMonto` | estado (useState) | null | `components/presupuesto/FormularioDePresupuesto.tsx:37` | `setErrorDelMonto` en líneas 44, 49, 62 |
| `formulario` | referencia (useRef) | null | `components/presupuesto/FormularioDePresupuesto.tsx:38` | no se asigna aquí (la llena React o un hijo) |
| `mes, moneda, montoActual, guardando, errorDelServidor, alGuardar, alCancelar` | props (`FormularioDePresupuestoProps`) | las pasa el componente que lo monta | `components/presupuesto/FormularioDePresupuesto.tsx:8` | las cambia el componente padre |
| `FORMATO_DEL_PORCENTAJE` | constante del archivo | new Intl.NumberFormat('es-CL', { maximumFractionDigits: 2 }) | `components/presupuesto/presentacionDePresupuesto.ts:34` | fija en el código |
| `mostrado` | estado (useState) | () => (prefiereMenosMovimiento() ? valor : 0) | `hooks/useConteo.ts:17` | `setMostrado` en líneas 21, 31 |
| `{ datos }` | viene del hook o contexto `useCatalogos` | lo entrega `useCatalogos` | `components/subscriptions/presentacion.ts:90` | la cambia `useCatalogos` por dentro |
| `CATEGORIA_VISUAL` | constante del archivo | (objeto; ver el código) | `components/subscriptions/presentacion.ts:36` | fija en el código |
| `DIAS_DE_AVISO` | constante del archivo | 2 | `components/subscriptions/presentacion.ts:53` | fija en el código |
| `ETIQUETA_FRECUENCIA` | constante del archivo | (objeto; ver el código) | `components/subscriptions/presentacion.ts:73` | fija en el código |
| `ESTADOS` | constante del archivo | (objeto; ver el código) | `components/subscriptions/presentacion.ts:99` | fija en el código |
| `porcentaje, color, tamano, grosor, children, etiqueta` | props (`AnilloProps`) | las pasa el componente que lo monta | `components/Dashboard/Medidores.tsx:4` | las cambia el componente padre |
| `porcentaje, color, ancho, grosor, children, etiqueta` | props (`ArcoProps`) | las pasa el componente que lo monta | `components/Dashboard/Medidores.tsx:59` | las cambia el componente padre |
| `size, etiqueta, decorativo` | props (`Props`) | las pasa el componente que lo monta | `components/Spinner.tsx:3` | las cambia el componente padre |
| `MENSAJE_SIN_RED` | constante del archivo | 'No pudimos conectar con el servidor. Revisa tu conexión e inténtalo … | `utils/mensajes.ts:7` | fija en el código |
| `MAXIMO_DE_ENTEROS` | constante del archivo | 8 | `components/presupuesto/montoDePresupuesto.ts:8` | fija en el código |
| `MAXIMO_DE_DECIMALES` | constante del archivo | 2 | `components/presupuesto/montoDePresupuesto.ts:9` | fija en el código |
| `MENSAJE_MONTO_VACIO` | constante del archivo | 'Escribe el monto del presupuesto.' | `components/presupuesto/montoDePresupuesto.ts:11` | fija en el código |
| `MENSAJE_MONTO_CON_FORMATO_INVALIDO` | constante del archivo | 'Escribe solo números, sin símbolos ni separador de miles. Por ejempl… | `components/presupuesto/montoDePresupuesto.ts:12` | fija en el código |
| `MENSAJE_MONTO_CON_DEMASIADOS_DECIMALES` | constante del archivo | `Usa como máximo ${MAXIMO_DE_DECIMALES} decimales.` | `components/presupuesto/montoDePresupuesto.ts:14` | fija en el código |
| `MENSAJE_MONTO_DEMASIADO_GRANDE` | constante del archivo | `El monto puede tener hasta ${MAXIMO_DE_ENTEROS} dígitos antes de los… | `components/presupuesto/montoDePresupuesto.ts:15` | fija en el código |
| `MENSAJE_MONTO_NO_POSITIVO` | constante del archivo | 'El monto debe ser mayor a 0.' | `components/presupuesto/montoDePresupuesto.ts:16` | fija en el código |
| `FORMATO_DEL_MONTO` | constante del archivo | /^(\d+)(?:[.,](\d+))?$/ | `components/presupuesto/montoDePresupuesto.ts:21` | fija en el código |
| `DECIMALES_QUE_PARECEN_MILES` | constante del archivo | 3 | `components/presupuesto/montoDePresupuesto.ts:24` | fija en el código |

**Controles**

#### Moneda del panel (selector; opciones «CÓDIGO — nombre»)

- **Qué botón es:** selector (<select>), definido en `frontend/web/src/pages/DashboardPage.tsx:86`
- **Qué hace:** Cambia la moneda con la que se calculan todas las cifras, gráficos, presupuesto y la exportación del Panel.
- **Cuándo se ve o se bloquea:** Solo se ve cuando la carga inicial de suscripciones (GET /api/suscripciones/?page=N, getSuscripciones) terminó bien. Deshabilitado si no hay ninguna suscripción (monedas.length === 0). Las opciones son las monedas presentes en tus suscripciones, no el catálogo completo; el nombre sale del catálogo y, si no está, se repite el código.

**Recorrido de los datos**

1. **En la pantalla:** onChange → elegirMoneda(codigo) → setParametros pone moneda en la URL → se recalcula `moneda` (si el código no está entre las monedas de tus suscripciones cae a CLP, o a la primera) → delPanel se filtra en memoria → la grilla se vuelve a montar (key={moneda}), lo que además reinicia la pestaña del hub a «Todas», el índice de «Próximo cobro» al primero y cierra el formulario de presupuesto si estaba abierto → useInformeMensual y usePresupuestoMensual piden de nuevo. Éxito: todas las tarjetas muestran la moneda nueva. Error del informe: la tarjeta Resumen muestra el mensaje con «Reintentar»; error del presupuesto: su tarjeta muestra el mensaje con «Reintentar».
2. **Qué manda y a dónde:** Indirecta al cambiar la moneda: 6 × GET /api/suscripciones/resumen/?mes=YYYY-MM&moneda=XXX (getResumenDelMes, shared/src/api/informes.ts, vía useInformeMensual) y GET /api/suscripciones/presupuesto/?mes=YYYY-MM&moneda=XXX (getComparacionDePresupuesto, shared/src/api/presupuesto.ts, vía usePresupuestoMensual). No vuelve a pedir GET /api/suscripciones/.
3. **Llamada `GET /api/suscripciones/resumen/`**
   - **Capa compartida:** `getResumenDelMes()` en `shared/src/api/informes.ts:27`; `getResumenDelPeriodo()` en `shared/src/api/resumenPanel.ts:94`. Sale con `urlBase` + ruta y, si la ruta es privada, con `Authorization: Bearer`.
   - **Gateway** (`gateway/app/proxy.py`): valida el token (firma, vencimiento y que la sesión siga activa); si no sirve responde 401 y no pasa. Quita el token, pone `X-Usuario-Id`, `X-Organizacion-Id`, `X-Rol`, `X-Sesion-Id` y `X-Correlation-ID`, y la reenvía a `subscriptions`.
   - **Servicio `subscriptions`:** `SubscriptionViewSet.resumen` en `services/subscriptions/app/views.py:985`. [Paso a paso](backend.md#ruta-get-api-suscripciones-resumen).
   - **Base de datos y otros:** lee `cobro`, `subscription` y `moneda`.
   - **Respuesta:** 200 con periodo, moneda, gasto real, gasto proyectado, total estimado y el conteo por estado.
4. **Llamada `GET /api/suscripciones/presupuesto/`**
   - **Capa compartida:** `getComparacionDePresupuesto()` en `shared/src/api/presupuesto.ts:69`. Sale con `urlBase` + ruta y, si la ruta es privada, con `Authorization: Bearer`.
   - **Gateway** (`gateway/app/proxy.py`): valida el token (firma, vencimiento y que la sesión siga activa); si no sirve responde 401 y no pasa. Quita el token, pone `X-Usuario-Id`, `X-Organizacion-Id`, `X-Rol`, `X-Sesion-Id` y `X-Correlation-ID`, y la reenvía a `subscriptions`.
   - **Servicio `subscriptions`:** `SubscriptionViewSet.presupuesto` en `services/subscriptions/app/views.py:841`. [Paso a paso](backend.md#ruta-get-api-suscripciones-presupuesto).
   - **Base de datos y otros:** lee `presupuesto`, `cobro`, `subscription` y `moneda`.
   - **Respuesta:** 200 con presupuesto, gasto real, gasto proyectado, total esperado, diferencia, porcentaje y `alerta_superado`.
5. **Llamada `GET /api/suscripciones/`**
   - **Capa compartida:** `getSuscripciones()` en `shared/src/api/suscripciones.ts:124`; `getSuscripcionesPaginadas()` en `shared/src/api/suscripciones.ts:165`. Sale con `urlBase` + ruta y, si la ruta es privada, con `Authorization: Bearer`.
   - **Gateway** (`gateway/app/proxy.py`): valida el token (firma, vencimiento y que la sesión siga activa); si no sirve responde 401 y no pasa. Quita el token, pone `X-Usuario-Id`, `X-Organizacion-Id`, `X-Rol`, `X-Sesion-Id` y `X-Correlation-ID`, y la reenvía a `subscriptions`.
   - **Servicio `subscriptions`:** `SubscriptionViewSet.get_queryset` en `services/subscriptions/app/views.py:449`. [Paso a paso](backend.md#ruta-get-api-suscripciones).
   - **Base de datos y otros:** lee `subscription`.
   - **Respuesta:** 200 con la página de suscripciones. 400 si un filtro o el orden no son válidos.
6. **De vuelta en la pantalla:** la respuesta llega a la misma función del paso 1, que actualiza lo que se ve (éxito y error están descritos ahí).
7. **A dónde lleva:** No cambia de ruta; escribe ?moneda=XXX en la URL de /dashboard (conserva ?mes=).

#### Reintentar (gasto del mes, tarjeta «Resumen del mes»)

- **Qué botón es:** botón (Boton dentro de ErrorConReintento), definido en `frontend/web/src/components/Dashboard/TileResumen.tsx:60 (el botón está en frontend/web/src/components/ui/ErrorConReintento.tsx:18)`
- **Qué hace:** Vuelve a pedir el gasto de los últimos 6 meses para la cifra del mes.
- **Cuándo se ve o se bloquea:** Solo se ve si el informe mensual falló (estado.tipo === 'error'). Nunca deshabilitado.

**Recorrido de los datos**

1. **En la pantalla:** clic → estado.alReintentar = reintentarInforme (useInformeMensual.reintentar) → setIntento+1 → el efecto pone 'cargando' (spinner «Cargando el gasto del mes») → Promise.all de los 6 meses. Éxito con gastos: aparece la cifra «al mes», «Ya cobrado … · por cobrar …» y el gráfico «Gasto por mes». Éxito sin gastos en los 6 meses: «No hay cobros de suscripciones activas en {moneda} en los últimos 6 meses.» y no hay gráfico. Error: vuelve el mensaje («No pudimos cargar tus gastos. Intenta de nuevo.» o «No pudimos conectar con el servidor. Revisa tu conexión e inténtalo de nuevo.») con el mismo botón. Si falla uno de los 6 meses, falla todo.
2. **Qué manda y a dónde:** 6 × GET /api/suscripciones/resumen/?mes=YYYY-MM&moneda=XXX — getResumenDelMes (shared/src/api/informes.ts)
3. **Llamada `GET /api/suscripciones/resumen/`**
   - **Capa compartida:** `getResumenDelMes()` en `shared/src/api/informes.ts:27`; `getResumenDelPeriodo()` en `shared/src/api/resumenPanel.ts:94`. Sale con `urlBase` + ruta y, si la ruta es privada, con `Authorization: Bearer`.
   - **Gateway** (`gateway/app/proxy.py`): valida el token (firma, vencimiento y que la sesión siga activa); si no sirve responde 401 y no pasa. Quita el token, pone `X-Usuario-Id`, `X-Organizacion-Id`, `X-Rol`, `X-Sesion-Id` y `X-Correlation-ID`, y la reenvía a `subscriptions`.
   - **Servicio `subscriptions`:** `SubscriptionViewSet.resumen` en `services/subscriptions/app/views.py:985`. [Paso a paso](backend.md#ruta-get-api-suscripciones-resumen).
   - **Base de datos y otros:** lee `cobro`, `subscription` y `moneda`.
   - **Respuesta:** 200 con periodo, moneda, gasto real, gasto proyectado, total estimado y el conteo por estado.
4. **De vuelta en la pantalla:** la respuesta llega a la misma función del paso 1, que actualiza lo que se ve (éxito y error están descritos ahí).

#### aria-label «Mes anterior: {mes de año}» (flecha izquierda del Presupuesto)

- **Qué botón es:** botón de ícono, definido en `frontend/web/src/components/presupuesto/SeccionPresupuesto.tsx:41`
- **Qué hace:** Pasa el Panel al mes anterior (presupuesto y cifra del mes miran el mismo mes).
- **Cuándo se ve o se bloquea:** Siempre visible en la tarjeta Presupuesto (con el Panel cargado). Nunca deshabilitado; no hay tope hacia atrás.

**Recorrido de los datos**

1. **En la pantalla:** clic → irAMes(sumarMeses(mes,-1)) (useMesEnUrl) → cambia ?mes= → usePresupuestoMensual cierra el formulario y borra el aviso de guardado del mes anterior y pide la comparación; useInformeMensual pide los 6 meses terminados en el nuevo mes. Éxito: el título del mes, la comparación, la cifra del Resumen y el gráfico cambian. Error: cada tarjeta muestra su mensaje con «Reintentar».
2. **Qué manda y a dónde:** Indirecta: GET /api/suscripciones/presupuesto/?mes=&moneda= (getComparacionDePresupuesto) y 6 × GET /api/suscripciones/resumen/?mes=&moneda= (getResumenDelMes), porque DashboardPage lee el mismo ?mes=.
3. **Llamada `GET /api/suscripciones/presupuesto/`**
   - **Capa compartida:** `getComparacionDePresupuesto()` en `shared/src/api/presupuesto.ts:69`. Sale con `urlBase` + ruta y, si la ruta es privada, con `Authorization: Bearer`.
   - **Gateway** (`gateway/app/proxy.py`): valida el token (firma, vencimiento y que la sesión siga activa); si no sirve responde 401 y no pasa. Quita el token, pone `X-Usuario-Id`, `X-Organizacion-Id`, `X-Rol`, `X-Sesion-Id` y `X-Correlation-ID`, y la reenvía a `subscriptions`.
   - **Servicio `subscriptions`:** `SubscriptionViewSet.presupuesto` en `services/subscriptions/app/views.py:841`. [Paso a paso](backend.md#ruta-get-api-suscripciones-presupuesto).
   - **Base de datos y otros:** lee `presupuesto`, `cobro`, `subscription` y `moneda`.
   - **Respuesta:** 200 con presupuesto, gasto real, gasto proyectado, total esperado, diferencia, porcentaje y `alerta_superado`.
4. **Llamada `GET /api/suscripciones/resumen/`**
   - **Capa compartida:** `getResumenDelMes()` en `shared/src/api/informes.ts:27`; `getResumenDelPeriodo()` en `shared/src/api/resumenPanel.ts:94`. Sale con `urlBase` + ruta y, si la ruta es privada, con `Authorization: Bearer`.
   - **Gateway** (`gateway/app/proxy.py`): valida el token (firma, vencimiento y que la sesión siga activa); si no sirve responde 401 y no pasa. Quita el token, pone `X-Usuario-Id`, `X-Organizacion-Id`, `X-Rol`, `X-Sesion-Id` y `X-Correlation-ID`, y la reenvía a `subscriptions`.
   - **Servicio `subscriptions`:** `SubscriptionViewSet.resumen` en `services/subscriptions/app/views.py:985`. [Paso a paso](backend.md#ruta-get-api-suscripciones-resumen).
   - **Base de datos y otros:** lee `cobro`, `subscription` y `moneda`.
   - **Respuesta:** 200 con periodo, moneda, gasto real, gasto proyectado, total estimado y el conteo por estado.
5. **De vuelta en la pantalla:** la respuesta llega a la misma función del paso 1, que actualiza lo que se ve (éxito y error están descritos ahí).
6. **A dónde lleva:** No cambia de ruta; escribe ?mes=YYYY-MM en /dashboard.

#### aria-label «Mes siguiente: {mes de año}» (flecha derecha del Presupuesto)

- **Qué botón es:** botón de ícono, definido en `frontend/web/src/components/presupuesto/SeccionPresupuesto.tsx:47`
- **Qué hace:** Pasa el Panel al mes siguiente.
- **Cuándo se ve o se bloquea:** Siempre visible. Nunca deshabilitado: a diferencia de Informes, aquí sí se puede avanzar a meses futuros.

**Recorrido de los datos**

1. **En la pantalla:** clic → irAMes(sumarMeses(mes,1)) → mismo recorrido que «Mes anterior».
2. **Qué manda y a dónde:** Indirecta: GET /api/suscripciones/presupuesto/?mes=&moneda= (getComparacionDePresupuesto) y 6 × GET /api/suscripciones/resumen/?mes=&moneda= (getResumenDelMes).
3. **Llamada `GET /api/suscripciones/presupuesto/`**
   - **Capa compartida:** `getComparacionDePresupuesto()` en `shared/src/api/presupuesto.ts:69`. Sale con `urlBase` + ruta y, si la ruta es privada, con `Authorization: Bearer`.
   - **Gateway** (`gateway/app/proxy.py`): valida el token (firma, vencimiento y que la sesión siga activa); si no sirve responde 401 y no pasa. Quita el token, pone `X-Usuario-Id`, `X-Organizacion-Id`, `X-Rol`, `X-Sesion-Id` y `X-Correlation-ID`, y la reenvía a `subscriptions`.
   - **Servicio `subscriptions`:** `SubscriptionViewSet.presupuesto` en `services/subscriptions/app/views.py:841`. [Paso a paso](backend.md#ruta-get-api-suscripciones-presupuesto).
   - **Base de datos y otros:** lee `presupuesto`, `cobro`, `subscription` y `moneda`.
   - **Respuesta:** 200 con presupuesto, gasto real, gasto proyectado, total esperado, diferencia, porcentaje y `alerta_superado`.
4. **Llamada `GET /api/suscripciones/resumen/`**
   - **Capa compartida:** `getResumenDelMes()` en `shared/src/api/informes.ts:27`; `getResumenDelPeriodo()` en `shared/src/api/resumenPanel.ts:94`. Sale con `urlBase` + ruta y, si la ruta es privada, con `Authorization: Bearer`.
   - **Gateway** (`gateway/app/proxy.py`): valida el token (firma, vencimiento y que la sesión siga activa); si no sirve responde 401 y no pasa. Quita el token, pone `X-Usuario-Id`, `X-Organizacion-Id`, `X-Rol`, `X-Sesion-Id` y `X-Correlation-ID`, y la reenvía a `subscriptions`.
   - **Servicio `subscriptions`:** `SubscriptionViewSet.resumen` en `services/subscriptions/app/views.py:985`. [Paso a paso](backend.md#ruta-get-api-suscripciones-resumen).
   - **Base de datos y otros:** lee `cobro`, `subscription` y `moneda`.
   - **Respuesta:** 200 con periodo, moneda, gasto real, gasto proyectado, total estimado y el conteo por estado.
5. **De vuelta en la pantalla:** la respuesta llega a la misma función del paso 1, que actualiza lo que se ve (éxito y error están descritos ahí).
6. **A dónde lleva:** No cambia de ruta; escribe ?mes=YYYY-MM en /dashboard.

#### Volver a {mes de hoy}

- **Qué botón es:** botón (Boton sutil), definido en `frontend/web/src/components/presupuesto/SeccionPresupuesto.tsx:52`
- **Qué hace:** Devuelve el Panel al mes actual.
- **Cuándo se ve o se bloquea:** Solo se ve cuando el mes mostrado no es el de hoy.

**Recorrido de los datos**

1. **En la pantalla:** clic → irAMes(mesDeHoy) → se recargan presupuesto e informe del mes actual; el botón desaparece.
2. **Qué manda y a dónde:** Indirecta: GET /api/suscripciones/presupuesto/?mes=&moneda= (getComparacionDePresupuesto) y 6 × GET /api/suscripciones/resumen/?mes=&moneda= (getResumenDelMes).
3. **Llamada `GET /api/suscripciones/presupuesto/`**
   - **Capa compartida:** `getComparacionDePresupuesto()` en `shared/src/api/presupuesto.ts:69`. Sale con `urlBase` + ruta y, si la ruta es privada, con `Authorization: Bearer`.
   - **Gateway** (`gateway/app/proxy.py`): valida el token (firma, vencimiento y que la sesión siga activa); si no sirve responde 401 y no pasa. Quita el token, pone `X-Usuario-Id`, `X-Organizacion-Id`, `X-Rol`, `X-Sesion-Id` y `X-Correlation-ID`, y la reenvía a `subscriptions`.
   - **Servicio `subscriptions`:** `SubscriptionViewSet.presupuesto` en `services/subscriptions/app/views.py:841`. [Paso a paso](backend.md#ruta-get-api-suscripciones-presupuesto).
   - **Base de datos y otros:** lee `presupuesto`, `cobro`, `subscription` y `moneda`.
   - **Respuesta:** 200 con presupuesto, gasto real, gasto proyectado, total esperado, diferencia, porcentaje y `alerta_superado`.
4. **Llamada `GET /api/suscripciones/resumen/`**
   - **Capa compartida:** `getResumenDelMes()` en `shared/src/api/informes.ts:27`; `getResumenDelPeriodo()` en `shared/src/api/resumenPanel.ts:94`. Sale con `urlBase` + ruta y, si la ruta es privada, con `Authorization: Bearer`.
   - **Gateway** (`gateway/app/proxy.py`): valida el token (firma, vencimiento y que la sesión siga activa); si no sirve responde 401 y no pasa. Quita el token, pone `X-Usuario-Id`, `X-Organizacion-Id`, `X-Rol`, `X-Sesion-Id` y `X-Correlation-ID`, y la reenvía a `subscriptions`.
   - **Servicio `subscriptions`:** `SubscriptionViewSet.resumen` en `services/subscriptions/app/views.py:985`. [Paso a paso](backend.md#ruta-get-api-suscripciones-resumen).
   - **Base de datos y otros:** lee `cobro`, `subscription` y `moneda`.
   - **Respuesta:** 200 con periodo, moneda, gasto real, gasto proyectado, total estimado y el conteo por estado.
5. **De vuelta en la pantalla:** la respuesta llega a la misma función del paso 1, que actualiza lo que se ve (éxito y error están descritos ahí).
6. **A dónde lleva:** No cambia de ruta; pone ?mes= con el mes de hoy.

#### Reintentar (presupuesto)

- **Qué botón es:** botón (Boton dentro de ErrorConReintento), definido en `frontend/web/src/components/presupuesto/SeccionPresupuesto.tsx:58`
- **Qué hace:** Vuelve a pedir la comparación presupuesto vs gasto del mes y la moneda.
- **Cuándo se ve o se bloquea:** Solo si la carga del presupuesto falló.

**Recorrido de los datos**

1. **En la pantalla:** clic → usePresupuestoMensual.reintentar → setIntento+1 → esqueleto «Cargando el presupuesto» → petición. Éxito: aparece la comparación y el botón Definir/Editar. Error: «No pudimos cargar tu presupuesto. Intenta de nuevo.» (o el mensaje de sin conexión) con el mismo botón.
2. **Qué manda y a dónde:** GET /api/suscripciones/presupuesto/?mes=YYYY-MM&moneda=XXX — getComparacionDePresupuesto (shared/src/api/presupuesto.ts)
3. **Llamada `GET /api/suscripciones/presupuesto/`**
   - **Capa compartida:** `getComparacionDePresupuesto()` en `shared/src/api/presupuesto.ts:69`. Sale con `urlBase` + ruta y, si la ruta es privada, con `Authorization: Bearer`.
   - **Gateway** (`gateway/app/proxy.py`): valida el token (firma, vencimiento y que la sesión siga activa); si no sirve responde 401 y no pasa. Quita el token, pone `X-Usuario-Id`, `X-Organizacion-Id`, `X-Rol`, `X-Sesion-Id` y `X-Correlation-ID`, y la reenvía a `subscriptions`.
   - **Servicio `subscriptions`:** `SubscriptionViewSet.presupuesto` en `services/subscriptions/app/views.py:841`. [Paso a paso](backend.md#ruta-get-api-suscripciones-presupuesto).
   - **Base de datos y otros:** lee `presupuesto`, `cobro`, `subscription` y `moneda`.
   - **Respuesta:** 200 con presupuesto, gasto real, gasto proyectado, total esperado, diferencia, porcentaje y `alerta_superado`.
4. **De vuelta en la pantalla:** la respuesta llega a la misma función del paso 1, que actualiza lo que se ve (éxito y error están descritos ahí).

#### «Definir presupuesto» (si no hay) / «Editar presupuesto» (si ya hay)

- **Qué botón es:** botón (Boton secundario), definido en `frontend/web/src/components/presupuesto/SeccionPresupuesto.tsx:70`
- **Qué hace:** Abre el formulario del monto del presupuesto de ese mes y moneda.
- **Cuándo se ve o se bloquea:** Solo con la comparación cargada (carga 'listo') y el formulario cerrado. Ícono + si no hay presupuesto, lápiz si lo hay. Justo después de guardar desaparece un momento, mientras se vuelve a pedir la comparación.

**Recorrido de los datos**

1. **En la pantalla:** clic → abrirEdicion (usePresupuestoMensual) → si la carga está lista, la edición pasa a 'abierta' y se borra el aviso de guardado → se monta FormularioDePresupuesto con el monto actual precargado y foco en el campo (autoFocus); el botón desaparece.
2. **Termina en el navegador:** no llama al backend.

#### Campo «Presupuesto de {mes} en {moneda}» (ayuda: «Solo números, sin separador de miles. Hasta 8 dígitos y 2 decimales.»)

- **Qué botón es:** campo de texto (CampoTexto, inputMode decimal), definido en `frontend/web/src/components/presupuesto/FormularioDePresupuesto.tsx:55`
- **Qué hace:** Recibe el monto del presupuesto que se va a guardar.
- **Cuándo se ve o se bloquea:** Visible con el formulario abierto. Llega con el monto guardado precargado, o vacío si no hay presupuesto. Deshabilitado mientras se guarda. El error (local o del servidor) se muestra bajo el campo.

**Recorrido de los datos**

1. **En la pantalla:** escribir → setTextoDelMonto y se borra el error de validación local. Enter envía el formulario (mismo recorrido que «Guardar»).
2. **Termina en el navegador:** no llama al backend. ninguna (la hace «Guardar»)

#### Guardar (formulario de presupuesto)

- **Qué botón es:** envío de formulario, definido en `frontend/web/src/components/presupuesto/FormularioDePresupuesto.tsx:70 (onSubmit en la línea 54)`
- **Qué hace:** Valida el monto y guarda (crea o reemplaza) el presupuesto del mes y la moneda que se están viendo.
- **Cuándo se ve o se bloquea:** Visible con el formulario abierto. Deshabilitado y con spinner mientras guarda. Un segundo envío del mismo mes y moneda mientras hay uno en curso se ignora. Si cambiaste de mes, moneda o sesión mientras viajaba, la respuesta no se muestra (el POST igual se envió).

**Recorrido de los datos**

1. **En la pantalla:** submit (clic o Enter) → guardar() → leerMontoEscrito; si es inválido muestra el error bajo el campo, devuelve el foco y no llama a la API → si es válido alGuardar(monto) → usePresupuestoMensual.guardar: edición 'guardando' (campo deshabilitado, spinner en el botón) → POST. Éxito: se cierra el formulario, aparece «Guardamos tu presupuesto de {mes}: {monto}.» (role=status) y se vuelve a pedir la comparación al servidor. Error: el formulario queda abierto con el mensaje junto al campo: sin conexión, 403 «No tienes permiso para guardar el presupuesto de esta organización.», 400 con el mensaje del campo que mande el servidor (monto, moneda o mes, en ese orden), o «No pudimos guardar tu presupuesto. Inténtalo de nuevo.».
2. **Qué manda y a dónde:** POST /api/suscripciones/presupuesto/ con {mes, moneda, monto} — guardarPresupuesto (shared/src/api/presupuesto.ts); luego GET /api/suscripciones/presupuesto/?mes=&moneda= — getComparacionDePresupuesto
3. **Llamada `POST /api/suscripciones/presupuesto/`**
   - **Capa compartida:** `guardarPresupuesto()` en `shared/src/api/presupuesto.ts:84`. Sale con `urlBase` + ruta y, si la ruta es privada, con `Authorization: Bearer`.
   - **Gateway** (`gateway/app/proxy.py`): valida el token (firma, vencimiento y que la sesión siga activa); si no sirve responde 401 y no pasa. Quita el token, pone `X-Usuario-Id`, `X-Organizacion-Id`, `X-Rol`, `X-Sesion-Id` y `X-Correlation-ID`, y la reenvía a `subscriptions`.
   - **Servicio `subscriptions`:** `SubscriptionViewSet.presupuesto` en `services/subscriptions/app/views.py:841`. [Paso a paso](backend.md#ruta-post-api-suscripciones-presupuesto).
   - **Base de datos y otros:** crea o actualiza una fila en `presupuesto`.
   - **Respuesta:** 200 con el presupuesto guardado. 400 con los errores por campo.
4. **Llamada `GET /api/suscripciones/presupuesto/`**
   - **Capa compartida:** `getComparacionDePresupuesto()` en `shared/src/api/presupuesto.ts:69`. Sale con `urlBase` + ruta y, si la ruta es privada, con `Authorization: Bearer`.
   - **Gateway** (`gateway/app/proxy.py`): valida el token (firma, vencimiento y que la sesión siga activa); si no sirve responde 401 y no pasa. Quita el token, pone `X-Usuario-Id`, `X-Organizacion-Id`, `X-Rol`, `X-Sesion-Id` y `X-Correlation-ID`, y la reenvía a `subscriptions`.
   - **Servicio `subscriptions`:** `SubscriptionViewSet.presupuesto` en `services/subscriptions/app/views.py:841`. [Paso a paso](backend.md#ruta-get-api-suscripciones-presupuesto).
   - **Base de datos y otros:** lee `presupuesto`, `cobro`, `subscription` y `moneda`.
   - **Respuesta:** 200 con presupuesto, gasto real, gasto proyectado, total esperado, diferencia, porcentaje y `alerta_superado`.
5. **De vuelta en la pantalla:** la respuesta llega a la misma función del paso 1, que actualiza lo que se ve (éxito y error están descritos ahí).

#### Cancelar (formulario de presupuesto)

- **Qué botón es:** botón (Boton sutil, type=button), definido en `frontend/web/src/components/presupuesto/FormularioDePresupuesto.tsx:73`
- **Qué hace:** Cierra el formulario sin guardar.
- **Cuándo se ve o se bloquea:** Visible con el formulario abierto. Deshabilitado mientras se guarda.

**Recorrido de los datos**

1. **En la pantalla:** clic → alCancelar = cancelarEdicion → edición 'cerrada' → vuelve el botón Definir/Editar presupuesto. Lo escrito se pierde.
2. **Termina en el navegador:** no llama al backend.

#### «Cobro anterior» (aria-label, flecha izquierda de «Próximo cobro»)

- **Qué botón es:** botón de ícono, definido en `frontend/web/src/components/Dashboard/TileProximo.tsx:70`
- **Qué hace:** Muestra el cobro programado anterior en la tarjeta.
- **Cuándo se ve o se bloquea:** Solo si hay al menos una suscripción en estado 'activo' con cobro hoy o futuro (si no, la tarjeta dice «No hay cobros programados.» y no hay flechas). Deshabilitado en el primero (indice === 0).

**Recorrido de los datos**

1. **En la pantalla:** clic → setIndice(max(0, i-1)) → cambian el arco, la fecha, el nombre, el monto y «N de M». Todo en memoria.
2. **Termina en el navegador:** no llama al backend.

#### {nombre de la suscripción} + {monto} (centro de «Próximo cobro»)

- **Qué botón es:** enlace (Link), definido en `frontend/web/src/components/Dashboard/TileProximo.tsx:79`
- **Qué hace:** Abre el detalle de la suscripción cuyo cobro se muestra.
- **Cuándo se ve o se bloquea:** Solo si hay cobros programados.

**Recorrido de los datos**

1. **En la pantalla:** clic → React Router navega al detalle.
2. **Termina en el navegador:** no llama al backend.
3. **A dónde lleva:** /suscripciones/{id}

#### «Cobro siguiente» (aria-label, flecha derecha de «Próximo cobro»)

- **Qué botón es:** botón de ícono, definido en `frontend/web/src/components/Dashboard/TileProximo.tsx:83`
- **Qué hace:** Muestra el cobro programado siguiente.
- **Cuándo se ve o se bloquea:** Solo si hay cobros programados. Deshabilitado en el último (indice >= proximos.length - 1).

**Recorrido de los datos**

1. **En la pantalla:** clic → setIndice(min(último, i+1)) → cambia la tarjeta. En memoria.
2. **Termina en el navegador:** no llama al backend.

#### Pestañas de categoría del hub: «Todas» + una por cada categoría presente (etiqueta del catálogo)

- **Qué botón es:** pestaña (button role=tab), definido en `frontend/web/src/components/Dashboard/TileHub.tsx:88`
- **Qué hace:** Filtra las suscripciones más grandes que rodean el ojo por categoría.
- **Cuándo se ve o se bloquea:** «Todas» siempre; las demás solo para categorías con suscripciones no canceladas en la moneda del panel. La activa lleva aria-selected. Nunca deshabilitadas. No se guarda en la URL y vuelve a «Todas» al cambiar la moneda del panel.

**Recorrido de los datos**

1. **En la pantalla:** clic → setPestana(valor) → se recalculan las hasta 6 suscripciones no canceladas de mayor equivalente mensual y el total del centro; las líneas se vuelven a dibujar. Si no hay ninguna: «Nada por acá» y «No hay suscripciones en esta categoría todavía.».
2. **Termina en el navegador:** no llama al backend.

#### Nodo del hub: {nombre} + {monto}{sufijo de frecuencia} (title «{nombre}: sin uso» si es fantasma)

- **Qué botón es:** enlace (Link), definido en `frontend/web/src/components/Dashboard/TileHub.tsx:139`
- **Qué hace:** Abre el detalle de esa suscripción.
- **Cuándo se ve o se bloquea:** Hasta 6 nodos (los de mayor gasto mensual equivalente de la pestaña elegida, sin canceladas).

**Recorrido de los datos**

1. **En la pantalla:** clic → navega al detalle.
2. **Termina en el navegador:** no llama al backend.
3. **A dónde lleva:** /suscripciones/{id}

#### Exportar CSV

- **Qué botón es:** botón (Boton secundario), definido en `frontend/web/src/components/Dashboard/TileHub.tsx:173 (manejador en frontend/web/src/pages/DashboardPage.tsx:109)`
- **Qué hace:** Descarga un CSV con las suscripciones de la moneda del panel, armado en el navegador.
- **Cuándo se ve o se bloquea:** Siempre visible y habilitado con el Panel cargado, incluso sin suscripciones (bajaría solo el encabezado). Exporta todas las de la moneda, no solo las de la pestaña ni las 6 visibles; incluye canceladas.

**Recorrido de los datos**

1. **En la pantalla:** clic → alExportar → descargarSuscripcionesCsv(delPanel, `suscripciones-{MONEDA}.csv`, catálogos) (frontend/web/src/utils/exportarCsv.ts:25) → arma un Blob con columnas nombre, monto, moneda, frecuencia, fecha_proximo_cobro, categoria, estado, categoria_nombre, moneda_nombre → crea un <a download> y lo pulsa. No muestra aviso de éxito ni de error.
2. **Termina en el navegador:** no llama al backend. ninguna (no llama al servidor; usa las suscripciones ya cargadas)

#### Ver todas

- **Qué botón es:** enlace (BotonEnlace), definido en `frontend/web/src/components/Dashboard/TileHub.tsx:176`
- **Qué hace:** Lleva al listado completo de suscripciones.
- **Cuándo se ve o se bloquea:** Siempre visible con el Panel cargado.

**Recorrido de los datos**

1. **En la pantalla:** clic → navega a /home (Homepage).
2. **Termina en el navegador:** no llama al backend.
3. **A dónde lleva:** /home

#### Fila de «Sin uso»: {nombre} · {monto}{sufijo de frecuencia} sigue cobrando (title = nombre)

- **Qué botón es:** enlace (Link), definido en `frontend/web/src/components/Dashboard/TileListas.tsx:36`
- **Qué hace:** Abre el detalle de la suscripción sin uso.
- **Cuándo se ve o se bloquea:** Una fila por suscripción en estado 'fantasma' de la moneda del panel. Sin ninguna: «Ninguna. Todo lo que pagas se usa.». El interruptor que se ve a la derecha es decorativo (span aria-hidden).

**Recorrido de los datos**

1. **En la pantalla:** clic → navega al detalle.
2. **Termina en el navegador:** no llama al backend.
3. **A dónde lleva:** /suscripciones/{id}

#### Fila de «Pruebas gratis»: {nombre} · {monto o «Gratis»} · cuándo termina (title = nombre)

- **Qué botón es:** enlace (Link), definido en `frontend/web/src/components/Dashboard/TileListas.tsx:91`
- **Qué hace:** Abre el detalle de la suscripción en prueba.
- **Cuándo se ve o se bloquea:** Una fila por suscripción en estado 'prueba', ordenadas por fin de prueba (o próximo cobro si no trae fin_prueba). Sin ninguna: «No tienes pruebas gratis en curso.». El interruptor es decorativo.

**Recorrido de los datos**

1. **En la pantalla:** clic → navega al detalle.
2. **Termina en el navegador:** no llama al backend.
3. **A dónde lleva:** /suscripciones/{id}

### Calendario (vista Mes)

- **Ruta de la web:** /calendario
- **Archivo:** frontend/web/src/pages/CalendarioPage.tsx

**Archivos que arman esta pantalla:** `pages/CalendarioPage.tsx`, `components/calendario/CuadriculaMes.tsx`, `components/calendario/DetalleDia.tsx`, `components/calendario/NavegacionMes.tsx`, `components/calendario/presentacion.ts`, `components/Spinner.tsx`, `hooks/useCobrosDelMes.ts`, `hooks/useMesEnUrl.ts`, `utils/calendario.ts`, `components/calendario/ListaCobros.tsx`, `components/calendario/rutas.ts`, `utils/mensajes.ts`

**De dónde salen los datos**

| Dato o llamada | De dónde sale | Función que lo trae | Dónde se usa |
|---|---|---|---|
| GET `/api/suscripciones/calendario-cobros/` | servicio `subscriptions` | `getCobrosDelMes()` · shared/src/api/calendario.ts:26 | `hooks/useCobrosDelMes.ts:28` |
| parámetro `?mes=` de la URL | la barra de direcciones (React Router) | — | `hooks/useMesEnUrl.ts:15` |

**Variables**

| Variable | Qué es | Valor inicial | Dónde se define | Quién la cambia |
|---|---|---|---|---|
| `hoy` | estado (useState) | () => fechaATexto(new Date()) | `pages/CalendarioPage.tsx:27` | no tiene función para cambiarla |
| `elegido` | estado (useState) | hoy | `pages/CalendarioPage.tsx:34` | `setElegido` en líneas 41 |
| `{ mes, irAMes }` | viene del hook o contexto `useMesEnUrl` | lo entrega `useMesEnUrl` | `pages/CalendarioPage.tsx:28` | la cambia `useMesEnUrl` por dentro |
| `{ anio, mes: indiceMes } = partesDeMes(mes); const { estado, reintentar }` | viene del hook o contexto `useCobrosDelMes` | lo entrega `useCobrosDelMes` | `pages/CalendarioPage.tsx:29` | la cambia `useCobrosDelMes` por dentro |
| `enfocado` | estado (useState) | null | `components/calendario/CuadriculaMes.tsx:60` | `setEnfocado` en líneas 95, 132, 134 |
| `cuadricula` | referencia (useRef) | null | `components/calendario/CuadriculaMes.tsx:63` | no se asigna aquí (la llena React o un hijo) |
| `focoPendiente` | referencia (useRef) | null | `components/calendario/CuadriculaMes.tsx:67` | `.current` asignado en líneas 72, 94 |
| `semanas` | derivada (useMemo) | se calcula | `components/calendario/CuadriculaMes.tsx:46` | se recalcula sola cuando cambian sus dependencias |
| `cortos` | derivada (useMemo) | se calcula | `components/calendario/CuadriculaMes.tsx:47` | se recalcula sola cuando cambian sus dependencias |
| `largos` | derivada (useMemo) | se calcula | `components/calendario/CuadriculaMes.tsx:48` | se recalcula sola cuando cambian sus dependencias |
| `cobrosPorDia` | derivada (useMemo) | se calcula | `components/calendario/CuadriculaMes.tsx:50` | se recalcula sola cuando cambian sus dependencias |
| `dias` | derivada (useMemo) | se calcula | `components/calendario/CuadriculaMes.tsx:56` | se recalcula sola cuando cambian sus dependencias |
| `DESPLAZAMIENTO` | constante del archivo | { ArrowLeft: -1, ArrowRight: 1, ArrowUp: -7, ArrowDown: 7 } | `components/calendario/CuadriculaMes.tsx:27` | fija en el código |
| `MESES_POR_TECLA` | constante del archivo | { PageUp: -1, PageDown: 1 } | `components/calendario/CuadriculaMes.tsx:28` | fija en el código |
| `VISIBLES_POR_DIA` | constante del archivo | 2 | `components/calendario/CuadriculaMes.tsx:31` | fija en el código |
| `anio, mes, hoy, seleccionado, onSeleccionar, cobros, onCambiarMes` | props (`CuadriculaMesProps`) | las pasa el componente que lo monta | `components/calendario/CuadriculaMes.tsx:7` | las cambia el componente padre |
| `fecha, cobros, error` | props (`DetalleDiaProps`) | las pasa el componente que lo monta | `components/calendario/DetalleDia.tsx:7` | las cambia el componente padre |
| `mes, vista, onIrAMes, onHoy` | props (`NavegacionMesProps`) | las pasa el componente que lo monta | `components/calendario/NavegacionMes.tsx:14` | las cambia el componente padre |
| `PRESENTACION_TIPO` | constante del archivo | (objeto; ver el código) | `components/calendario/presentacion.ts:10` | fija en el código |
| `size, etiqueta, decorativo` | props (`Props`) | las pasa el componente que lo monta | `components/Spinner.tsx:3` | las cambia el componente padre |
| `intento` | estado (useState) | 0 | `hooks/useCobrosDelMes.ts:23` | `setIntento` en líneas 42 |
| `MENSAJE_ERROR` | constante del archivo | 'No pudimos cargar tus cobros. Intenta de nuevo.' | `hooks/useCobrosDelMes.ts:5` | fija en el código |
| `parametros` | parámetros de la URL (useSearchParams) | claves leídas aquí: `?mes=` | `hooks/useMesEnUrl.ts:15` | `setParametros` en líneas 21 |
| `RUTA_CALENDARIO` | constante del archivo | '/calendario' | `components/calendario/rutas.ts:2` | fija en el código |
| `RUTA_AGENDA` | constante del archivo | '/calendario/agenda' | `components/calendario/rutas.ts:3` | fija en el código |
| `MENSAJE_SIN_RED` | constante del archivo | 'No pudimos conectar con el servidor. Revisa tu conexión e inténtalo … | `utils/mensajes.ts:7` | fija en el código |

**Controles**

#### aria-label «Mes anterior: {mes de año}»

- **Qué botón es:** botón de ícono, definido en `frontend/web/src/components/calendario/NavegacionMes.tsx:39`
- **Qué hace:** Muestra el mes anterior.
- **Cuándo se ve o se bloquea:** Siempre visible, nunca deshabilitado; sin tope.

**Recorrido de los datos**

1. **En la pantalla:** clic → onIrAMes(anterior) = irAMes (useMesEnUrl) → cambia ?mes= → useCobrosDelMes pone 'cargando' (spinner «Cargando tus cobros»; la cuadrícula del mes nuevo queda a la vista sin cobros y el detalle dice «Cargando cobros…») → petición. Éxito: los cobros aparecen en sus días (o «No hay cobros en {mes}.») y el detalle muestra el último día que elegiste si es de ese mes; si no, hoy si es de ese mes; si no, el día 1. Error: mensaje con «Reintentar» y el detalle dice «No pudimos cargar los cobros de este mes.».
2. **Qué manda y a dónde:** GET /api/suscripciones/calendario-cobros/?mes=YYYY-MM — getCobrosDelMes (shared/src/api/calendario.ts), vía useCobrosDelMes
3. **Llamada `GET /api/suscripciones/calendario-cobros/`**
   - **Capa compartida:** `getCobrosDelMes()` en `shared/src/api/calendario.ts:26`. Sale con `urlBase` + ruta y, si la ruta es privada, con `Authorization: Bearer`.
   - **Gateway** (`gateway/app/proxy.py`): valida el token (firma, vencimiento y que la sesión siga activa); si no sirve responde 401 y no pasa. Quita el token, pone `X-Usuario-Id`, `X-Organizacion-Id`, `X-Rol`, `X-Sesion-Id` y `X-Correlation-ID`, y la reenvía a `subscriptions`.
   - **Servicio `subscriptions`:** `SubscriptionViewSet.calendario_cobros` en `services/subscriptions/app/views.py:599`. [Paso a paso](backend.md#ruta-get-api-suscripciones-calendario-cobros).
   - **Base de datos y otros:** lee `cobro` y `subscription`.
   - **Respuesta:** 200 con la lista de cobros; cada uno dice si es `confirmado` o `proyectado`.
4. **De vuelta en la pantalla:** la respuesta llega a la misma función del paso 1, que actualiza lo que se ve (éxito y error están descritos ahí).
5. **A dónde lleva:** No cambia de ruta; escribe ?mes=YYYY-MM en /calendario.

#### Hoy

- **Qué botón es:** botón (Boton secundario), definido en `frontend/web/src/components/calendario/NavegacionMes.tsx:47 (manejador irAHoy en frontend/web/src/pages/CalendarioPage.tsx:40)`
- **Qué hace:** Vuelve al mes de hoy y deja elegido el día de hoy.
- **Cuándo se ve o se bloquea:** Siempre visible y habilitado, también si ya estás en el mes de hoy (ahí solo vuelve a elegir el día de hoy). «Hoy» es la fecha con que se abrió la página.

**Recorrido de los datos**

1. **En la pantalla:** clic → irAHoy → setElegido(hoy) + irAMes(mesDeFecha(hoy)) → si estabas en otro mes se piden los cobros; el detalle pasa al día de hoy.
2. **Qué manda y a dónde:** GET /api/suscripciones/calendario-cobros/?mes=YYYY-MM (getCobrosDelMes) solo si el mes cambia
3. **Llamada `GET /api/suscripciones/calendario-cobros/`**
   - **Capa compartida:** `getCobrosDelMes()` en `shared/src/api/calendario.ts:26`. Sale con `urlBase` + ruta y, si la ruta es privada, con `Authorization: Bearer`.
   - **Gateway** (`gateway/app/proxy.py`): valida el token (firma, vencimiento y que la sesión siga activa); si no sirve responde 401 y no pasa. Quita el token, pone `X-Usuario-Id`, `X-Organizacion-Id`, `X-Rol`, `X-Sesion-Id` y `X-Correlation-ID`, y la reenvía a `subscriptions`.
   - **Servicio `subscriptions`:** `SubscriptionViewSet.calendario_cobros` en `services/subscriptions/app/views.py:599`. [Paso a paso](backend.md#ruta-get-api-suscripciones-calendario-cobros).
   - **Base de datos y otros:** lee `cobro` y `subscription`.
   - **Respuesta:** 200 con la lista de cobros; cada uno dice si es `confirmado` o `proyectado`.
4. **De vuelta en la pantalla:** la respuesta llega a la misma función del paso 1, que actualiza lo que se ve (éxito y error están descritos ahí).
5. **A dónde lleva:** No cambia de ruta; pone ?mes= con el mes actual (lo escribe en la URL aunque ya estés en ese mes).

#### aria-label «Mes siguiente: {mes de año}»

- **Qué botón es:** botón de ícono, definido en `frontend/web/src/components/calendario/NavegacionMes.tsx:50`
- **Qué hace:** Muestra el mes siguiente.
- **Cuándo se ve o se bloquea:** Siempre visible, nunca deshabilitado.

**Recorrido de los datos**

1. **En la pantalla:** clic → onIrAMes(siguiente) → igual que «Mes anterior».
2. **Qué manda y a dónde:** GET /api/suscripciones/calendario-cobros/?mes=YYYY-MM — getCobrosDelMes
3. **Llamada `GET /api/suscripciones/calendario-cobros/`**
   - **Capa compartida:** `getCobrosDelMes()` en `shared/src/api/calendario.ts:26`. Sale con `urlBase` + ruta y, si la ruta es privada, con `Authorization: Bearer`.
   - **Gateway** (`gateway/app/proxy.py`): valida el token (firma, vencimiento y que la sesión siga activa); si no sirve responde 401 y no pasa. Quita el token, pone `X-Usuario-Id`, `X-Organizacion-Id`, `X-Rol`, `X-Sesion-Id` y `X-Correlation-ID`, y la reenvía a `subscriptions`.
   - **Servicio `subscriptions`:** `SubscriptionViewSet.calendario_cobros` en `services/subscriptions/app/views.py:599`. [Paso a paso](backend.md#ruta-get-api-suscripciones-calendario-cobros).
   - **Base de datos y otros:** lee `cobro` y `subscription`.
   - **Respuesta:** 200 con la lista de cobros; cada uno dice si es `confirmado` o `proyectado`.
4. **De vuelta en la pantalla:** la respuesta llega a la misma función del paso 1, que actualiza lo que se ve (éxito y error están descritos ahí).
5. **A dónde lleva:** No cambia de ruta; escribe ?mes=YYYY-MM.

#### Mes

- **Qué botón es:** enlace (Link, cambio de vista), definido en `frontend/web/src/components/calendario/NavegacionMes.tsx:60`
- **Qué hace:** Va a la vista de cuadrícula conservando el mes.
- **Cuándo se ve o se bloquea:** Siempre visible. Marcado como página actual en esta vista.

**Recorrido de los datos**

1. **En la pantalla:** clic → navega; en /calendario ya es la vista actual (aria-current=page) y no cambia nada visible salvo dejar la URL con solo ?mes=.
2. **Qué manda y a dónde:** ninguna directa (la página destino pide GET /api/suscripciones/calendario-cobros/?mes=)
3. **Llamada `GET /api/suscripciones/calendario-cobros/`**
   - **Capa compartida:** `getCobrosDelMes()` en `shared/src/api/calendario.ts:26`. Sale con `urlBase` + ruta y, si la ruta es privada, con `Authorization: Bearer`.
   - **Gateway** (`gateway/app/proxy.py`): valida el token (firma, vencimiento y que la sesión siga activa); si no sirve responde 401 y no pasa. Quita el token, pone `X-Usuario-Id`, `X-Organizacion-Id`, `X-Rol`, `X-Sesion-Id` y `X-Correlation-ID`, y la reenvía a `subscriptions`.
   - **Servicio `subscriptions`:** `SubscriptionViewSet.calendario_cobros` en `services/subscriptions/app/views.py:599`. [Paso a paso](backend.md#ruta-get-api-suscripciones-calendario-cobros).
   - **Base de datos y otros:** lee `cobro` y `subscription`.
   - **Respuesta:** 200 con la lista de cobros; cada uno dice si es `confirmado` o `proyectado`.
4. **De vuelta en la pantalla:** la respuesta llega a la misma función del paso 1, que actualiza lo que se ve (éxito y error están descritos ahí).
5. **A dónde lleva:** /calendario?mes=YYYY-MM

#### Agenda

- **Qué botón es:** enlace (Link, cambio de vista), definido en `frontend/web/src/components/calendario/NavegacionMes.tsx:67`
- **Qué hace:** Pasa a la vista de lista (Agenda) del mismo mes.
- **Cuándo se ve o se bloquea:** Siempre visible.

**Recorrido de los datos**

1. **En la pantalla:** clic → React Router monta AgendaPage con el mismo mes → se piden otra vez los cobros (no hay caché entre vistas).
2. **Qué manda y a dónde:** ninguna directa (AgendaPage monta useCobrosDelMes y pide GET /api/suscripciones/calendario-cobros/?mes=)
3. **Llamada `GET /api/suscripciones/calendario-cobros/`**
   - **Capa compartida:** `getCobrosDelMes()` en `shared/src/api/calendario.ts:26`. Sale con `urlBase` + ruta y, si la ruta es privada, con `Authorization: Bearer`.
   - **Gateway** (`gateway/app/proxy.py`): valida el token (firma, vencimiento y que la sesión siga activa); si no sirve responde 401 y no pasa. Quita el token, pone `X-Usuario-Id`, `X-Organizacion-Id`, `X-Rol`, `X-Sesion-Id` y `X-Correlation-ID`, y la reenvía a `subscriptions`.
   - **Servicio `subscriptions`:** `SubscriptionViewSet.calendario_cobros` en `services/subscriptions/app/views.py:599`. [Paso a paso](backend.md#ruta-get-api-suscripciones-calendario-cobros).
   - **Base de datos y otros:** lee `cobro` y `subscription`.
   - **Respuesta:** 200 con la lista de cobros; cada uno dice si es `confirmado` o `proyectado`.
4. **De vuelta en la pantalla:** la respuesta llega a la misma función del paso 1, que actualiza lo que se ve (éxito y error están descritos ahí).
5. **A dónde lleva:** /calendario/agenda?mes=YYYY-MM

#### Reintentar (cobros del mes)

- **Qué botón es:** botón (Boton dentro de ErrorConReintento), definido en `frontend/web/src/pages/CalendarioPage.tsx:56`
- **Qué hace:** Vuelve a pedir los cobros del mes.
- **Cuándo se ve o se bloquea:** Solo si la carga falló.

**Recorrido de los datos**

1. **En la pantalla:** clic → useCobrosDelMes.reintentar → setIntento+1 → 'cargando' → petición. Éxito: cobros en la cuadrícula y detalle del día. Error: «No pudimos cargar tus cobros. Intenta de nuevo.» o el mensaje de sin conexión, con el mismo botón.
2. **Qué manda y a dónde:** GET /api/suscripciones/calendario-cobros/?mes=YYYY-MM — getCobrosDelMes
3. **Llamada `GET /api/suscripciones/calendario-cobros/`**
   - **Capa compartida:** `getCobrosDelMes()` en `shared/src/api/calendario.ts:26`. Sale con `urlBase` + ruta y, si la ruta es privada, con `Authorization: Bearer`.
   - **Gateway** (`gateway/app/proxy.py`): valida el token (firma, vencimiento y que la sesión siga activa); si no sirve responde 401 y no pasa. Quita el token, pone `X-Usuario-Id`, `X-Organizacion-Id`, `X-Rol`, `X-Sesion-Id` y `X-Correlation-ID`, y la reenvía a `subscriptions`.
   - **Servicio `subscriptions`:** `SubscriptionViewSet.calendario_cobros` en `services/subscriptions/app/views.py:599`. [Paso a paso](backend.md#ruta-get-api-suscripciones-calendario-cobros).
   - **Base de datos y otros:** lee `cobro` y `subscription`.
   - **Respuesta:** 200 con la lista de cobros; cada uno dice si es `confirmado` o `proyectado`.
4. **De vuelta en la pantalla:** la respuesta llega a la misma función del paso 1, que actualiza lo que se ve (éxito y error están descritos ahí).

#### Día de la cuadrícula: número del día. aria-label según el caso: «{fecha larga}» mientras carga o si falló; «{fecha larga}, sin cobros»; «{fecha larga}, 1 cobro|N cobros: {descripción de cada cobro separada por ;}»

- **Qué botón es:** botón (dentro de celda role=gridcell), definido en `frontend/web/src/components/calendario/CuadriculaMes.tsx:140`
- **Qué hace:** Elige ese día y muestra sus cobros en el panel de detalle. Con teclado: flechas ±1 día/±1 semana, Inicio/Fin al borde de la semana dentro del mes, RePág/AvPág ±1 mes.
- **Cuándo se ve o se bloquea:** Un botón por cada día del mes; nunca deshabilitado, tampoco mientras cargan los cobros. Hoy lleva aria-current=date; el elegido, aria-selected en su celda. Solo uno recibe Tab (tabindex móvil). En la casilla caben 2 cobros y el resto va como «+N más»; en celular solo el número de cobros.

**Recorrido de los datos**

1. **En la pantalla:** clic → alHacerClic → setEnfocado + onSeleccionar(fecha) = setElegido → el panel DetalleDia cambia a ese día (título, «N cobros», lista y «Total del día» por moneda, o «Este día no tiene cobros confirmados ni previstos.»). Tecla → alTeclear → mueve el foco al día destino; si es de otro mes, cambia el mes y el foco llega cuando se dibuja. Moverse con flechas solo mueve el foco: el día elegido cambia recién con Enter/Espacio/clic.
2. **Qué manda y a dónde:** ninguna con clic. GET /api/suscripciones/calendario-cobros/?mes=YYYY-MM (getCobrosDelMes) solo cuando el teclado cruza a otro mes.
3. **Llamada `GET /api/suscripciones/calendario-cobros/`**
   - **Capa compartida:** `getCobrosDelMes()` en `shared/src/api/calendario.ts:26`. Sale con `urlBase` + ruta y, si la ruta es privada, con `Authorization: Bearer`.
   - **Gateway** (`gateway/app/proxy.py`): valida el token (firma, vencimiento y que la sesión siga activa); si no sirve responde 401 y no pasa. Quita el token, pone `X-Usuario-Id`, `X-Organizacion-Id`, `X-Rol`, `X-Sesion-Id` y `X-Correlation-ID`, y la reenvía a `subscriptions`.
   - **Servicio `subscriptions`:** `SubscriptionViewSet.calendario_cobros` en `services/subscriptions/app/views.py:599`. [Paso a paso](backend.md#ruta-get-api-suscripciones-calendario-cobros).
   - **Base de datos y otros:** lee `cobro` y `subscription`.
   - **Respuesta:** 200 con la lista de cobros; cada uno dice si es `confirmado` o `proyectado`.
4. **De vuelta en la pantalla:** la respuesta llega a la misma función del paso 1, que actualiza lo que se ve (éxito y error están descritos ahí).
5. **A dónde lleva:** No navega con clic. Con teclado, si el destino cae en otro mes, cambia ?mes= (onCambiarMes → irAMes).

#### {servicio} (fila de cobro en el detalle del día)

- **Qué botón es:** enlace (Link), definido en `frontend/web/src/components/calendario/ListaCobros.tsx:19`
- **Qué hace:** Abre el detalle de la suscripción de ese cobro.
- **Cuándo se ve o se bloquea:** Una fila por cobro del día elegido; solo con el mes cargado y el día con cobros.

**Recorrido de los datos**

1. **En la pantalla:** clic → navega al detalle.
2. **Termina en el navegador:** no llama al backend.
3. **A dónde lleva:** /suscripciones/{suscripcion_id}

### Calendario (vista Agenda)

- **Ruta de la web:** /calendario/agenda
- **Archivo:** frontend/web/src/pages/AgendaPage.tsx

**Archivos que arman esta pantalla:** `pages/AgendaPage.tsx`, `components/calendario/ListaCobros.tsx`, `components/calendario/NavegacionMes.tsx`, `components/Spinner.tsx`, `hooks/useCobrosDelMes.ts`, `hooks/useMesEnUrl.ts`, `utils/calendario.ts`, `components/calendario/presentacion.ts`, `components/calendario/rutas.ts`, `utils/mensajes.ts`

**De dónde salen los datos**

| Dato o llamada | De dónde sale | Función que lo trae | Dónde se usa |
|---|---|---|---|
| GET `/api/suscripciones/calendario-cobros/` | servicio `subscriptions` | `getCobrosDelMes()` · shared/src/api/calendario.ts:26 | `hooks/useCobrosDelMes.ts:28` |
| parámetro `?mes=` de la URL | la barra de direcciones (React Router) | — | `hooks/useMesEnUrl.ts:15` |

**Variables**

| Variable | Qué es | Valor inicial | Dónde se define | Quién la cambia |
|---|---|---|---|---|
| `hoy` | estado (useState) | () => fechaATexto(new Date()) | `pages/AgendaPage.tsx:35` | no tiene función para cambiarla |
| `grupos` | derivada (useMemo) | se calcula | `pages/AgendaPage.tsx:39` | se recalcula sola cuando cambian sus dependencias |
| `{ mes, irAMes }` | viene del hook o contexto `useMesEnUrl` | lo entrega `useMesEnUrl` | `pages/AgendaPage.tsx:36` | la cambia `useMesEnUrl` por dentro |
| `{ anio, mes: indiceMes } = partesDeMes(mes); const { estado, reintentar }` | viene del hook o contexto `useCobrosDelMes` | lo entrega `useCobrosDelMes` | `pages/AgendaPage.tsx:37` | la cambia `useCobrosDelMes` por dentro |
| `mes, vista, onIrAMes, onHoy` | props (`NavegacionMesProps`) | las pasa el componente que lo monta | `components/calendario/NavegacionMes.tsx:14` | las cambia el componente padre |
| `size, etiqueta, decorativo` | props (`Props`) | las pasa el componente que lo monta | `components/Spinner.tsx:3` | las cambia el componente padre |
| `intento` | estado (useState) | 0 | `hooks/useCobrosDelMes.ts:23` | `setIntento` en líneas 42 |
| `MENSAJE_ERROR` | constante del archivo | 'No pudimos cargar tus cobros. Intenta de nuevo.' | `hooks/useCobrosDelMes.ts:5` | fija en el código |
| `parametros` | parámetros de la URL (useSearchParams) | claves leídas aquí: `?mes=` | `hooks/useMesEnUrl.ts:15` | `setParametros` en líneas 21 |
| `PRESENTACION_TIPO` | constante del archivo | (objeto; ver el código) | `components/calendario/presentacion.ts:10` | fija en el código |
| `RUTA_CALENDARIO` | constante del archivo | '/calendario' | `components/calendario/rutas.ts:2` | fija en el código |
| `RUTA_AGENDA` | constante del archivo | '/calendario/agenda' | `components/calendario/rutas.ts:3` | fija en el código |
| `MENSAJE_SIN_RED` | constante del archivo | 'No pudimos conectar con el servidor. Revisa tu conexión e inténtalo … | `utils/mensajes.ts:7` | fija en el código |

**Controles**

#### aria-label «Mes anterior: {mes de año}»

- **Qué botón es:** botón de ícono, definido en `frontend/web/src/components/calendario/NavegacionMes.tsx:39`
- **Qué hace:** Muestra la agenda del mes anterior.
- **Cuándo se ve o se bloquea:** Siempre visible, nunca deshabilitado.

**Recorrido de los datos**

1. **En la pantalla:** clic → irAMes(anterior) → 'cargando' (spinner «Cargando tus cobros») → petición. Éxito: «Total del mes» por moneda y la lista agrupada por día. Sin cobros: «No hay cobros en {mes}.». Error: mensaje con «Reintentar».
2. **Qué manda y a dónde:** GET /api/suscripciones/calendario-cobros/?mes=YYYY-MM — getCobrosDelMes (shared/src/api/calendario.ts), vía useCobrosDelMes
3. **Llamada `GET /api/suscripciones/calendario-cobros/`**
   - **Capa compartida:** `getCobrosDelMes()` en `shared/src/api/calendario.ts:26`. Sale con `urlBase` + ruta y, si la ruta es privada, con `Authorization: Bearer`.
   - **Gateway** (`gateway/app/proxy.py`): valida el token (firma, vencimiento y que la sesión siga activa); si no sirve responde 401 y no pasa. Quita el token, pone `X-Usuario-Id`, `X-Organizacion-Id`, `X-Rol`, `X-Sesion-Id` y `X-Correlation-ID`, y la reenvía a `subscriptions`.
   - **Servicio `subscriptions`:** `SubscriptionViewSet.calendario_cobros` en `services/subscriptions/app/views.py:599`. [Paso a paso](backend.md#ruta-get-api-suscripciones-calendario-cobros).
   - **Base de datos y otros:** lee `cobro` y `subscription`.
   - **Respuesta:** 200 con la lista de cobros; cada uno dice si es `confirmado` o `proyectado`.
4. **De vuelta en la pantalla:** la respuesta llega a la misma función del paso 1, que actualiza lo que se ve (éxito y error están descritos ahí).
5. **A dónde lleva:** No cambia de ruta; escribe ?mes=YYYY-MM en /calendario/agenda.

#### Hoy

- **Qué botón es:** botón (Boton secundario), definido en `frontend/web/src/components/calendario/NavegacionMes.tsx:47 (manejador en frontend/web/src/pages/AgendaPage.tsx:43)`
- **Qué hace:** Vuelve al mes de hoy.
- **Cuándo se ve o se bloquea:** Siempre visible y habilitado.

**Recorrido de los datos**

1. **En la pantalla:** clic → irAMes(mesDeFecha(hoy)) → recarga si estabas en otro mes. No desplaza la lista hasta el día de hoy; solo cambia el mes.
2. **Qué manda y a dónde:** GET /api/suscripciones/calendario-cobros/?mes=YYYY-MM (getCobrosDelMes) si el mes cambia
3. **Llamada `GET /api/suscripciones/calendario-cobros/`**
   - **Capa compartida:** `getCobrosDelMes()` en `shared/src/api/calendario.ts:26`. Sale con `urlBase` + ruta y, si la ruta es privada, con `Authorization: Bearer`.
   - **Gateway** (`gateway/app/proxy.py`): valida el token (firma, vencimiento y que la sesión siga activa); si no sirve responde 401 y no pasa. Quita el token, pone `X-Usuario-Id`, `X-Organizacion-Id`, `X-Rol`, `X-Sesion-Id` y `X-Correlation-ID`, y la reenvía a `subscriptions`.
   - **Servicio `subscriptions`:** `SubscriptionViewSet.calendario_cobros` en `services/subscriptions/app/views.py:599`. [Paso a paso](backend.md#ruta-get-api-suscripciones-calendario-cobros).
   - **Base de datos y otros:** lee `cobro` y `subscription`.
   - **Respuesta:** 200 con la lista de cobros; cada uno dice si es `confirmado` o `proyectado`.
4. **De vuelta en la pantalla:** la respuesta llega a la misma función del paso 1, que actualiza lo que se ve (éxito y error están descritos ahí).
5. **A dónde lleva:** No cambia de ruta; pone ?mes= con el mes actual.

#### aria-label «Mes siguiente: {mes de año}»

- **Qué botón es:** botón de ícono, definido en `frontend/web/src/components/calendario/NavegacionMes.tsx:50`
- **Qué hace:** Muestra la agenda del mes siguiente.
- **Cuándo se ve o se bloquea:** Siempre visible, nunca deshabilitado.

**Recorrido de los datos**

1. **En la pantalla:** clic → irAMes(siguiente) → igual que «Mes anterior».
2. **Qué manda y a dónde:** GET /api/suscripciones/calendario-cobros/?mes=YYYY-MM — getCobrosDelMes
3. **Llamada `GET /api/suscripciones/calendario-cobros/`**
   - **Capa compartida:** `getCobrosDelMes()` en `shared/src/api/calendario.ts:26`. Sale con `urlBase` + ruta y, si la ruta es privada, con `Authorization: Bearer`.
   - **Gateway** (`gateway/app/proxy.py`): valida el token (firma, vencimiento y que la sesión siga activa); si no sirve responde 401 y no pasa. Quita el token, pone `X-Usuario-Id`, `X-Organizacion-Id`, `X-Rol`, `X-Sesion-Id` y `X-Correlation-ID`, y la reenvía a `subscriptions`.
   - **Servicio `subscriptions`:** `SubscriptionViewSet.calendario_cobros` en `services/subscriptions/app/views.py:599`. [Paso a paso](backend.md#ruta-get-api-suscripciones-calendario-cobros).
   - **Base de datos y otros:** lee `cobro` y `subscription`.
   - **Respuesta:** 200 con la lista de cobros; cada uno dice si es `confirmado` o `proyectado`.
4. **De vuelta en la pantalla:** la respuesta llega a la misma función del paso 1, que actualiza lo que se ve (éxito y error están descritos ahí).
5. **A dónde lleva:** No cambia de ruta; escribe ?mes=YYYY-MM.

#### Mes

- **Qué botón es:** enlace (Link, cambio de vista), definido en `frontend/web/src/components/calendario/NavegacionMes.tsx:60`
- **Qué hace:** Pasa a la vista de cuadrícula del mismo mes.
- **Cuándo se ve o se bloquea:** Siempre visible.

**Recorrido de los datos**

1. **En la pantalla:** clic → monta CalendarioPage con el mismo mes y se piden otra vez los cobros.
2. **Qué manda y a dónde:** ninguna directa (CalendarioPage pide GET /api/suscripciones/calendario-cobros/?mes=)
3. **Llamada `GET /api/suscripciones/calendario-cobros/`**
   - **Capa compartida:** `getCobrosDelMes()` en `shared/src/api/calendario.ts:26`. Sale con `urlBase` + ruta y, si la ruta es privada, con `Authorization: Bearer`.
   - **Gateway** (`gateway/app/proxy.py`): valida el token (firma, vencimiento y que la sesión siga activa); si no sirve responde 401 y no pasa. Quita el token, pone `X-Usuario-Id`, `X-Organizacion-Id`, `X-Rol`, `X-Sesion-Id` y `X-Correlation-ID`, y la reenvía a `subscriptions`.
   - **Servicio `subscriptions`:** `SubscriptionViewSet.calendario_cobros` en `services/subscriptions/app/views.py:599`. [Paso a paso](backend.md#ruta-get-api-suscripciones-calendario-cobros).
   - **Base de datos y otros:** lee `cobro` y `subscription`.
   - **Respuesta:** 200 con la lista de cobros; cada uno dice si es `confirmado` o `proyectado`.
4. **De vuelta en la pantalla:** la respuesta llega a la misma función del paso 1, que actualiza lo que se ve (éxito y error están descritos ahí).
5. **A dónde lleva:** /calendario?mes=YYYY-MM

#### Agenda

- **Qué botón es:** enlace (Link, cambio de vista), definido en `frontend/web/src/components/calendario/NavegacionMes.tsx:67`
- **Qué hace:** Es la vista actual; conserva el mes.
- **Cuándo se ve o se bloquea:** Siempre visible; marcado como página actual.

**Recorrido de los datos**

1. **En la pantalla:** clic → misma página (aria-current=page).
2. **Termina en el navegador:** no llama al backend.
3. **A dónde lleva:** /calendario/agenda?mes=YYYY-MM

#### Reintentar (cobros del mes)

- **Qué botón es:** botón (Boton dentro de ErrorConReintento), definido en `frontend/web/src/pages/AgendaPage.tsx:51`
- **Qué hace:** Vuelve a pedir los cobros del mes.
- **Cuándo se ve o se bloquea:** Solo si la carga falló.

**Recorrido de los datos**

1. **En la pantalla:** clic → useCobrosDelMes.reintentar → 'cargando' → petición. Éxito: la lista. Error: «No pudimos cargar tus cobros. Intenta de nuevo.» o el de sin conexión, con el mismo botón.
2. **Qué manda y a dónde:** GET /api/suscripciones/calendario-cobros/?mes=YYYY-MM — getCobrosDelMes
3. **Llamada `GET /api/suscripciones/calendario-cobros/`**
   - **Capa compartida:** `getCobrosDelMes()` en `shared/src/api/calendario.ts:26`. Sale con `urlBase` + ruta y, si la ruta es privada, con `Authorization: Bearer`.
   - **Gateway** (`gateway/app/proxy.py`): valida el token (firma, vencimiento y que la sesión siga activa); si no sirve responde 401 y no pasa. Quita el token, pone `X-Usuario-Id`, `X-Organizacion-Id`, `X-Rol`, `X-Sesion-Id` y `X-Correlation-ID`, y la reenvía a `subscriptions`.
   - **Servicio `subscriptions`:** `SubscriptionViewSet.calendario_cobros` en `services/subscriptions/app/views.py:599`. [Paso a paso](backend.md#ruta-get-api-suscripciones-calendario-cobros).
   - **Base de datos y otros:** lee `cobro` y `subscription`.
   - **Respuesta:** 200 con la lista de cobros; cada uno dice si es `confirmado` o `proyectado`.
4. **De vuelta en la pantalla:** la respuesta llega a la misma función del paso 1, que actualiza lo que se ve (éxito y error están descritos ahí).

#### {servicio} (fila de cobro de cada día)

- **Qué botón es:** enlace (Link), definido en `frontend/web/src/components/calendario/ListaCobros.tsx:19`
- **Qué hace:** Abre el detalle de la suscripción de ese cobro.
- **Cuándo se ve o se bloquea:** Una fila por cobro del mes, agrupadas por día (el de hoy lleva la insignia «Hoy»); solo con el mes cargado y con cobros.

**Recorrido de los datos**

1. **En la pantalla:** clic → navega al detalle.
2. **Termina en el navegador:** no llama al backend.
3. **A dónde lleva:** /suscripciones/{suscripcion_id}

### Informes

- **Ruta de la web:** /informes
- **Archivo:** frontend/web/src/pages/InformesPage.tsx

**Archivos que arman esta pantalla:** `pages/InformesPage.tsx`, `components/Informes/InformeDelPeriodo.tsx`, `components/Informes/ResumenDelPeriodo.tsx`, `components/Spinner.tsx`, `hooks/useInformeMensual.ts`, `hooks/useMesEnUrl.ts`, `hooks/useMonedaEnUrl.ts`, `hooks/useResumenPeriodo.ts`, `utils/calendario.ts`, `components/Informes/DescargarCobros.tsx`, `components/Informes/GraficoDeGastos.tsx`, `components/Informes/periodosDeInforme.ts`, `utils/mensajes.ts`, `hooks/useDescargaDeCobros.ts`, `utils/descargas.ts`

**De dónde salen los datos**

| Dato o llamada | De dónde sale | Función que lo trae | Dónde se usa |
|---|---|---|---|
| GET `/api/suscripciones/resumen/` | servicio `subscriptions` | `getResumenDelPeriodo()` · shared/src/api/resumenPanel.ts:94 | `pages/InformesPage.tsx:34` |
| constante `NOMBRE_DE_ESTADO` = { | fija en la capa compartida | shared/src/api/resumenPanel.ts:41 | `components/Informes/ResumenDelPeriodo.tsx:53, 56` |
| GET `/api/suscripciones/resumen/` | servicio `subscriptions` | `getResumenDelMes()` · shared/src/api/informes.ts:27 | `hooks/useInformeMensual.ts:36` |
| parámetro `?mes=` de la URL | la barra de direcciones (React Router) | — | `hooks/useMesEnUrl.ts:15` |
| parámetro `?moneda=` de la URL | la barra de direcciones (React Router) | — | `hooks/useMonedaEnUrl.ts:15` |
| GET `/api/suscripciones/resumen/` | servicio `subscriptions` | `getResumenDelPeriodo()` · shared/src/api/resumenPanel.ts:94 | `hooks/useResumenPeriodo.ts:24` |
| GET `/api/suscripciones/exportar-csv/` | servicio `subscriptions` | `exportarCobrosCsv()` · shared/src/api/informes.ts:54 | `hooks/useDescargaDeCobros.ts:53` |

**Variables**

| Variable | Qué es | Valor inicial | Dónde se define | Quién la cambia |
|---|---|---|---|---|
| `hoy` | estado (useState) | () => fechaATexto(new Date()) | `pages/InformesPage.tsx:36` | no tiene función para cambiarla |
| `{ mes, irAMes }` | viene del hook o contexto `useMesEnUrl` | lo entrega `useMesEnUrl` | `pages/InformesPage.tsx:38` | la cambia `useMesEnUrl` por dentro |
| `{ estado, reintentar }` | viene del hook o contexto `useResumenPeriodo` | lo entrega `useResumenPeriodo` | `pages/InformesPage.tsx:39` | la cambia `useResumenPeriodo` por dentro |
| `catalogos` | viene del hook o contexto `useCatalogos` | lo entrega `useCatalogos` | `pages/InformesPage.tsx:40` | la cambia `useCatalogos` por dentro |
| `{ moneda, irAMoneda }` | viene del hook o contexto `useMonedaEnUrl` | lo entrega `useMonedaEnUrl` | `pages/InformesPage.tsx:42` | la cambia `useMonedaEnUrl` por dentro |
| `{ carga, reintentar }` | viene del hook o contexto `useInformeMensual` | lo entrega `useInformeMensual` | `pages/InformesPage.tsx:123` | la cambia `useInformeMensual` por dentro |
| `cargarResumen` | props (`InformesPageProps`) | las pasa el componente que lo monta | `pages/InformesPage.tsx:20` | las cambia el componente padre |
| `carga, mes, moneda, onReintentar` | props (`InformeDelPeriodoProps`) | las pasa el componente que lo monta | `components/Informes/InformeDelPeriodo.tsx:9` | las cambia el componente padre |
| `size, etiqueta, decorativo` | props (`Props`) | las pasa el componente que lo monta | `components/Spinner.tsx:3` | las cambia el componente padre |
| `sesion` | estado (useState) | capturarSesion | `hooks/useInformeMensual.ts:27` | no tiene función para cambiarla |
| `intento` | estado (useState) | 0 | `hooks/useInformeMensual.ts:28` | `setIntento` en líneas 50 |
| `{ capturarSesion }` | viene del hook o contexto `useAuth` | lo entrega `useAuth` | `hooks/useInformeMensual.ts:25` | la cambia `useAuth` por dentro |
| `MENSAJE_ERROR_INFORME` | constante del archivo | 'No pudimos cargar tus gastos. Intenta de nuevo.' | `hooks/useInformeMensual.ts:7` | fija en el código |
| `parametros` | parámetros de la URL (useSearchParams) | claves leídas aquí: `?mes=` | `hooks/useMesEnUrl.ts:15` | `setParametros` en líneas 21 |
| `parametros` | parámetros de la URL (useSearchParams) | claves leídas aquí: `?moneda=` | `hooks/useMonedaEnUrl.ts:15` | `setParametros` en líneas 25 |
| `intento` | estado (useState) | 0 | `hooks/useResumenPeriodo.ts:27` | `setIntento` en líneas 46 |
| `MENSAJE_ERROR` | constante del archivo | 'No pudimos cargar el resumen de este periodo. Intenta de nuevo.' | `hooks/useResumenPeriodo.ts:5` | fija en el código |
| `{ desde, hasta } = rangoDelMes(mes); const { enCurso, resultado, descargar }` | viene del hook o contexto `useDescargaDeCobros` | lo entrega `useDescargaDeCobros` | `components/Informes/DescargarCobros.tsx:15` | la cambia `useDescargaDeCobros` por dentro |
| `meses, mesElegido` | props (`GraficoDeGastosProps`) | las pasa el componente que lo monta | `components/Informes/GraficoDeGastos.tsx:6` | las cambia el componente padre |
| `MESES_DEL_INFORME` | constante del archivo | 6 | `components/Informes/periodosDeInforme.ts:10` | fija en el código |
| `MENSAJE_SIN_RED` | constante del archivo | 'No pudimos conectar con el servidor. Revisa tu conexión e inténtalo … | `utils/mensajes.ts:7` | fija en el código |
| `sesion` | estado (useState) | capturarSesion | `hooks/useDescargaDeCobros.ts:29` | no tiene función para cambiarla |
| `enCurso` | estado (useState) | false | `hooks/useDescargaDeCobros.ts:33` | `setEnCurso` en líneas 50, 63 |
| `montado` | referencia (useRef) | false | `hooks/useDescargaDeCobros.ts:30` | `.current` asignado en líneas 40, 42 |
| `hayDescargaEnCurso` | referencia (useRef) | false | `hooks/useDescargaDeCobros.ts:31` | `.current` asignado en líneas 49, 62 |
| `{ capturarSesion }` | viene del hook o contexto `useAuth` | lo entrega `useAuth` | `hooks/useDescargaDeCobros.ts:28` | la cambia `useAuth` por dentro |
| `MENSAJE_ERROR_DESCARGA` | constante del archivo | 'No pudimos descargar los cobros. Intenta de nuevo.' | `hooks/useDescargaDeCobros.ts:7` | fija en el código |
| `TIPO_CSV` | constante del archivo | 'text/csv;charset=utf-8' | `hooks/useDescargaDeCobros.ts:8` | fija en el código |

**Controles**

#### Mes anterior

- **Qué botón es:** botón (Boton secundario), definido en `frontend/web/src/pages/InformesPage.tsx:52`
- **Qué hace:** Muestra el informe del mes anterior.
- **Cuándo se ve o se bloquea:** Siempre visible, nunca deshabilitado; sin tope hacia atrás.

**Recorrido de los datos**

1. **En la pantalla:** clic → irAMes(desplazarMes(mes,-1)) → cambia ?mes= → useResumenPeriodo pone 'cargando' (spinner «Cargando el resumen del periodo») y useInformeMensual también («Cargando tus gastos»). Éxito: el resumen del periodo, el gráfico «Gasto por mes» con su tabla «Detalle por mes» y la descarga apuntan al mes nuevo. Error del resumen: «No pudimos cargar el resumen de este periodo. Intenta de nuevo.» (o sin conexión) con «Reintentar»; error del histórico: «No pudimos cargar tus gastos. Intenta de nuevo.» con su propio «Reintentar».
2. **Qué manda y a dónde:** getResumenDelPeriodo (shared/src/api/resumenPanel.ts): GET /api/catalogos/suscripciones/?incluir_inactivos=true y luego un GET /api/suscripciones/resumen/?mes=YYYY-MM&moneda=XXX por cada moneda activa. Además, para la moneda elegida, 6 × GET /api/suscripciones/resumen/?mes=&moneda= (getResumenDelMes, shared/src/api/informes.ts, vía useInformeMensual).
3. **Llamada `GET /api/catalogos/suscripciones/`**
   - **Capa compartida:** `getCatalogosSuscripciones()` en `shared/src/api/catalogos.ts:19`. Sale con `urlBase` + ruta y, si la ruta es privada, con `Authorization: Bearer`.
   - **Gateway** (`gateway/app/proxy.py`): valida el token (firma, vencimiento y que la sesión siga activa); si no sirve responde 401 y no pasa. Quita el token, pone `X-Usuario-Id`, `X-Organizacion-Id`, `X-Rol`, `X-Sesion-Id` y `X-Correlation-ID`, y la reenvía a `subscriptions`.
   - **Servicio `subscriptions`:** `CatalogosSuscripcionesView.get` en `services/subscriptions/app/catalogos_api.py:29`. [Paso a paso](backend.md#ruta-get-api-catalogos-suscripciones).
   - **Base de datos y otros:** lee `moneda` y `categoria_suscripcion`.
   - **Respuesta:** 200 con `monedas`, `categorias`, `frecuencias` y `predeterminados`.
4. **Llamada `GET /api/suscripciones/resumen/`**
   - **Capa compartida:** `getResumenDelMes()` en `shared/src/api/informes.ts:27`; `getResumenDelPeriodo()` en `shared/src/api/resumenPanel.ts:94`. Sale con `urlBase` + ruta y, si la ruta es privada, con `Authorization: Bearer`.
   - **Gateway** (`gateway/app/proxy.py`): valida el token (firma, vencimiento y que la sesión siga activa); si no sirve responde 401 y no pasa. Quita el token, pone `X-Usuario-Id`, `X-Organizacion-Id`, `X-Rol`, `X-Sesion-Id` y `X-Correlation-ID`, y la reenvía a `subscriptions`.
   - **Servicio `subscriptions`:** `SubscriptionViewSet.resumen` en `services/subscriptions/app/views.py:985`. [Paso a paso](backend.md#ruta-get-api-suscripciones-resumen).
   - **Base de datos y otros:** lee `cobro`, `subscription` y `moneda`.
   - **Respuesta:** 200 con periodo, moneda, gasto real, gasto proyectado, total estimado y el conteo por estado.
5. **De vuelta en la pantalla:** la respuesta llega a la misma función del paso 1, que actualiza lo que se ve (éxito y error están descritos ahí).
6. **A dónde lleva:** No cambia de ruta; escribe ?mes=YYYY-MM en /informes.

#### Este mes

- **Qué botón es:** botón (Boton secundario), definido en `frontend/web/src/pages/InformesPage.tsx:63`
- **Qué hace:** Vuelve al mes actual.
- **Cuándo se ve o se bloquea:** Deshabilitado cuando ya estás en el mes actual.

**Recorrido de los datos**

1. **En la pantalla:** clic → irAMes(mesActual) → se recarga todo para el mes actual.
2. **Qué manda y a dónde:** Las mismas que «Mes anterior»: GET /api/catalogos/suscripciones/?incluir_inactivos=true + GET /api/suscripciones/resumen/?mes=&moneda= por moneda activa (getResumenDelPeriodo) y 6 × GET /api/suscripciones/resumen/ (getResumenDelMes).
3. **Llamada `GET /api/catalogos/suscripciones/`**
   - **Capa compartida:** `getCatalogosSuscripciones()` en `shared/src/api/catalogos.ts:19`. Sale con `urlBase` + ruta y, si la ruta es privada, con `Authorization: Bearer`.
   - **Gateway** (`gateway/app/proxy.py`): valida el token (firma, vencimiento y que la sesión siga activa); si no sirve responde 401 y no pasa. Quita el token, pone `X-Usuario-Id`, `X-Organizacion-Id`, `X-Rol`, `X-Sesion-Id` y `X-Correlation-ID`, y la reenvía a `subscriptions`.
   - **Servicio `subscriptions`:** `CatalogosSuscripcionesView.get` en `services/subscriptions/app/catalogos_api.py:29`. [Paso a paso](backend.md#ruta-get-api-catalogos-suscripciones).
   - **Base de datos y otros:** lee `moneda` y `categoria_suscripcion`.
   - **Respuesta:** 200 con `monedas`, `categorias`, `frecuencias` y `predeterminados`.
4. **Llamada `GET /api/suscripciones/resumen/`**
   - **Capa compartida:** `getResumenDelMes()` en `shared/src/api/informes.ts:27`; `getResumenDelPeriodo()` en `shared/src/api/resumenPanel.ts:94`. Sale con `urlBase` + ruta y, si la ruta es privada, con `Authorization: Bearer`.
   - **Gateway** (`gateway/app/proxy.py`): valida el token (firma, vencimiento y que la sesión siga activa); si no sirve responde 401 y no pasa. Quita el token, pone `X-Usuario-Id`, `X-Organizacion-Id`, `X-Rol`, `X-Sesion-Id` y `X-Correlation-ID`, y la reenvía a `subscriptions`.
   - **Servicio `subscriptions`:** `SubscriptionViewSet.resumen` en `services/subscriptions/app/views.py:985`. [Paso a paso](backend.md#ruta-get-api-suscripciones-resumen).
   - **Base de datos y otros:** lee `cobro`, `subscription` y `moneda`.
   - **Respuesta:** 200 con periodo, moneda, gasto real, gasto proyectado, total estimado y el conteo por estado.
5. **De vuelta en la pantalla:** la respuesta llega a la misma función del paso 1, que actualiza lo que se ve (éxito y error están descritos ahí).
6. **A dónde lleva:** No cambia de ruta; pone ?mes= con el mes de hoy.

#### Mes siguiente

- **Qué botón es:** botón (Boton secundario), definido en `frontend/web/src/pages/InformesPage.tsx:66`
- **Qué hace:** Avanza un mes.
- **Cuándo se ve o se bloquea:** Deshabilitado si el mes mostrado es el actual o posterior (mes >= mesActual): no se avanza más allá de hoy. Un ?mes= futuro escrito a mano en la URL sí se muestra, con este botón deshabilitado.

**Recorrido de los datos**

1. **En la pantalla:** clic → irAMes(desplazarMes(mes,1)) → recarga.
2. **Termina en el navegador:** no llama al backend. Las mismas que «Mes anterior».
3. **A dónde lleva:** No cambia de ruta; escribe ?mes=YYYY-MM.

#### Reintentar (resumen del periodo)

- **Qué botón es:** botón (Boton dentro de ErrorConReintento), definido en `frontend/web/src/pages/InformesPage.tsx:83`
- **Qué hace:** Vuelve a pedir el resumen del mes en todas las monedas.
- **Cuándo se ve o se bloquea:** Solo si el resumen falló.

**Recorrido de los datos**

1. **En la pantalla:** clic → useResumenPeriodo.reintentar → 'cargando' → peticiones. Éxito: aparece el resumen del periodo. Error: el mismo mensaje con el botón. Si falla una sola moneda, el catálogo no trae monedas activas o una respuesta no calza con el mes/moneda pedidos, falla todo el resumen.
2. **Qué manda y a dónde:** getResumenDelPeriodo: GET /api/catalogos/suscripciones/?incluir_inactivos=true + GET /api/suscripciones/resumen/?mes=YYYY-MM&moneda=XXX por cada moneda activa
3. **Llamada `GET /api/catalogos/suscripciones/`**
   - **Capa compartida:** `getCatalogosSuscripciones()` en `shared/src/api/catalogos.ts:19`. Sale con `urlBase` + ruta y, si la ruta es privada, con `Authorization: Bearer`.
   - **Gateway** (`gateway/app/proxy.py`): valida el token (firma, vencimiento y que la sesión siga activa); si no sirve responde 401 y no pasa. Quita el token, pone `X-Usuario-Id`, `X-Organizacion-Id`, `X-Rol`, `X-Sesion-Id` y `X-Correlation-ID`, y la reenvía a `subscriptions`.
   - **Servicio `subscriptions`:** `CatalogosSuscripcionesView.get` en `services/subscriptions/app/catalogos_api.py:29`. [Paso a paso](backend.md#ruta-get-api-catalogos-suscripciones).
   - **Base de datos y otros:** lee `moneda` y `categoria_suscripcion`.
   - **Respuesta:** 200 con `monedas`, `categorias`, `frecuencias` y `predeterminados`.
4. **Llamada `GET /api/suscripciones/resumen/`**
   - **Capa compartida:** `getResumenDelMes()` en `shared/src/api/informes.ts:27`; `getResumenDelPeriodo()` en `shared/src/api/resumenPanel.ts:94`. Sale con `urlBase` + ruta y, si la ruta es privada, con `Authorization: Bearer`.
   - **Gateway** (`gateway/app/proxy.py`): valida el token (firma, vencimiento y que la sesión siga activa); si no sirve responde 401 y no pasa. Quita el token, pone `X-Usuario-Id`, `X-Organizacion-Id`, `X-Rol`, `X-Sesion-Id` y `X-Correlation-ID`, y la reenvía a `subscriptions`.
   - **Servicio `subscriptions`:** `SubscriptionViewSet.resumen` en `services/subscriptions/app/views.py:985`. [Paso a paso](backend.md#ruta-get-api-suscripciones-resumen).
   - **Base de datos y otros:** lee `cobro`, `subscription` y `moneda`.
   - **Respuesta:** 200 con periodo, moneda, gasto real, gasto proyectado, total estimado y el conteo por estado.
5. **De vuelta en la pantalla:** la respuesta llega a la misma función del paso 1, que actualiza lo que se ve (éxito y error están descritos ahí).

#### Reintentar (monedas del catálogo)

- **Qué botón es:** botón (Boton dentro de ErrorConReintento), definido en `frontend/web/src/pages/InformesPage.tsx:93`
- **Qué hace:** Vuelve a cargar el catálogo (monedas) que necesita la sección «Histórico y descarga de cobros».
- **Cuándo se ve o se bloquea:** Solo si el catálogo no cargó nunca (datos === null) y hay error.

**Recorrido de los datos**

1. **En la pantalla:** clic → catalogos.recargar → cargando=true, error=null (spinner «Cargando las monedas») → petición. Éxito: aparece el selector de moneda y el histórico (o «No hay monedas disponibles para mostrar informes.» si no hay ninguna activa). Error: «No pudimos cargar las opciones. Intenta de nuevo.» con el botón.
2. **Qué manda y a dónde:** GET /api/catalogos/suscripciones/?incluir_inactivos=true — getCatalogosSuscripciones (shared/src/api/catalogos.ts), vía CatalogosContext.recargar
3. **Llamada `GET /api/catalogos/suscripciones/`**
   - **Capa compartida:** `getCatalogosSuscripciones()` en `shared/src/api/catalogos.ts:19`. Sale con `urlBase` + ruta y, si la ruta es privada, con `Authorization: Bearer`.
   - **Gateway** (`gateway/app/proxy.py`): valida el token (firma, vencimiento y que la sesión siga activa); si no sirve responde 401 y no pasa. Quita el token, pone `X-Usuario-Id`, `X-Organizacion-Id`, `X-Rol`, `X-Sesion-Id` y `X-Correlation-ID`, y la reenvía a `subscriptions`.
   - **Servicio `subscriptions`:** `CatalogosSuscripcionesView.get` en `services/subscriptions/app/catalogos_api.py:29`. [Paso a paso](backend.md#ruta-get-api-catalogos-suscripciones).
   - **Base de datos y otros:** lee `moneda` y `categoria_suscripcion`.
   - **Respuesta:** 200 con `monedas`, `categorias`, `frecuencias` y `predeterminados`.
4. **De vuelta en la pantalla:** la respuesta llega a la misma función del paso 1, que actualiza lo que se ve (éxito y error están descritos ahí).

#### Moneda (selector; opciones «CÓDIGO · nombre»)

- **Qué botón es:** selector (CampoSelect), definido en `frontend/web/src/pages/InformesPage.tsx:100`
- **Qué hace:** Elige la moneda del histórico de 6 meses y de la descarga de cobros.
- **Cuándo se ve o se bloquea:** Solo se ve si hay una moneda resuelta (catálogo cargado con al menos una moneda activa). Las opciones son las monedas activas del catálogo, ordenadas por `orden`. Una ?moneda= inválida cae a la predeterminada del catálogo o a la primera.

**Recorrido de los datos**

1. **En la pantalla:** onChange → irAMoneda(valor) (useMonedaEnUrl) → cambia ?moneda= → InformeDeLaMoneda vuelve a pedir → spinner «Cargando tus gastos». Éxito: gráfico «Gasto por mes» y tabla «Detalle por mes» en la moneda nueva, o «No hay cobros de suscripciones activas en {moneda} en los últimos 6 meses. Si eliminaste alguna, sus cobros pueden estar en la descarga de abajo.», más la sección «Descargar cobros». Error: mensaje con «Reintentar». El resumen de arriba (todas las monedas) no cambia ni se vuelve a pedir.
2. **Qué manda y a dónde:** 6 × GET /api/suscripciones/resumen/?mes=YYYY-MM&moneda=XXX — getResumenDelMes, vía useInformeMensual
3. **Llamada `GET /api/suscripciones/resumen/`**
   - **Capa compartida:** `getResumenDelMes()` en `shared/src/api/informes.ts:27`; `getResumenDelPeriodo()` en `shared/src/api/resumenPanel.ts:94`. Sale con `urlBase` + ruta y, si la ruta es privada, con `Authorization: Bearer`.
   - **Gateway** (`gateway/app/proxy.py`): valida el token (firma, vencimiento y que la sesión siga activa); si no sirve responde 401 y no pasa. Quita el token, pone `X-Usuario-Id`, `X-Organizacion-Id`, `X-Rol`, `X-Sesion-Id` y `X-Correlation-ID`, y la reenvía a `subscriptions`.
   - **Servicio `subscriptions`:** `SubscriptionViewSet.resumen` en `services/subscriptions/app/views.py:985`. [Paso a paso](backend.md#ruta-get-api-suscripciones-resumen).
   - **Base de datos y otros:** lee `cobro`, `subscription` y `moneda`.
   - **Respuesta:** 200 con periodo, moneda, gasto real, gasto proyectado, total estimado y el conteo por estado.
4. **De vuelta en la pantalla:** la respuesta llega a la misma función del paso 1, que actualiza lo que se ve (éxito y error están descritos ahí).
5. **A dónde lleva:** No cambia de ruta; escribe ?moneda=XXX en /informes.

#### Reintentar (histórico de la moneda)

- **Qué botón es:** botón (Boton dentro de ErrorConReintento), definido en `frontend/web/src/components/Informes/InformeDelPeriodo.tsx:31`
- **Qué hace:** Vuelve a pedir el histórico de 6 meses de la moneda elegida.
- **Cuándo se ve o se bloquea:** Solo si el histórico falló. Mientras está en error o cargando no se muestra la descarga.

**Recorrido de los datos**

1. **En la pantalla:** clic → onReintentar = useInformeMensual.reintentar → 'cargando' → Promise.all. Éxito: gráfico + tabla + descarga. Error: «No pudimos cargar tus gastos. Intenta de nuevo.» o sin conexión, con el botón. Si falla uno de los 6 meses, falla todo.
2. **Qué manda y a dónde:** 6 × GET /api/suscripciones/resumen/?mes=YYYY-MM&moneda=XXX — getResumenDelMes
3. **Llamada `GET /api/suscripciones/resumen/`**
   - **Capa compartida:** `getResumenDelMes()` en `shared/src/api/informes.ts:27`; `getResumenDelPeriodo()` en `shared/src/api/resumenPanel.ts:94`. Sale con `urlBase` + ruta y, si la ruta es privada, con `Authorization: Bearer`.
   - **Gateway** (`gateway/app/proxy.py`): valida el token (firma, vencimiento y que la sesión siga activa); si no sirve responde 401 y no pasa. Quita el token, pone `X-Usuario-Id`, `X-Organizacion-Id`, `X-Rol`, `X-Sesion-Id` y `X-Correlation-ID`, y la reenvía a `subscriptions`.
   - **Servicio `subscriptions`:** `SubscriptionViewSet.resumen` en `services/subscriptions/app/views.py:985`. [Paso a paso](backend.md#ruta-get-api-suscripciones-resumen).
   - **Base de datos y otros:** lee `cobro`, `subscription` y `moneda`.
   - **Respuesta:** 200 con periodo, moneda, gasto real, gasto proyectado, total estimado y el conteo por estado.
4. **De vuelta en la pantalla:** la respuesta llega a la misma función del paso 1, que actualiza lo que se ve (éxito y error están descritos ahí).

#### «Descargar CSV» / «Descargando…» mientras baja

- **Qué botón es:** botón (Boton secundario), definido en `frontend/web/src/components/Informes/DescargarCobros.tsx:27`
- **Qué hace:** Baja el CSV de todos los cobros del mes y la moneda elegidos, armado por el servidor.
- **Cuándo se ve o se bloquea:** Se ve cuando el histórico de la moneda cargó bien, también si no hay gastos. Deshabilitado con spinner mientras descarga. El rango es del día 1 al último día del mes elegido.

**Recorrido de los datos**

1. **En la pantalla:** clic → descargar() (useDescargaDeCobros) → si ya hay una en curso o la sesión cambió, no hace nada → enCurso=true (spinner, texto «Descargando…»), borra el aviso anterior → GET → guardarArchivo(`cobros_{desde}_{hasta}_{MONEDA}.csv`, contenido, 'text/csv;charset=utf-8') crea un <a download> y lo pulsa. Éxito: «Descargamos {nombre del archivo}.» (role=status). Error: «No pudimos descargar los cobros. Intenta de nuevo.» o el mensaje de sin conexión (role=alert). El aviso desaparece al cambiar de mes o moneda.
2. **Qué manda y a dónde:** GET /api/suscripciones/exportar-csv/?desde=YYYY-MM-DD&hasta=YYYY-MM-DD&moneda=XXX — exportarCobrosCsv (shared/src/api/informes.ts), respuesta leída como texto
3. **Llamada `GET /api/suscripciones/exportar-csv/`**
   - **Capa compartida:** `exportarCobrosCsv()` en `shared/src/api/informes.ts:54`. Sale con `urlBase` + ruta y, si la ruta es privada, con `Authorization: Bearer`.
   - **Gateway** (`gateway/app/proxy.py`): valida el token (firma, vencimiento y que la sesión siga activa); si no sirve responde 401 y no pasa. Quita el token, pone `X-Usuario-Id`, `X-Organizacion-Id`, `X-Rol`, `X-Sesion-Id` y `X-Correlation-ID`, y la reenvía a `subscriptions`.
   - **Servicio `subscriptions`:** `SubscriptionViewSet.exportar_csv` en `services/subscriptions/app/views.py:1394`. [Paso a paso](backend.md#ruta-get-api-suscripciones-exportar-csv).
   - **Base de datos y otros:** lee `cobro`.
   - **Respuesta:** 200 con un archivo `text/csv` adjunto llamado `cobros_<desde>_<hasta>.csv`. 400 si el rango o los filtros no son válidos.
4. **De vuelta en la pantalla:** la respuesta llega a la misma función del paso 1, que actualiza lo que se ve (éxito y error están descritos ahí).

### Consejos y Recomendaciones

- **Ruta de la web:** /recomendaciones
- **Archivo:** frontend/web/src/pages/RecomendacionesPage.tsx

**Archivos que arman esta pantalla:** `pages/RecomendacionesPage.tsx`, `components/recomendaciones/PanelExplicacion.tsx`, `components/subscriptions/EmptyState.tsx`, `hooks/useRecomendaciones.ts`, `utils/mensajes.ts`

**De dónde salen los datos**

| Dato o llamada | De dónde sale | Función que lo trae | Dónde se usa |
|---|---|---|---|
| POST `/api/recomendaciones/{id}/dismiss/` | servicio `analytics` | `descartarRecomendacion()` · shared/src/api/recomendaciones.ts:73 | `hooks/useRecomendaciones.ts:139` |
| GET `/api/recomendaciones/{id}/explicar/` | servicio `analytics` | `explicarRecomendacion()` · shared/src/api/recomendaciones.ts:57 | `hooks/useRecomendaciones.ts:168` |
| GET `/api/recomendaciones/` | servicio `analytics` | `getRecomendaciones()` · shared/src/api/recomendaciones.ts:33 | `hooks/useRecomendaciones.ts:106` |

**Variables**

| Variable | Qué es | Valor inicial | Dónde se define | Quién la cambia |
|---|---|---|---|---|
| `explicacionAbierta` | estado (useState) | false | `pages/RecomendacionesPage.tsx:100` | `setExplicacionAbierta` en líneas 108 |
| `resultados` | referencia (useRef) | null | `pages/RecomendacionesPage.tsx:19` | no se asigna aquí (la llena React o un hijo) |
| `{ estado, descartes, descartar, explicaciones, cargarExplicacion, recargar }` | viene del hook o contexto `useRecomendaciones` | lo entrega `useRecomendaciones` | `pages/RecomendacionesPage.tsx:15` | la cambia `useRecomendaciones` por dentro |
| `toast` | viene del hook o contexto `useToast` | lo entrega `useToast` | `pages/RecomendacionesPage.tsx:16` | la cambia `useToast` por dentro |
| `item, descarte, explicacion, onDescartar, onPedirExplicacion` | props (`TarjetaRecomendacionProps`) | las pasa el componente que lo monta | `pages/RecomendacionesPage.tsx:88` | las cambia el componente padre |
| `MENSAJE_SIN_EXPLICACION` | constante del archivo | 'No hay una explicación disponible para esta recomendación.' | `components/recomendaciones/PanelExplicacion.tsx:6` | fija en el código |
| `idPanel, estado, alReintentar` | props (`PanelExplicacionProps`) | las pasa el componente que lo monta | `components/recomendaciones/PanelExplicacion.tsx:8` | las cambia el componente padre |
| `title, description, actionLabel, onAction, icon, actionIcon, className` | props (`EmptyStateProps`) | las pasa el componente que lo monta | `components/subscriptions/EmptyState.tsx:7` | las cambia el componente padre |
| `sesion` | estado (useState) | capturarSesion | `hooks/useRecomendaciones.ts:80` | no tiene función para cambiarla |
| `estado` | estado (useState) | { tipo: 'cargando' } | `hooks/useRecomendaciones.ts:84` | `setEstado` en líneas 102, 110, 113, 116, 144 |
| `descartes` | estado (useState) | {} | `hooks/useRecomendaciones.ts:85` | `setDescartes` en líneas 137, 145, 149 |
| `explicaciones` | estado (useState) | {} | `hooks/useRecomendaciones.ts:87` | `setExplicaciones` en líneas 104, 146, 166, 170, 173 |
| `montado` | referencia (useRef) | false | `hooks/useRecomendaciones.ts:81` | `.current` asignado en líneas 180, 184 |
| `cargaActual` | referencia (useRef) | 0 | `hooks/useRecomendaciones.ts:90` | `.current` asignado en líneas 185 |
| `descartadas` | referencia (useRef) | new Set<string>() | `hooks/useRecomendaciones.ts:93` | no se asigna aquí (la llena React o un hijo) |
| `enviando` | referencia (useRef) | new Set<string>() | `hooks/useRecomendaciones.ts:95` | no se asigna aquí (la llena React o un hijo) |
| `explicando` | referencia (useRef) | new Set<string>() | `hooks/useRecomendaciones.ts:98` | no se asigna aquí (la llena React o un hijo) |
| `MENSAJE_RECOMENDACION_NO_DISPONIBLE` | constante del archivo | 'Esta recomendación ya no está disponible. Vuelve a cargar la lista.' | `hooks/useRecomendaciones.ts:54` | fija en el código |
| `MENSAJE_SIN_RED` | constante del archivo | 'No pudimos conectar con el servidor. Revisa tu conexión e inténtalo … | `utils/mensajes.ts:7` | fija en el código |

**Controles**

#### Reintentar (lista de recomendaciones)

- **Qué botón es:** botón (Boton dentro de ErrorConReintento), definido en `frontend/web/src/pages/RecomendacionesPage.tsx:39`
- **Qué hace:** Vuelve a pedir la lista de recomendaciones.
- **Cuándo se ve o se bloquea:** Solo si la carga falló.

**Recorrido de los datos**

1. **En la pantalla:** clic → recargar = cargarRecomendaciones (useRecomendaciones) → «Cargando recomendaciones…», se borran las explicaciones abiertas → GET. Éxito: lista de tarjetas (sin las que descartaste en esta visita) o un estado vacío («No tienes recomendaciones por ahora» / «Las recomendaciones todavía no están disponibles», con el motivo del backend o un texto por defecto). Error: sin conexión, o el mensaje que venga en la respuesta (err.message), o «El servicio de recomendaciones no está disponible actualmente.»; formato raro: «El servicio respondió en un formato inesperado.». Con una cuenta sin Premium el gateway responde 403 {"detalle": "Esta función requiere Premium vigente"} y ese texto es el que se muestra, con este mismo botón (reintentar no lo arregla).
2. **Qué manda y a dónde:** GET /api/recomendaciones/ — getRecomendaciones (shared/src/api/recomendaciones.ts)
3. **Llamada `GET /api/recomendaciones/`**
   - **Capa compartida:** `getRecomendaciones()` en `shared/src/api/recomendaciones.ts:33`. Sale con `urlBase` + ruta y, si la ruta es privada, con `Authorization: Bearer`.
   - **Gateway** (`gateway/app/proxy.py`): valida el token (firma, vencimiento y que la sesión siga activa); si no sirve responde 401 y no pasa. Quita el token, pone `X-Usuario-Id`, `X-Organizacion-Id`, `X-Rol`, `X-Sesion-Id` y `X-Correlation-ID`, y la reenvía a `analytics`. Antes de reenviar le pregunta a `auth` por el plan (`GET /api/usuarios/me/permisos/`): sin Premium vigente responde 403; con Premium agrega `X-Plan`.
   - **Servicio `analytics`:** `recomendaciones_list` en `services/analytics/analytics/views.py:316`. [Paso a paso](backend.md#ruta-get-api-recomendaciones).
   - **Base de datos y otros:** lee `recomendacion_consolidacion` y los descartes (modelo `RecomendacionDescartada`).
   - **Respuesta:** 200 con `results`, `total`, si está `disponible` y, cuando no hay nada, `motivo_sin_sugerencias`.
4. **De vuelta en la pantalla:** la respuesta llega a la misma función del paso 1, que actualiza lo que se ve (éxito y error están descritos ahí).

#### Ver suscripción

- **Qué botón es:** enlace (BotonEnlace), definido en `frontend/web/src/pages/RecomendacionesPage.tsx:138`
- **Qué hace:** Abre el detalle de la suscripción a la que se refiere la recomendación.
- **Cuándo se ve o se bloquea:** Solo si la recomendación trae suscripcion_id.

**Recorrido de los datos**

1. **En la pantalla:** clic → navega al detalle.
2. **Termina en el navegador:** no llama al backend.
3. **A dónde lleva:** /suscripciones/{suscripcion_id}

#### «Ver explicación» / «Ocultar explicación» (aria-label «Ver explicación: {título}» / «Ocultar explicación: {título}»)

- **Qué botón es:** botón (Boton secundario, despliega panel con aria-expanded), definido en `frontend/web/src/pages/RecomendacionesPage.tsx:142`
- **Qué hace:** Abre o cierra el panel con la explicación de la recomendación; la pide la primera vez que se abre.
- **Cuándo se ve o se bloquea:** Siempre visible en cada tarjeta. Nunca deshabilitado. Si la sesión cambió no se pide. El título es item.nombre o «Recomendación de ahorro».

**Recorrido de los datos**

1. **En la pantalla:** clic → alternarExplicacion → cambia explicacionAbierta → si se abre y no hay explicación (o está en error) → onPedirExplicacion(id) = cargarExplicacion → «Cargando explicación…» → GET. Éxito: texto de la explicación y, si viene, la advertencia de uso; si el estado es 'datos_insuficientes' solo el texto; si no trae texto: «No hay una explicación disponible para esta recomendación.». Error: sin conexión, 404 «Esta recomendación ya no está disponible. Vuelve a cargar la lista.», o «No pudimos cargar la explicación. Intenta de nuevo.», con «Reintentar». Cerrar y volver a abrir no repite la petición si ya cargó o sigue cargando.
2. **Qué manda y a dónde:** GET /api/recomendaciones/{id}/explicar/ — explicarRecomendacion (shared/src/api/recomendaciones.ts); solo al abrir, si nunca se pidió o si la vez anterior falló
3. **Llamada `GET /api/recomendaciones/{id}/explicar/`**
   - **Capa compartida:** `explicarRecomendacion()` en `shared/src/api/recomendaciones.ts:57`. Sale con `urlBase` + ruta y, si la ruta es privada, con `Authorization: Bearer`.
   - **Gateway** (`gateway/app/proxy.py`): valida el token (firma, vencimiento y que la sesión siga activa); si no sirve responde 401 y no pasa. Quita el token, pone `X-Usuario-Id`, `X-Organizacion-Id`, `X-Rol`, `X-Sesion-Id` y `X-Correlation-ID`, y la reenvía a `analytics`. Antes de reenviar le pregunta a `auth` por el plan (`GET /api/usuarios/me/permisos/`): sin Premium vigente responde 403; con Premium agrega `X-Plan`.
   - **Servicio `analytics`:** `recomendaciones_explicar` en `services/analytics/analytics/explicaciones_api.py:43`. [Paso a paso](backend.md#ruta-get-api-recomendaciones-id-explicar).
   - **Base de datos y otros:** lee `recomendacion_consolidacion` y los descartes.
   - **Respuesta:** 200 con la explicación. 404 «Recomendación no encontrada.».
4. **De vuelta en la pantalla:** la respuesta llega a la misma función del paso 1, que actualiza lo que se ve (éxito y error están descritos ahí).

#### No me interesa (aria-label «No me interesa: {título}»)

- **Qué botón es:** botón (Boton sutil), definido en `frontend/web/src/pages/RecomendacionesPage.tsx:152`
- **Qué hace:** Descarta la recomendación para que no se muestre más.
- **Cuándo se ve o se bloquea:** Siempre visible en cada tarjeta. Deshabilitado con spinner mientras se envía. No pide confirmación y no hay deshacer en esta pantalla. Si la sesión cambió, no se manda.

**Recorrido de los datos**

1. **En la pantalla:** clic → onDescartar → noMeInteresa(item) → descartar(id) (useRecomendaciones) → estado 'enviando' (spinner) → POST. Éxito: la tarjeta se retira de la lista recién cuando el servidor confirma, toast «Listo, dejamos de mostrarte esa recomendación.» y el foco pasa al contenedor de resultados. Error: la tarjeta se queda con un mensaje (role=alert): sin conexión, 404 «Esta recomendación ya no está disponible. Vuelve a cargar la lista.», o «No pudimos descartarla. Intenta de nuevo.»; el mismo botón sirve para reintentar.
2. **Qué manda y a dónde:** POST /api/recomendaciones/{id}/dismiss/ (sin cuerpo) — descartarRecomendacion (shared/src/api/recomendaciones.ts)
3. **Llamada `POST /api/recomendaciones/{id}/dismiss/`**
   - **Capa compartida:** `descartarRecomendacion()` en `shared/src/api/recomendaciones.ts:73`. Sale con `urlBase` + ruta y, si la ruta es privada, con `Authorization: Bearer`.
   - **Gateway** (`gateway/app/proxy.py`): valida el token (firma, vencimiento y que la sesión siga activa); si no sirve responde 401 y no pasa. Quita el token, pone `X-Usuario-Id`, `X-Organizacion-Id`, `X-Rol`, `X-Sesion-Id` y `X-Correlation-ID`, y la reenvía a `analytics`. Antes de reenviar le pregunta a `auth` por el plan (`GET /api/usuarios/me/permisos/`): sin Premium vigente responde 403; con Premium agrega `X-Plan`.
   - **Servicio `analytics`:** `recomendaciones_dismiss` en `services/analytics/analytics/views.py:402`. [Paso a paso](backend.md#ruta-post-api-recomendaciones-id-dismiss).
   - **Base de datos y otros:** lee `recomendacion_consolidacion`; crea o actualiza el descarte (modelo `RecomendacionDescartada`).
   - **Respuesta:** 200 con el descarte guardado.
4. **De vuelta en la pantalla:** la respuesta llega a la misma función del paso 1, que actualiza lo que se ve (éxito y error están descritos ahí).

#### Reintentar (explicación)

- **Qué botón es:** botón (Boton sutil), definido en `frontend/web/src/components/recomendaciones/PanelExplicacion.tsx:49`
- **Qué hace:** Vuelve a pedir la explicación que falló.
- **Cuándo se ve o se bloquea:** Solo dentro del panel abierto y con la explicación en error.

**Recorrido de los datos**

1. **En la pantalla:** clic → alReintentar = pedirExplicacion → cargarExplicacion(id) → «Cargando explicación…» → mismo resultado que al abrir el panel.
2. **Qué manda y a dónde:** GET /api/recomendaciones/{id}/explicar/ — explicarRecomendacion
3. **Llamada `GET /api/recomendaciones/{id}/explicar/`**
   - **Capa compartida:** `explicarRecomendacion()` en `shared/src/api/recomendaciones.ts:57`. Sale con `urlBase` + ruta y, si la ruta es privada, con `Authorization: Bearer`.
   - **Gateway** (`gateway/app/proxy.py`): valida el token (firma, vencimiento y que la sesión siga activa); si no sirve responde 401 y no pasa. Quita el token, pone `X-Usuario-Id`, `X-Organizacion-Id`, `X-Rol`, `X-Sesion-Id` y `X-Correlation-ID`, y la reenvía a `analytics`. Antes de reenviar le pregunta a `auth` por el plan (`GET /api/usuarios/me/permisos/`): sin Premium vigente responde 403; con Premium agrega `X-Plan`.
   - **Servicio `analytics`:** `recomendaciones_explicar` en `services/analytics/analytics/explicaciones_api.py:43`. [Paso a paso](backend.md#ruta-get-api-recomendaciones-id-explicar).
   - **Base de datos y otros:** lee `recomendacion_consolidacion` y los descartes.
   - **Respuesta:** 200 con la explicación. 404 «Recomendación no encontrada.».
4. **De vuelta en la pantalla:** la respuesta llega a la misma función del paso 1, que actualiza lo que se ve (éxito y error están descritos ahí).

### Asistente financiero

- **Ruta de la web:** /asistente
- **Archivo:** frontend/web/src/pages/AsistentePage.tsx

**Archivos que arman esta pantalla:** `pages/AsistentePage.tsx`, `components/asistente/ChatAsistente.tsx`, `components/asistente/RestriccionPremium.tsx`, `components/Spinner.tsx`, `hooks/useAsistente.ts`, `hooks/usePermisosPlan.ts`, `components/asistente/avisosDeRespaldo.ts`, `components/asistente/mensajesChat.ts`, `utils/mensajes.ts`

**De dónde salen los datos**

| Dato o llamada | De dónde sale | Función que lo trae | Dónde se usa |
|---|---|---|---|
| constante `LIMITE_PREGUNTA_ASISTENTE` = 500 | fija en la capa compartida | shared/src/api/asistente.ts:4 | `components/asistente/ChatAsistente.tsx:125, 132` |
| POST `/api/asistente/` | servicio `analytics` | `consultarAsistente()` · shared/src/api/asistente.ts:30 | `hooks/useAsistente.ts:89` |
| constante `LIMITE_PREGUNTA_ASISTENTE` = 500 | fija en la capa compartida | shared/src/api/asistente.ts:4 | `hooks/useAsistente.ts:118` |
| GET `/api/usuarios/me/permisos/` | servicio `auth` | `getPermisosPlan()` · shared/src/api/planes.ts:24 | `hooks/usePermisosPlan.ts:29` |

**Variables**

| Variable | Qué es | Valor inicial | Dónde se define | Quién la cambia |
|---|---|---|---|---|
| `{ mensajes, envio, enviarPregunta, reintentar }` | viene del hook o contexto `useAsistente` | lo entrega `useAsistente` | `pages/AsistentePage.tsx:14` | la cambia `useAsistente` por dentro |
| `{ estado: permisos, reintentar: reintentarPermisos }` | viene del hook o contexto `usePermisosPlan` | lo entrega `usePermisosPlan` | `pages/AsistentePage.tsx:15` | la cambia `usePermisosPlan` por dentro |
| `borrador` | estado (useState) | '' | `components/asistente/ChatAsistente.tsx:42` | `setBorrador` en líneas 64, 127 |
| `historial` | referencia (useRef) | null | `components/asistente/ChatAsistente.tsx:45` | no se asigna aquí (la llena React o un hijo) |
| `NOMBRE_DEL_AUTOR` | constante del archivo | { persona: 'Tú', asistente: 'Asistente' } | `components/asistente/ChatAsistente.tsx:11` | fija en el código |
| `mensajes, estaEnviando, errorDeEnvio, alEnviar, alReintentar` | props (`ChatAsistenteProps`) | las pasa el componente que lo monta | `components/asistente/ChatAsistente.tsx:23` | las cambia el componente padre |
| `size, etiqueta, decorativo` | props (`Props`) | las pasa el componente que lo monta | `components/Spinner.tsx:3` | las cambia el componente padre |
| `sesion` | estado (useState) | capturarSesion | `hooks/useAsistente.ts:67` | no tiene función para cambiarla |
| `conversacion` | estado (useState) | { mensajes: [], envio: { tipo: 'libre' } } | `hooks/useAsistente.ts:71` | `setConversacion` en líneas 87, 93, 103, 106, 122 |
| `montado` | referencia (useRef) | false | `hooks/useAsistente.ts:68` | `.current` asignado en líneas 77, 80 |
| `hayEnvioEnCurso` | referencia (useRef) | false | `hooks/useAsistente.ts:73` | `.current` asignado en líneas 86, 108 |
| `ultimoIdDeMensaje` | referencia (useRef) | 0 | `hooks/useAsistente.ts:74` | `.current` asignado en líneas 96, 120 |
| `{ capturarSesion }` | viene del hook o contexto `useAuth` | lo entrega `useAuth` | `hooks/useAsistente.ts:63` | la cambia `useAuth` por dentro |
| `MENSAJE_SIN_ACCESO` | constante del archivo | 'No tienes acceso al asistente financiero con tu cuenta.' | `hooks/useAsistente.ts:21` | fija en el código |
| `MENSAJE_SIN_RESPUESTA` | constante del archivo | 'El asistente no devolvió una respuesta. Intenta de nuevo.' | `hooks/useAsistente.ts:22` | fija en el código |
| `MENSAJE_ERROR_GENERAL` | constante del archivo | 'El asistente no pudo responder. Intenta de nuevo.' | `hooks/useAsistente.ts:23` | fija en el código |
| `MENSAJE_TARDO_DEMASIADO` | constante del archivo | 'El asistente tardó demasiado en responder. Intenta de nuevo.' | `hooks/useAsistente.ts:24` | fija en el código |
| `MENSAJE_SERVICIO_NO_DISPONIBLE` | constante del archivo | 'El asistente no está disponible ahora. Intenta de nuevo en unos minu… | `hooks/useAsistente.ts:25` | fija en el código |
| `MENSAJE_POR_ESTADO_HTTP` | constante del archivo | new Map<number, string>([ | `hooks/useAsistente.ts:33` | fija en el código |
| `sesion` | estado (useState) | capturarSesion | `hooks/usePermisosPlan.ts:21` | no tiene función para cambiarla |
| `intento` | estado (useState) | 0 | `hooks/usePermisosPlan.ts:22` | `setIntento` en líneas 41 |
| `estado` | estado (useState) | { tipo: 'cargando' } | `hooks/usePermisosPlan.ts:23` | `setEstado` en líneas 28, 31, 34 |
| `{ capturarSesion }` | viene del hook o contexto `useAuth` | lo entrega `useAuth` | `hooks/usePermisosPlan.ts:19` | la cambia `useAuth` por dentro |
| `MENSAJE_ERROR_PLAN` | constante del archivo | 'No pudimos comprobar tu plan. Intenta de nuevo.' | `hooks/usePermisosPlan.ts:5` | fija en el código |
| `ENCABEZADO_DE_RESPALDO` | constante del archivo | 'Resumen automático.' | `components/asistente/avisosDeRespaldo.ts:22` | fija en el código |
| `PUEDE_VOLVER_A_PREGUNTAR` | constante del archivo | 'Puedes volver a preguntar.' | `components/asistente/avisosDeRespaldo.ts:24` | fija en el código |
| `VOLVER_A_PREGUNTAR_EN_UNOS_MINUTOS` | constante del archivo | 'Vuelve a preguntar en unos minutos.' | `components/asistente/avisosDeRespaldo.ts:25` | fija en el código |
| `SEGUIRA_EL_RESUMEN_POR_AHORA` | constante del archivo | 'Por ahora recibirás este resumen automático.' | `components/asistente/avisosDeRespaldo.ts:27` | fija en el código |
| `TEXTO_DE_RESPALDO_GENERAL` | constante del archivo | (objeto; ver el código) | `components/asistente/avisosDeRespaldo.ts:30` | fija en el código |
| `TEXTO_DE_RESPALDO_POR_MOTIVO` | constante del archivo | new Map<string, TextoDeRespaldo>([ | `components/asistente/avisosDeRespaldo.ts:36` | fija en el código |
| `MOTIVOS_DE_RESPALDO_CONOCIDOS` | constante del archivo | [...TEXTO_DE_RESPALDO_POR_MOTIVO.keys()] | `components/asistente/avisosDeRespaldo.ts:76` | fija en el código |
| `MENSAJE_SIN_RED` | constante del archivo | 'No pudimos conectar con el servidor. Revisa tu conexión e inténtalo … | `utils/mensajes.ts:7` | fija en el código |

**Controles**

#### Reintentar (comprobación del plan)

- **Qué botón es:** botón (Boton dentro de ErrorConReintento), definido en `frontend/web/src/pages/AsistentePage.tsx:24`
- **Qué hace:** Vuelve a consultar el plan y sus permisos.
- **Cuándo se ve o se bloquea:** Solo si la consulta de permisos falló.

**Recorrido de los datos**

1. **En la pantalla:** clic → reintentarPermisos → setIntento+1 → spinner «Comprobando tu plan» → GET. Éxito: se muestra el chat (si features.asistente_financiero es true) o el aviso de Premium. Error: «No pudimos comprobar tu plan. Intenta de nuevo.» con el botón (mismo texto para cualquier falla, incluida la de red).
2. **Qué manda y a dónde:** GET /api/usuarios/me/permisos/ — getPermisosPlan (shared/src/api/planes.ts), vía usePermisosPlan
3. **Llamada `GET /api/usuarios/me/permisos/`**
   - **Capa compartida:** `getPermisosPlan()` en `shared/src/api/planes.ts:24`. Sale con `urlBase` + ruta y, si la ruta es privada, con `Authorization: Bearer`.
   - **Gateway** (`gateway/app/proxy.py`): valida el token (firma, vencimiento y que la sesión siga activa); si no sirve responde 401 y no pasa. Quita el token, pone `X-Usuario-Id`, `X-Organizacion-Id`, `X-Rol`, `X-Sesion-Id` y `X-Correlation-ID`, y la reenvía a `auth`.
   - **Servicio `auth`:** `PermisosPlanView.get` en `services/auth/app/permisos_plan.py:40`. [Paso a paso](backend.md#ruta-get-api-usuarios-me-permisos).
   - **Base de datos y otros:** lee el modelo `User` y el plan vigente de la organización.
   - **Respuesta:** 200 con `plan` (`free` o `premium`) y `features`, con `Cache-Control: no-store`.
4. **De vuelta en la pantalla:** la respuesta llega a la misma función del paso 1, que actualiza lo que se ve (éxito y error están descritos ahí).

#### Ver planes

- **Qué botón es:** enlace (BotonEnlace), definido en `frontend/web/src/components/asistente/RestriccionPremium.tsx:12`
- **Qué hace:** Lleva al Perfil, donde está el plan.
- **Cuándo se ve o se bloquea:** Solo si el servidor dice que tu plan no incluye el asistente (features.asistente_financiero falso). En ese caso no hay cuadro de pregunta.

**Recorrido de los datos**

1. **En la pantalla:** clic → navega a /perfil.
2. **Termina en el navegador:** no llama al backend.
3. **A dónde lleva:** /perfil

#### Cuadro «Tu pregunta» (placeholder «Por ejemplo: ¿Qué suscripción me conviene revisar primero?»)

- **Qué botón es:** área de texto (CampoArea), definido en `frontend/web/src/components/asistente/ChatAsistente.tsx:120`
- **Qué hace:** Recibe la pregunta; Enter la envía.
- **Cuándo se ve o se bloquea:** Solo con plan que incluye el asistente. Máximo 500 caracteres (maxLength). No se deshabilita mientras el asistente responde: puedes seguir escribiendo, pero Enter no envía hasta que termine.

**Recorrido de los datos**

1. **En la pantalla:** escribir → setBorrador y el contador «N/500» se actualiza. Enter → alPresionarTecla → enviarBorrador (igual que «Enviar»). Mayús+Enter baja de línea; Enter con IME activo no envía.
2. **Qué manda y a dónde:** ninguna al escribir; Enter dispara POST /api/asistente/ (ver «Enviar»)
3. **Llamada `POST /api/asistente/`**
   - **Capa compartida:** `consultarAsistente()` en `shared/src/api/asistente.ts:30`. Sale con `urlBase` + ruta y, si la ruta es privada, con `Authorization: Bearer`.
   - **Gateway** (`gateway/app/proxy.py`): valida el token (firma, vencimiento y que la sesión siga activa); si no sirve responde 401 y no pasa. Quita el token, pone `X-Usuario-Id`, `X-Organizacion-Id`, `X-Rol`, `X-Sesion-Id` y `X-Correlation-ID`, y la reenvía a `analytics`. Antes de reenviar le pregunta a `auth` por el plan (`GET /api/usuarios/me/permisos/`): sin Premium vigente responde 403; con Premium agrega `X-Plan`.
   - **Servicio `analytics`:** `asistente` en `services/analytics/analytics/views.py:104`. [Paso a paso](backend.md#ruta-post-api-asistente).
   - **Base de datos y otros:** lee los datos de uso y suscripciones que junta `construir_contexto`; llama al proveedor de IA.
   - **Respuesta:** 200 con `estado`, `motivo`, `datos` y `respuesta` (de la IA o el resumen local).
4. **De vuelta en la pantalla:** la respuesta llega a la misma función del paso 1, que actualiza lo que se ve (éxito y error están descritos ahí).

#### Enviar

- **Qué botón es:** envío de formulario, definido en `frontend/web/src/components/asistente/ChatAsistente.tsx:134 (onSubmit en la línea 119; Enter del cuadro en la 128)`
- **Qué hace:** Manda la pregunta al asistente y agrega la respuesta a la conversación.
- **Cuándo se ve o se bloquea:** Solo con plan que incluye el asistente. Deshabilitado si el cuadro está vacío o solo con espacios, y deshabilitado con spinner mientras responde. Si la sesión cambió, no se manda. Cada pregunta viaja sola: el historial no se manda al backend y se pierde al salir o recargar.

**Recorrido de los datos**

1. **En la pantalla:** clic/Enter → alEnviarFormulario o alPresionarTecla → enviarBorrador → si hay texto y no hay envío en curso: alEnviar(pregunta) = enviarPregunta (useAsistente), limpia el cuadro y le devuelve el foco → la pregunta aparece como «Tú», estado 'enviando' («El asistente está respondiendo…») → POST. Éxito: se agrega el mensaje «Asistente»; si respuesta.estado no es 'ok', debajo va el aviso de respaldo (encabezado + causa + qué hacer, según el motivo). Respuesta vacía: error «El asistente no devolvió una respuesta. Intenta de nuevo.». Error: sin conexión; 403 «No tienes acceso al asistente financiero con tu cuenta.»; 502/503 «El asistente no está disponible ahora. Intenta de nuevo en unos minutos.»; 504 «El asistente tardó demasiado en responder. Intenta de nuevo.»; otro «El asistente no pudo responder. Intenta de nuevo.». En error aparece «Reintentar» y la pregunta queda en la conversación.
2. **Qué manda y a dónde:** POST /api/asistente/ con {mensaje: pregunta} — consultarAsistente (shared/src/api/asistente.ts)
3. **Llamada `POST /api/asistente/`**
   - **Capa compartida:** `consultarAsistente()` en `shared/src/api/asistente.ts:30`. Sale con `urlBase` + ruta y, si la ruta es privada, con `Authorization: Bearer`.
   - **Gateway** (`gateway/app/proxy.py`): valida el token (firma, vencimiento y que la sesión siga activa); si no sirve responde 401 y no pasa. Quita el token, pone `X-Usuario-Id`, `X-Organizacion-Id`, `X-Rol`, `X-Sesion-Id` y `X-Correlation-ID`, y la reenvía a `analytics`. Antes de reenviar le pregunta a `auth` por el plan (`GET /api/usuarios/me/permisos/`): sin Premium vigente responde 403; con Premium agrega `X-Plan`.
   - **Servicio `analytics`:** `asistente` en `services/analytics/analytics/views.py:104`. [Paso a paso](backend.md#ruta-post-api-asistente).
   - **Base de datos y otros:** lee los datos de uso y suscripciones que junta `construir_contexto`; llama al proveedor de IA.
   - **Respuesta:** 200 con `estado`, `motivo`, `datos` y `respuesta` (de la IA o el resumen local).
4. **De vuelta en la pantalla:** la respuesta llega a la misma función del paso 1, que actualiza lo que se ve (éxito y error están descritos ahí).

#### Reintentar (envío fallido)

- **Qué botón es:** botón (Boton dentro de ErrorConReintento), definido en `frontend/web/src/components/asistente/ChatAsistente.tsx:117`
- **Qué hace:** Vuelve a mandar la última pregunta que falló, sin repetirla en la conversación.
- **Cuándo se ve o se bloquea:** Solo cuando el último envío terminó en error. Mientras ese error está a la vista, «Enviar» sigue habilitado: mandar otra pregunta reemplaza el error y la pregunta fallida ya no se puede reintentar (queda en la conversación sin respuesta).

**Recorrido de los datos**

1. **En la pantalla:** clic → reintentar() → alReintentar = useAsistente.reintentar → pedirRespuesta(envio.pregunta) → 'enviando' (el botón desaparece) y el foco vuelve al cuadro → mismo desenlace que «Enviar».
2. **Qué manda y a dónde:** POST /api/asistente/ con {mensaje: pregunta guardada} — consultarAsistente
3. **Llamada `POST /api/asistente/`**
   - **Capa compartida:** `consultarAsistente()` en `shared/src/api/asistente.ts:30`. Sale con `urlBase` + ruta y, si la ruta es privada, con `Authorization: Bearer`.
   - **Gateway** (`gateway/app/proxy.py`): valida el token (firma, vencimiento y que la sesión siga activa); si no sirve responde 401 y no pasa. Quita el token, pone `X-Usuario-Id`, `X-Organizacion-Id`, `X-Rol`, `X-Sesion-Id` y `X-Correlation-ID`, y la reenvía a `analytics`. Antes de reenviar le pregunta a `auth` por el plan (`GET /api/usuarios/me/permisos/`): sin Premium vigente responde 403; con Premium agrega `X-Plan`.
   - **Servicio `analytics`:** `asistente` en `services/analytics/analytics/views.py:104`. [Paso a paso](backend.md#ruta-post-api-asistente).
   - **Base de datos y otros:** lee los datos de uso y suscripciones que junta `construir_contexto`; llama al proveedor de IA.
   - **Respuesta:** 200 con `estado`, `motivo`, `datos` y `respuesta` (de la IA o el resumen local).
4. **De vuelta en la pantalla:** la respuesta llega a la misma función del paso 1, que actualiza lo que se ve (éxito y error están descritos ahí).

## Observaciones

Lo que apareció al revisar esta área: controles que no hacen nada, código sin usar, comportamientos que conviene conocer y lo que no se pudo confirmar solo leyendo.

- Rutas HTTP confirmadas una por una en frontend/shared/src/api: informes.ts (resumen y exportar-csv), presupuesto.ts (GET y POST), calendario.ts, resumenPanel.ts, catalogos.ts, recomendaciones.ts (lista, explicar, dismiss con POST), asistente.ts (POST) y planes.ts (permisos). El prefijo /api sale de urlBase (frontend/web/src/main.tsx:11: window.ojoDesktop?.apiUrl, VITE_API_URL o http://localhost:8000/api) y el gateway reenvía todo ^api/ (gateway/config/urls.py:16) según RUTAS de gateway/config/settings.py: /api/suscripciones/ y /api/catalogos/suscripciones/ → subscriptions, /api/usuarios/ → auth, /api/recomendaciones/ y /api/asistente/ → analytics.
- Todas las llamadas pasan por pedir() (shared/src/api/cliente.ts): ante un 401 intenta renovar la sesión y repite; ese camino no está detallado control por control.
- Recomendaciones y plan: el gateway exige plan premium con la feature recomendaciones_automaticas para todo /api/recomendaciones/ (gateway/app/proxy.py:146-172) y, si no, responde 403 con {"detalle": "Esta función requiere Premium vigente"} (proxy.py:220). RecomendacionesPage no consulta el plan ni muestra un aviso de Premium como AsistentePage: por lectura de mensajeDesdeCuerpo (cliente.ts:99), a una cuenta gratuita le saldría ese texto con «Reintentar». No lo confirmé corriendo.
- «Ver planes» del asistente lleva a /perfil, no a una página de planes propia. No revisé PerfilPage porque queda fuera de esta área.
- RECOMENDACIONES_DISPONIBLES (shared/src/api/recomendaciones.ts) hoy es true; si fuera false, /recomendaciones mostraría ProximamentePage (frontend/web/src/App.tsx:118-121) y ningún control de esa pantalla existiría. USAR_DATOS_DE_EJEMPLO (shared/src/api/suscripciones.ts:10) es false.
- El Panel no tiene botón de reintento para su carga principal: si GET /api/suscripciones/ falla solo muestra «No pudimos cargar tu panel. Intenta de nuevo en unos segundos.» (DashboardPage.tsx:81) y hay que recargar la página.
- «Exportar CSV» del Panel no llama al servidor ni avisa al terminar; «Descargar CSV» de Informes sí usa GET /api/suscripciones/exportar-csv/ y muestra aviso de éxito o error.
- En el Presupuesto del Panel se puede avanzar a meses futuros sin tope; en Informes «Mes siguiente» se deshabilita en el mes actual. No hay control para borrar un presupuesto.
- El Panel y el Presupuesto comparten ?mes= y ?moneda= en la URL: las flechas del Presupuesto también cambian la cifra «al mes» del Resumen y el gráfico «Gasto por mes».
- Parecen controles pero no lo son: los interruptores de «Sin uso» y «Pruebas gratis» son <span aria-hidden> decorativos (TileListas.tsx:50 y :102); las barras de «Gasto por categoría», el anillo de «Salud del gasto», el gráfico «Gasto por mes» y la leyenda Confirmado/Previsto del calendario no tienen onClick. TileCategorias, TileSalud, Medidores, GraficoDeGastos, ResumenDelPeriodo, ComparacionDelPresupuesto, DetalleDia y Seccion no tienen controles accionables (grep sin resultados).
- EmptyState admite un botón de acción, pero RecomendacionesPage no le pasa actionLabel ni onAction: en el estado vacío no hay botón.
- No hay modales, casillas, radios, <summary>, entradas de archivo, NavLink ni paginación en esta área. El botón de mostrar/ocultar de Campo.tsx:93 es del campo de contraseña y aquí no se usa.
- No incluí los controles globales de AppLayout (barra lateral, barra superior, campana, pie): son de otra área. Los enlaces del menú a estas pantallas están en frontend/web/src/components/layout/BarraLateral.tsx:17-22 (Panel, Calendario, Consejos, Asistente, Informes).
- Agenda y Calendario usan el mismo título de cabecera («Calendario») y no comparten caché: al pasar de una vista a otra se vuelven a pedir los cobros.
- InformesPage acepta una prop cargarResumen solo para pruebas; en App.tsx se monta sin props y usa getResumenDelPeriodo. Cada cambio de mes en Informes vuelve a pedir el catálogo dentro de getResumenDelPeriodo (no reutiliza el de CatalogosContext).
- No se puede confirmar desde el frontend: los textos que arma el servidor (motivos y explicaciones de recomendaciones, mensajes 400 del presupuesto, motivo del aviso de respaldo del asistente) ni el formato exacto de «{mes de año}» en pantalla (depende de formatearMesAnio/nombreDelMes, que no abrí).

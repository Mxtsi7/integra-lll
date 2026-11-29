# Botones de la web — Suscripciones

[← Índice de botones de la web](../BOTONES-WEB.md)

57 controles en 7 pantallas y componentes. Cómo leer cada ficha está en el [índice](../BOTONES-WEB.md#cómo-leer-cada-control); lo común a toda la web, en [comunes.md](comunes.md); y el paso a paso de cada ruta dentro del backend, en [backend.md](backend.md).

## Pantallas de esta área

- Inicio (lista de suscripciones)
- Modal «Nueva suscripción»
- Modal «Editar suscripción»
- Aviso «Tienes cambios sin guardar. Si sales ahora, se pierden.» (dentro de los modales de crear y editar)
- Modal «¿Eliminar suscripción?»
- Modal «¿Cancelar {nombre}?» (desde el interruptor de la tarjeta)
- Detalle de suscripción

## Controles por pantalla

### Inicio (lista de suscripciones)

- **Ruta de la web:** /home
- **Archivo:** frontend/web/src/pages/Homepage.tsx

**Archivos que arman esta pantalla:** `pages/Homepage.tsx`, `components/subscriptions/TarjetaSuscripcion.tsx`, `components/subscriptions/pagination.tsx`, `components/subscriptions/EmptyState.tsx`, `hooks/useAvisoAlSalir.ts`, `utils/fechas.ts`, `components/subscriptions/presentacion.ts`

**De dónde salen los datos**

| Dato o llamada | De dónde sale | Función que lo trae | Dónde se usa |
|---|---|---|---|
| parámetro `?estado=` de la URL | la barra de direcciones (React Router) | — | `pages/Homepage.tsx:145` |
| parámetro `?fecha_cobro=` de la URL | la barra de direcciones (React Router) | — | `pages/Homepage.tsx:145` |
| parámetro `?orden=` de la URL | la barra de direcciones (React Router) | — | `pages/Homepage.tsx:145` |
| parámetro `?q=` de la URL | la barra de direcciones (React Router) | — | `pages/Homepage.tsx:145` |
| PATCH `/api/suscripciones/{id}/` | servicio `subscriptions` | `actualizarSuscripcion()` · shared/src/api/suscripciones.ts:229 | `pages/Homepage.tsx:487` |
| POST `/api/suscripciones/{id}/cancelar/` | servicio `subscriptions` | `cancelarSuscripcion()` · shared/src/api/suscripciones.ts:253 | `pages/Homepage.tsx:590` |
| POST `/api/suscripciones/` | servicio `subscriptions` | `crearSuscripcion()` · shared/src/api/suscripciones.ts:200 | `pages/Homepage.tsx:442` |
| DELETE `/api/suscripciones/{id}/` | servicio `subscriptions` | `eliminarSuscripcion()` · shared/src/api/suscripciones.ts:241 | `pages/Homepage.tsx:521` |
| GET `/api/suscripciones/` | servicio `subscriptions` | `getSuscripciones()` · shared/src/api/suscripciones.ts:124 | `pages/Homepage.tsx:278, 321` |
| POST `/api/suscripciones/{id}/reactivar/` | servicio `subscriptions` | `reactivarSuscripcion()` · shared/src/api/suscripciones.ts:270 | `pages/Homepage.tsx:590` |

**Variables**

| Variable | Qué es | Valor inicial | Dónde se define | Quién la cambia |
|---|---|---|---|---|
| `isLoading` | estado (useState) | true | `pages/Homepage.tsx:155` | `setIsLoading` en líneas 288, 302, 658 |
| `error` | estado (useState) | null | `pages/Homepage.tsx:157` | `setError` en líneas 301, 657 |
| `errorRecarga` | estado (useState) | null | `pages/Homepage.tsx:159` | `setErrorRecarga` en líneas 287, 299 |
| `suscripciones` | estado (useState) | [] | `pages/Homepage.tsx:161` | `setSuscripciones` en líneas 286, 444, 495, 529, 594 |
| `isAdding` | estado (useState) | false | `pages/Homepage.tsx:162` | `setIsAdding` en líneas 460, 547, 672, 694 |
| `currentPage` | estado (useState) | 1 | `pages/Homepage.tsx:163` | `setCurrentPage` en líneas 352, 378, 389 |
| `errorListado` | estado (useState) | null | `pages/Homepage.tsx:169` | `setErrorListado` en líneas 319, 341 |
| `recargaListado` | estado (useState) | 0 | `pages/Homepage.tsx:170` | `setRecargaListado` en líneas 171 |
| `addError` | estado (useState) | null | `pages/Homepage.tsx:176` | `setAddError` en líneas 438, 466, 543, 671, 693 |
| `addErroresCampos` | estado (useState) | null | `pages/Homepage.tsx:179` | `setAddErroresCampos` en líneas 439, 464, 544 |
| `editError` | estado (useState) | null | `pages/Homepage.tsx:180` | `setEditError` en líneas 475, 481, 505, 550, 815 |
| `deleteError` | estado (useState) | null | `pages/Homepage.tsx:181` | `setDeleteError` en líneas 518, 536, 566, 819 |
| `isSavingAdd` | estado (useState) | false | `pages/Homepage.tsx:184` | `setIsSavingAdd` en líneas 440, 470 |
| `isSavingEdit` | estado (useState) | false | `pages/Homepage.tsx:185` | `setIsSavingEdit` en líneas 485, 507 |
| `isDeleting` | estado (useState) | false | `pages/Homepage.tsx:186` | `setIsDeleting` en líneas 519, 538 |
| `editando` | estado (useState) | null | `pages/Homepage.tsx:189` | `setEditando` en líneas 503, 553, 816 |
| `eliminando` | estado (useState) | null | `pages/Homepage.tsx:192` | `setEliminando` en líneas 525, 567, 820 |
| `removingId` | estado (useState) | null | `pages/Homepage.tsx:194` | `setRemovingId` en líneas 526, 531 |
| `sesion` | estado (useState) | capturarSesion | `pages/Homepage.tsx:202` | no tiene función para cambiarla |
| `cambiando` | estado (useState) | () => new Set() | `pages/Homepage.tsx:215` | `setCambiando` en líneas 574, 580 |
| `cancelando` | estado (useState) | null | `pages/Homepage.tsx:217` | `setCancelando` en líneas 607, 618, 642, 652 |
| `errorCancelacion` | estado (useState) | null | `pages/Homepage.tsx:219` | `setErrorCancelacion` en líneas 588, 624, 640, 651 |
| `recargaTodas` | estado (useState) | 0 | `pages/Homepage.tsx:230` | `setRecargaTodas` en líneas 231 |
| `confirmandoDescarte` | estado (useState) | false | `pages/Homepage.tsx:238` | `setConfirmandoDescarte` en líneas 263, 448, 501, 546, 552, 558, 562 |
| `listaCargada` | referencia (useRef) | false | `pages/Homepage.tsx:160` | `.current` asignado en líneas 285 |
| `montada` | referencia (useRef) | true | `pages/Homepage.tsx:203` | `.current` asignado en líneas 205, 207 |
| `cambiosEnCurso` | referencia (useRef) | new Set<string>() | `pages/Homepage.tsx:214` | no se asigna aquí (la llena React o un hijo) |
| `idCancelando` | referencia (useRef) | null | `pages/Homepage.tsx:218` | `.current` asignado en líneas 606, 617, 641, 650 |
| `generacion` | referencia (useRef) | 0 | `pages/Homepage.tsx:223` | `.current` asignado en líneas 225 |
| `generacionListado` | referencia (useRef) | 0 | `pages/Homepage.tsx:229` | `.current` asignado en líneas 332 |
| `hayCambiosSinGuardar` | referencia (useRef) | false | `pages/Homepage.tsx:237` | `.current` asignado en líneas 240, 447, 500, 545, 551 |
| `navegacionActual` | referencia (useRef) | navegacion | `pages/Homepage.tsx:256` | `.current` asignado en líneas 258 |
| `visibles` | derivada (useMemo) | se calcula | `pages/Homepage.tsx:361` | se recalcula sola cuando cambian sus dependencias |
| `paginadas` | derivada (useMemo) | se calcula | `pages/Homepage.tsx:367` | se recalcula sola cuando cambian sus dependencias |
| `conteoPorFiltro` | derivada (useMemo) | se calcula | `pages/Homepage.tsx:420` | se recalcula sola cuando cambian sus dependencias |
| `parametros` | parámetros de la URL (useSearchParams) | claves leídas aquí: `?estado=`, `?fecha_cobro=`, `?orden=`, `?q=` | `pages/Homepage.tsx:145` | `setParametros` en líneas 395 |
| `PAGE_SIZE` | constante del archivo | 9 | `pages/Homepage.tsx:41` | fija en el código |
| `FILTROS` | constante del archivo | (lista; ver el código) | `pages/Homepage.tsx:45` | fija en el código |
| `ORDEN_PREDETERMINADO` | constante del archivo | "fecha_proximo_cobro" | `pages/Homepage.tsx:56` | fija en el código |
| `ORDENES` | constante del archivo | (lista; ver el código) | `pages/Homepage.tsx:58` | fija en el código |
| `MENSAJE_ERROR_CARGA` | constante del archivo | "No pudimos cargar tus suscripciones. Intenta de nuevo." | `pages/Homepage.tsx:130` | fija en el código |
| `MENSAJE_ERROR_RECARGA` | constante del archivo | "No pudimos actualizar el resumen y los conteos: puede que no estén a… | `pages/Homepage.tsx:131` | fija en el código |
| `MENSAJE_ERROR_LISTADO` | constante del archivo | "No pudimos cargar tus suscripciones con estos filtros. Intenta de nu… | `pages/Homepage.tsx:132` | fija en el código |
| `MENSAJE_CAMBIO_SIN_LISTADO` | constante del archivo | "Guardamos el cambio, pero no pudimos actualizar la lista. Intenta de… | `pages/Homepage.tsx:133` | fija en el código |
| `categoriaVisual` | viene del hook o contexto `usePresentacionCategoria` | lo entrega `usePresentacionCategoria` | `components/subscriptions/TarjetaSuscripcion.tsx:59` | la cambia `usePresentacionCategoria` por dentro |
| `suscripcion, onClick, onEdit, onDelete, onCambiarSeguimiento, isChangingState, isLoading, isRemoving` | props (`TarjetaSuscripcionProps`) | las pasa el componente que lo monta | `components/subscriptions/TarjetaSuscripcion.tsx:15` | las cambia el componente padre |
| `currentPage, totalItems, pageSize, onPageChange, siblingCount, className` | props (`PaginationProps`) | las pasa el componente que lo monta | `components/subscriptions/pagination.tsx:5` | las cambia el componente padre |
| `title, description, actionLabel, onAction, icon, actionIcon, className` | props (`EmptyStateProps`) | las pasa el componente que lo monta | `components/subscriptions/EmptyState.tsx:7` | las cambia el componente padre |
| `{ datos }` | viene del hook o contexto `useCatalogos` | lo entrega `useCatalogos` | `components/subscriptions/presentacion.ts:90` | la cambia `useCatalogos` por dentro |
| `CATEGORIA_VISUAL` | constante del archivo | (objeto; ver el código) | `components/subscriptions/presentacion.ts:36` | fija en el código |
| `DIAS_DE_AVISO` | constante del archivo | 2 | `components/subscriptions/presentacion.ts:53` | fija en el código |
| `ETIQUETA_FRECUENCIA` | constante del archivo | (objeto; ver el código) | `components/subscriptions/presentacion.ts:73` | fija en el código |
| `ESTADOS` | constante del archivo | (objeto; ver el código) | `components/subscriptions/presentacion.ts:99` | fija en el código |

**Controles**

#### Agregar suscripción (encabezado de la página)

- **Qué botón es:** botón (Boton primario con ícono +), definido en `frontend/web/src/pages/Homepage.tsx:668`
- **Qué hace:** Abre el modal «Nueva suscripción».
- **Cuándo se ve o se bloquea:** Va en headerAccionDerecha de AppLayout. Se muestra siempre salvo con la cuenta vacía (isEmpty = no cargando, sin error y 0 suscripciones): ahí vale undefined y el botón equivalente es el del EmptyState. Nunca se deshabilita. Se ve también durante la carga inicial y si falló la primera carga.

**Recorrido de los datos**

1. **En la pantalla:** Clic → setAddError(null) + setIsAdding(true) → se renderiza <Modal titulo="Nueva suscripción"> con NuevaSuscripcionForm (Homepage.tsx:857). Es solo estado local: no hay caso de error.
2. **Termina en el navegador:** no llama al backend.

#### Reintentar (falló la primera carga; mensaje «No pudimos cargar tus suscripciones. Intenta de nuevo.»)

- **Qué botón es:** botón (ErrorConReintento → Boton secundario s con ícono RefreshCw), definido en `frontend/web/src/pages/Homepage.tsx:686 (botón definido en frontend/web/src/components/ui/ErrorConReintento.tsx:18)`
- **Qué hace:** Vuelve a pedir la lista completa y el listado filtrado, mostrando el estado de carga.
- **Cuándo se ve o se bloquea:** Solo cuando `error` no es null (falló la primera carga y nunca hubo lista). Sin estado deshabilitado.

**Recorrido de los datos**

1. **En la pantalla:** Clic → reintentarCarga (Homepage.tsx:656): setError(null), setIsLoading(true), recargarTodas() y recargarListado() → se re-ejecutan los dos useEffect (líneas 273 y 315) → getSuscripciones recorre page=1..20 hasta que `next` sea null. Éxito: resumen, filtros y grilla. Error de la lista completa: vuelve setError(MENSAJE_ERROR_CARGA) y el mismo bloque.
2. **Qué manda y a dónde:** GET {urlBase}/suscripciones/?page=N (lista completa, sin filtros) y GET {urlBase}/suscripciones/?page=N[&estado=][&fecha_cobro=]&orden=… (listado) — getSuscripciones() de frontend/shared/src/api/suscripciones.ts:124. Contra el gateway: GET /api/suscripciones/
3. **Llamada `GET /api/suscripciones/`**
   - **Capa compartida:** `getSuscripciones()` en `shared/src/api/suscripciones.ts:124`; `getSuscripcionesPaginadas()` en `shared/src/api/suscripciones.ts:165`. Sale con `urlBase` + ruta y, si la ruta es privada, con `Authorization: Bearer`.
   - **Gateway** (`gateway/app/proxy.py`): valida el token (firma, vencimiento y que la sesión siga activa); si no sirve responde 401 y no pasa. Quita el token, pone `X-Usuario-Id`, `X-Organizacion-Id`, `X-Rol`, `X-Sesion-Id` y `X-Correlation-ID`, y la reenvía a `subscriptions`.
   - **Servicio `subscriptions`:** `SubscriptionViewSet.get_queryset` en `services/subscriptions/app/views.py:449`. [Paso a paso](backend.md#ruta-get-api-suscripciones).
   - **Base de datos y otros:** lee `subscription`.
   - **Respuesta:** 200 con la página de suscripciones. 400 si un filtro o el orden no son válidos.
4. **De vuelta en la pantalla:** la respuesta llega a la misma función del paso 1, que actualiza lo que se ve (éxito y error están descritos ahí).

#### Agregar suscripción (estado vacío «Todavía no registras suscripciones»)

- **Qué botón es:** botón (EmptyState → Boton primario con ícono +), definido en `frontend/web/src/pages/Homepage.tsx:688 (botón en frontend/web/src/components/subscriptions/EmptyState.tsx:42)`
- **Qué hace:** Abre el modal «Nueva suscripción».
- **Cuándo se ve o se bloquea:** Solo si isEmpty (carga terminada, sin error, 0 suscripciones en la cuenta). EmptyState pinta el botón solo si recibe actionLabel y onAction. Sin deshabilitado.

**Recorrido de los datos**

1. **En la pantalla:** Clic → onAction → setAddError(null) + setIsAdding(true) → aparece el modal con NuevaSuscripcionForm.
2. **Termina en el navegador:** no llama al backend.

#### Reintentar (aviso «No pudimos actualizar el resumen y los conteos: puede que no estén al día. Intenta de nuevo.»)

- **Qué botón es:** botón (Boton secundario s), definido en `frontend/web/src/pages/Homepage.tsx:718`
- **Qué hace:** Vuelve a pedir la lista completa (la que alimenta el resumen y los conteos de los filtros).
- **Cuándo se ve o se bloquea:** Solo si errorRecarga no es null (falló una recarga con una lista ya cargada). Sin deshabilitado ni indicador de carga.

**Recorrido de los datos**

1. **En la pantalla:** Clic → recargarTodas() (sube recargaTodas) → useEffect de la línea 273 → getSuscripciones(). Éxito: setSuscripciones + setErrorRecarga(null), el aviso desaparece. Error: se mantiene la última lista válida y sigue el aviso.
2. **Qué manda y a dónde:** GET {urlBase}/suscripciones/?page=N — getSuscripciones() sin consulta (frontend/shared/src/api/suscripciones.ts:124)
3. **Llamada `GET /api/suscripciones/`**
   - **Capa compartida:** `getSuscripciones()` en `shared/src/api/suscripciones.ts:124`; `getSuscripcionesPaginadas()` en `shared/src/api/suscripciones.ts:165`. Sale con `urlBase` + ruta y, si la ruta es privada, con `Authorization: Bearer`.
   - **Gateway** (`gateway/app/proxy.py`): valida el token (firma, vencimiento y que la sesión siga activa); si no sirve responde 401 y no pasa. Quita el token, pone `X-Usuario-Id`, `X-Organizacion-Id`, `X-Rol`, `X-Sesion-Id` y `X-Correlation-ID`, y la reenvía a `subscriptions`.
   - **Servicio `subscriptions`:** `SubscriptionViewSet.get_queryset` en `services/subscriptions/app/views.py:449`. [Paso a paso](backend.md#ruta-get-api-suscripciones).
   - **Base de datos y otros:** lee `subscription`.
   - **Respuesta:** 200 con la página de suscripciones. 400 si un filtro o el orden no son válidos.
4. **De vuelta en la pantalla:** la respuesta llega a la misma función del paso 1, que actualiza lo que se ve (éxito y error están descritos ahí).

#### Todas / Activas / Sin uso / Pruebas / Por confirmar / Canceladas (cada una con su conteo)

- **Qué botón es:** botones de filtro tipo alternancia (aria-pressed), grupo «Filtrar por estado», definido en `frontend/web/src/pages/Homepage.tsx:727`
- **Qué hace:** Filtra la grilla por estado de la suscripción.
- **Cuándo se ve o se bloquea:** «Todas» siempre; los demás solo si su conteo es > 0 o si es el filtro elegido (p. ej. llegó por la URL). Durante la carga inicial se ve solo «Todas» con 0 (más el elegido por URL). No se muestran con error de primera carga ni con la cuenta vacía. Sin deshabilitado.

**Recorrido de los datos**

1. **En la pantalla:** Clic → cambiarVista({filtro}) (Homepage.tsx:393) → setParametros(..., {replace:true}) → cambia `clave` → useEffect línea 315 pide el listado; mientras llega se ven 6 tarjetas esqueleto; la página vuelve a 1 (useEffect línea 351). Éxito: grilla con el resultado (más la búsqueda local por nombre). Error: aviso «No pudimos cargar tus suscripciones con estos filtros. Intenta de nuevo.» con Reintentar; la grilla queda vacía. Clic en el filtro ya elegido: la URL queda igual y no se pide nada.
2. **Qué manda y a dónde:** GET {urlBase}/suscripciones/?page=N&estado=<activo|fantasma|prueba|por_confirmar|cancelado>[&fecha_cobro=YYYY-MM-DD]&orden=<orden> — getSuscripciones(consulta). Con «Todas» no viaja estado.
3. **Llamada `GET /api/suscripciones/`**
   - **Capa compartida:** `getSuscripciones()` en `shared/src/api/suscripciones.ts:124`; `getSuscripcionesPaginadas()` en `shared/src/api/suscripciones.ts:165`. Sale con `urlBase` + ruta y, si la ruta es privada, con `Authorization: Bearer`.
   - **Gateway** (`gateway/app/proxy.py`): valida el token (firma, vencimiento y que la sesión siga activa); si no sirve responde 401 y no pasa. Quita el token, pone `X-Usuario-Id`, `X-Organizacion-Id`, `X-Rol`, `X-Sesion-Id` y `X-Correlation-ID`, y la reenvía a `subscriptions`.
   - **Servicio `subscriptions`:** `SubscriptionViewSet.get_queryset` en `services/subscriptions/app/views.py:449`. [Paso a paso](backend.md#ruta-get-api-suscripciones).
   - **Base de datos y otros:** lee `subscription`.
   - **Respuesta:** 200 con la página de suscripciones. 400 si un filtro o el orden no son válidos.
4. **De vuelta en la pantalla:** la respuesta llega a la misma función del paso 1, que actualiza lo que se ve (éxito y error están descritos ahí).
5. **A dónde lleva:** no cambia de ruta; reescribe la URL de /home con ?estado=<valor> (replace, sin entrada nueva en el historial). «Todas» quita el parámetro.

#### Fecha de cobro

- **Qué botón es:** selector de fecha (input type=date que dispara consulta), definido en `frontend/web/src/pages/Homepage.tsx:750`
- **Qué hace:** Filtra por las suscripciones cuyo próximo cobro es ese día.
- **Cuándo se ve o se bloquea:** Visible siempre que no haya error de primera carga ni cuenta vacía. Sin deshabilitado.

**Recorrido de los datos**

1. **En la pantalla:** onChange → cambiarVista({fecha}) → URL → leerVista valida con esFechaReal (una fecha inválida se trata como sin filtro) → useEffect línea 315 → listado nuevo, página 1. Error: aviso de errorListado con Reintentar.
2. **Qué manda y a dónde:** GET {urlBase}/suscripciones/?page=N[&estado=]&fecha_cobro=YYYY-MM-DD&orden=<orden> — getSuscripciones(consulta)
3. **Llamada `GET /api/suscripciones/`**
   - **Capa compartida:** `getSuscripciones()` en `shared/src/api/suscripciones.ts:124`; `getSuscripcionesPaginadas()` en `shared/src/api/suscripciones.ts:165`. Sale con `urlBase` + ruta y, si la ruta es privada, con `Authorization: Bearer`.
   - **Gateway** (`gateway/app/proxy.py`): valida el token (firma, vencimiento y que la sesión siga activa); si no sirve responde 401 y no pasa. Quita el token, pone `X-Usuario-Id`, `X-Organizacion-Id`, `X-Rol`, `X-Sesion-Id` y `X-Correlation-ID`, y la reenvía a `subscriptions`.
   - **Servicio `subscriptions`:** `SubscriptionViewSet.get_queryset` en `services/subscriptions/app/views.py:449`. [Paso a paso](backend.md#ruta-get-api-suscripciones).
   - **Base de datos y otros:** lee `subscription`.
   - **Respuesta:** 200 con la página de suscripciones. 400 si un filtro o el orden no son válidos.
4. **De vuelta en la pantalla:** la respuesta llega a la misma función del paso 1, que actualiza lo que se ve (éxito y error están descritos ahí).
5. **A dónde lleva:** no cambia de ruta; reescribe ?fecha_cobro=YYYY-MM-DD en /home (replace). Vacío quita el parámetro.

#### Ordenar por — opciones: «Próximo cobro: más cercano primero», «Próximo cobro: más lejano primero», «Nombre: de la A a la Z», «Nombre: de la Z a la A», «Monto: de menor a mayor», «Monto: de mayor a menor»

- **Qué botón es:** selector (select que dispara consulta), definido en `frontend/web/src/pages/Homepage.tsx:769`
- **Qué hace:** Cambia el orden del listado; lo ordena el backend antes de paginar.
- **Cuándo se ve o se bloquea:** Visible siempre que no haya error de primera carga ni cuenta vacía. Sin deshabilitado.

**Recorrido de los datos**

1. **En la pantalla:** onChange → cambiarVista({orden}) → URL → leerVista valida con esOrdenSuscripciones → useEffect línea 315 → listado nuevo, página 1. El ícono a la izquierda (flecha) cambia según el valor empiece o no con «-»; es decorativo, no tiene onClick.
2. **Qué manda y a dónde:** GET {urlBase}/suscripciones/?page=N[&estado=][&fecha_cobro=]&orden=<fecha_proximo_cobro|-fecha_proximo_cobro|nombre|-nombre|monto|-monto> — getSuscripciones(consulta)
3. **Llamada `GET /api/suscripciones/`**
   - **Capa compartida:** `getSuscripciones()` en `shared/src/api/suscripciones.ts:124`; `getSuscripcionesPaginadas()` en `shared/src/api/suscripciones.ts:165`. Sale con `urlBase` + ruta y, si la ruta es privada, con `Authorization: Bearer`.
   - **Gateway** (`gateway/app/proxy.py`): valida el token (firma, vencimiento y que la sesión siga activa); si no sirve responde 401 y no pasa. Quita el token, pone `X-Usuario-Id`, `X-Organizacion-Id`, `X-Rol`, `X-Sesion-Id` y `X-Correlation-ID`, y la reenvía a `subscriptions`.
   - **Servicio `subscriptions`:** `SubscriptionViewSet.get_queryset` en `services/subscriptions/app/views.py:449`. [Paso a paso](backend.md#ruta-get-api-suscripciones).
   - **Base de datos y otros:** lee `subscription`.
   - **Respuesta:** 200 con la página de suscripciones. 400 si un filtro o el orden no son válidos.
4. **De vuelta en la pantalla:** la respuesta llega a la misma función del paso 1, que actualiza lo que se ve (éxito y error están descritos ahí).
5. **A dónde lleva:** no cambia de ruta; reescribe ?orden=<valor> en /home (replace). El predeterminado (fecha_proximo_cobro) quita el parámetro.

#### Limpiar filtros (barra de controles)

- **Qué botón es:** botón (Boton sutil s con ícono FilterX), definido en `frontend/web/src/pages/Homepage.tsx:785`
- **Qué hace:** Vuelve a Todas, sin fecha, orden predeterminado y sin búsqueda.
- **Cuándo se ve o se bloquea:** Solo si hayFiltros (estado ≠ todas, o fecha, u orden distinto del predeterminado, o búsqueda). Sin deshabilitado.

**Recorrido de los datos**

1. **En la pantalla:** Clic → limpiarFiltros (línea 418) → cambiarVista({filtro:'todas', fecha:'', orden:predeterminado, busqueda:''}) → cambia la clave → useEffect 315 → listado; página 1. El cuadro de búsqueda de la barra superior se vacía porque sigue a ?q=.
2. **Qué manda y a dónde:** GET {urlBase}/suscripciones/?page=N&orden=fecha_proximo_cobro — getSuscripciones(consulta). Solo si cambió estado, fecha u orden; si solo había búsqueda no se pide nada (la búsqueda es local).
3. **Llamada `GET /api/suscripciones/`**
   - **Capa compartida:** `getSuscripciones()` en `shared/src/api/suscripciones.ts:124`; `getSuscripcionesPaginadas()` en `shared/src/api/suscripciones.ts:165`. Sale con `urlBase` + ruta y, si la ruta es privada, con `Authorization: Bearer`.
   - **Gateway** (`gateway/app/proxy.py`): valida el token (firma, vencimiento y que la sesión siga activa); si no sirve responde 401 y no pasa. Quita el token, pone `X-Usuario-Id`, `X-Organizacion-Id`, `X-Rol`, `X-Sesion-Id` y `X-Correlation-ID`, y la reenvía a `subscriptions`.
   - **Servicio `subscriptions`:** `SubscriptionViewSet.get_queryset` en `services/subscriptions/app/views.py:449`. [Paso a paso](backend.md#ruta-get-api-suscripciones).
   - **Base de datos y otros:** lee `subscription`.
   - **Respuesta:** 200 con la página de suscripciones. 400 si un filtro o el orden no son válidos.
4. **De vuelta en la pantalla:** la respuesta llega a la misma función del paso 1, que actualiza lo que se ve (éxito y error están descritos ahí).
5. **A dónde lleva:** no cambia de ruta; quita estado, fecha_cobro, orden y q de la URL de /home (replace)

#### Reintentar (aviso del listado: «No pudimos cargar tus suscripciones con estos filtros. Intenta de nuevo.» o «Guardamos el cambio, pero no pudimos actualizar la lista. Intenta de nuevo.»)

- **Qué botón es:** botón (Boton secundario s), definido en `frontend/web/src/pages/Homepage.tsx:800`
- **Qué hace:** Vuelve a pedir el listado con los filtros y el orden actuales.
- **Cuándo se ve o se bloquea:** Solo si errorListado no es null. Sin deshabilitado.

**Recorrido de los datos**

1. **En la pantalla:** Clic → recargarListado() → useEffect línea 315 (parte con setErrorListado(null): el aviso se quita y, si no hay items de la clave actual, se ven esqueletos). Éxito: grilla. Error: vuelve el aviso (el segundo texto sale cuando la lista visible es anterior a una escritura ya confirmada).
2. **Qué manda y a dónde:** GET {urlBase}/suscripciones/?page=N[&estado=][&fecha_cobro=]&orden=… — getSuscripciones(consulta)
3. **Llamada `GET /api/suscripciones/`**
   - **Capa compartida:** `getSuscripciones()` en `shared/src/api/suscripciones.ts:124`; `getSuscripcionesPaginadas()` en `shared/src/api/suscripciones.ts:165`. Sale con `urlBase` + ruta y, si la ruta es privada, con `Authorization: Bearer`.
   - **Gateway** (`gateway/app/proxy.py`): valida el token (firma, vencimiento y que la sesión siga activa); si no sirve responde 401 y no pasa. Quita el token, pone `X-Usuario-Id`, `X-Organizacion-Id`, `X-Rol`, `X-Sesion-Id` y `X-Correlation-ID`, y la reenvía a `subscriptions`.
   - **Servicio `subscriptions`:** `SubscriptionViewSet.get_queryset` en `services/subscriptions/app/views.py:449`. [Paso a paso](backend.md#ruta-get-api-suscripciones).
   - **Base de datos y otros:** lee `subscription`.
   - **Respuesta:** 200 con la página de suscripciones. 400 si un filtro o el orden no son válidos.
4. **De vuelta en la pantalla:** la respuesta llega a la misma función del paso 1, que actualiza lo que se ve (éxito y error están descritos ahí).

#### aria-label «Ver {nombre}» (cuerpo de la tarjeta: ícono, nombre, categoría, monto, próximo cobro)

- **Qué botón es:** botón (todo el cuerpo de la tarjeta), definido en `frontend/web/src/components/subscriptions/TarjetaSuscripcion.tsx:88`
- **Qué hace:** Abre el detalle de esa suscripción.
- **Cuándo se ve o se bloquea:** Una por suscripción de la página actual (9 por página). No existe en las tarjetas esqueleto (aria-hidden). No se deshabilita mientras se cancela/reactiva ni durante el fade-out de eliminación.

**Recorrido de los datos**

1. **En la pantalla:** Clic → onClick(suscripcion) → handleClick (Homepage.tsx:433) → navigate(`/suscripciones/${id}`). Si hubiera un formulario con cambios sin guardar, useBlocker retiene la navegación y muestra el aviso (en la práctica el modal tapa la tarjeta).
2. **Qué manda y a dónde:** ninguna en el clic (el detalle, al montar, hace GET {urlBase}/suscripciones/{id}/ y GET {urlBase}/suscripciones/{id}/uso/)
3. **Llamada `GET /api/suscripciones/{id}/`**
   - **Capa compartida:** `getSuscripcion()` en `shared/src/api/suscripciones.ts:211`. Sale con `urlBase` + ruta y, si la ruta es privada, con `Authorization: Bearer`.
   - **Gateway** (`gateway/app/proxy.py`): valida el token (firma, vencimiento y que la sesión siga activa); si no sirve responde 401 y no pasa. Quita el token, pone `X-Usuario-Id`, `X-Organizacion-Id`, `X-Rol`, `X-Sesion-Id` y `X-Correlation-ID`, y la reenvía a `subscriptions`.
   - **Servicio `subscriptions`:** `SubscriptionViewSet.get_queryset` en `services/subscriptions/app/views.py:449`. [Paso a paso](backend.md#ruta-get-api-suscripciones-id).
   - **Base de datos y otros:** lee `subscription`.
   - **Respuesta:** 200 con la suscripción. 404 si no existe, fue eliminada o es de otra organización.
4. **Llamada `GET /api/suscripciones/{id}/uso/`**
   - **Capa compartida:** `getUsos()` en `shared/src/api/suscripciones.ts:299`; `getHistorialUso()` en `shared/src/api/suscripciones.ts:304`. Sale con `urlBase` + ruta y, si la ruta es privada, con `Authorization: Bearer`.
   - **Gateway** (`gateway/app/proxy.py`): valida el token (firma, vencimiento y que la sesión siga activa); si no sirve responde 401 y no pasa. Quita el token, pone `X-Usuario-Id`, `X-Organizacion-Id`, `X-Rol`, `X-Sesion-Id` y `X-Correlation-ID`, y la reenvía a `subscriptions`.
   - **Servicio `subscriptions`:** `SubscriptionViewSet.uso` en `services/subscriptions/app/views.py:1400`. [Paso a paso](backend.md#ruta-get-api-suscripciones-id-uso).
   - **Base de datos y otros:** lee `registro_uso`.
   - **Respuesta:** 200 con la lista de registros de uso.
5. **De vuelta en la pantalla:** la respuesta llega a la misma función del paso 1, que actualiza lo que se ve (éxito y error están descritos ahí).
6. **A dónde lleva:** /suscripciones/:id

#### aria-label «Seguimiento de cobros de {nombre}»; title «Dejar de seguir sus cobros» (encendido) / «Volver a seguir sus cobros» (apagado); texto al lado: etiqueta del estado o «Guardando…»

- **Qué botón es:** interruptor (button role=switch, aria-checked), definido en `frontend/web/src/components/subscriptions/TarjetaSuscripcion.tsx:118`
- **Qué hace:** Apagado→encendido: reactiva de inmediato la suscripción cancelada. Encendido→apagado: abre la confirmación de cancelar (todavía no llama a la API).
- **Cuándo se ve o se bloquea:** Solo si la tarjeta recibe onCambiarSeguimiento (en Inicio siempre; sin ella se muestra una Insignia no accionable). Encendido para todo estado ≠ cancelado. Mientras se guarda usa aria-disabled + aria-busy (no `disabled`, para no perder el foco) y el onClick se ignora.

**Recorrido de los datos**

1. **En la pantalla:** Clic → si isChangingState no hace nada → onCambiarSeguimiento → cambiarSeguimiento (Homepage.tsx:634): corta si la sesión cambió. Si estado === 'cancelado': aplicarSeguimiento(s,'reactivar') (línea 586) → reservarCambio (bloquea la tarjeta, «Guardando…») → POST reactivar → éxito: invalida lecturas, reemplaza la suscripción en la lista completa y en la grilla (si ya no calza con el filtro actual, sale de la grilla), recargarListado() y toast de éxito «Reactivaste {nombre}. Volvemos a contar sus cobros.». Error: toast de error (sin conexión / 403 «No tienes permiso para reactivar esta suscripción.» / mensaje del backend si status < 500 / «No pudimos reactivar la suscripción. Intenta de nuevo.»); con 404 el toast dice «Esta suscripción ya no existe. Actualizamos tu lista.» y se recargan lista completa y listado. Si no está cancelada: setErrorCancelacion(null) + setCancelando(suscripcion) → se abre el modal «¿Cancelar {nombre}?».
2. **Qué manda y a dónde:** Al reactivar: POST {urlBase}/suscripciones/{id}/reactivar/ — reactivarSuscripcion() (frontend/shared/src/api/suscripciones.ts:270), sin cuerpo; después GET {urlBase}/suscripciones/?page=N&… del listado. Al apagar: ninguna en este clic (la hace «Cancelar suscripción» del modal).
3. **Llamada `POST /api/suscripciones/{id}/reactivar/`**
   - **Capa compartida:** `reactivarSuscripcion()` en `shared/src/api/suscripciones.ts:270`. Sale con `urlBase` + ruta y, si la ruta es privada, con `Authorization: Bearer`.
   - **Gateway** (`gateway/app/proxy.py`): valida el token (firma, vencimiento y que la sesión siga activa); si no sirve responde 401 y no pasa. Quita el token, pone `X-Usuario-Id`, `X-Organizacion-Id`, `X-Rol`, `X-Sesion-Id` y `X-Correlation-ID`, y la reenvía a `subscriptions`.
   - **Servicio `subscriptions`:** `SubscriptionViewSet.reactivar` en `services/subscriptions/app/views.py:1282`. [Paso a paso](backend.md#ruta-post-api-suscripciones-id-reactivar).
   - **Base de datos y otros:** actualiza `subscription`; crea filas en `subscription_state_transition` y en `subscription_event_outbox`.
   - **Respuesta:** 200 con la suscripción activa. 400 si la transición no está permitida, 404 si no existe.
4. **Llamada `GET /api/suscripciones/`**
   - **Capa compartida:** `getSuscripciones()` en `shared/src/api/suscripciones.ts:124`; `getSuscripcionesPaginadas()` en `shared/src/api/suscripciones.ts:165`. Sale con `urlBase` + ruta y, si la ruta es privada, con `Authorization: Bearer`.
   - **Gateway** (`gateway/app/proxy.py`): valida el token (firma, vencimiento y que la sesión siga activa); si no sirve responde 401 y no pasa. Quita el token, pone `X-Usuario-Id`, `X-Organizacion-Id`, `X-Rol`, `X-Sesion-Id` y `X-Correlation-ID`, y la reenvía a `subscriptions`.
   - **Servicio `subscriptions`:** `SubscriptionViewSet.get_queryset` en `services/subscriptions/app/views.py:449`. [Paso a paso](backend.md#ruta-get-api-suscripciones).
   - **Base de datos y otros:** lee `subscription`.
   - **Respuesta:** 200 con la página de suscripciones. 400 si un filtro o el orden no son válidos.
5. **De vuelta en la pantalla:** la respuesta llega a la misma función del paso 1, que actualiza lo que se ve (éxito y error están descritos ahí).

#### aria-label «Editar {nombre}», title «Editar» (ícono lápiz)

- **Qué botón es:** botón de ícono, definido en `frontend/web/src/components/subscriptions/TarjetaSuscripcion.tsx:146`
- **Qué hace:** Abre el modal «Editar suscripción» con los datos de esa suscripción.
- **Cuándo se ve o se bloquea:** Se muestra si se pasa onEdit (en Inicio siempre). disabled mientras esa tarjeta está cancelando/reactivando (isChangingState).

**Recorrido de los datos**

1. **En la pantalla:** Clic → onEdit → setEditError(null) + setEditando(suscripcion) (Homepage.tsx:814) → <Modal titulo="Editar suscripción" descripcion={nombre}> con EditarSuscripcionForm precargado vía aFormulario().
2. **Termina en el navegador:** no llama al backend.

#### aria-label «Eliminar {nombre}», title «Eliminar» (ícono basurero)

- **Qué botón es:** botón de ícono (peligro), definido en `frontend/web/src/components/subscriptions/TarjetaSuscripcion.tsx:158`
- **Qué hace:** Abre la confirmación «¿Eliminar suscripción?».
- **Cuándo se ve o se bloquea:** Se muestra si se pasa onDelete (en Inicio siempre). disabled mientras isChangingState.

**Recorrido de los datos**

1. **En la pantalla:** Clic → onDelete → setDeleteError(null) + setEliminando(suscripcion) (Homepage.tsx:818) → <Modal tipo="alerta"> con EliminarSuscripcionDialog.
2. **Termina en el navegador:** no llama al backend. ninguna (la hace el botón «Eliminar» del modal)

#### Limpiar filtros (estado «Ninguna suscripción coincide»)

- **Qué botón es:** botón (EmptyState → Boton primario con ícono FilterX), definido en `frontend/web/src/pages/Homepage.tsx:832 (botón en frontend/web/src/components/subscriptions/EmptyState.tsx:42)`
- **Qué hace:** Igual que el «Limpiar filtros» de la barra: vuelve a la vista predeterminada.
- **Cuándo se ve o se bloquea:** El bloque aparece cuando la grilla ya cargó, hay items de la clave actual y visibles.length === 0. El botón solo si hayFiltros; sin filtros se ve «No encontramos suscripciones para mostrar.» sin botón.

**Recorrido de los datos**

1. **En la pantalla:** Clic → onAction = limpiarFiltros → cambiarVista(...) → listado nuevo, página 1.
2. **Qué manda y a dónde:** GET {urlBase}/suscripciones/?page=N&orden=fecha_proximo_cobro — getSuscripciones(consulta), si cambió estado/fecha/orden
3. **Llamada `GET /api/suscripciones/`**
   - **Capa compartida:** `getSuscripciones()` en `shared/src/api/suscripciones.ts:124`; `getSuscripcionesPaginadas()` en `shared/src/api/suscripciones.ts:165`. Sale con `urlBase` + ruta y, si la ruta es privada, con `Authorization: Bearer`.
   - **Gateway** (`gateway/app/proxy.py`): valida el token (firma, vencimiento y que la sesión siga activa); si no sirve responde 401 y no pasa. Quita el token, pone `X-Usuario-Id`, `X-Organizacion-Id`, `X-Rol`, `X-Sesion-Id` y `X-Correlation-ID`, y la reenvía a `subscriptions`.
   - **Servicio `subscriptions`:** `SubscriptionViewSet.get_queryset` en `services/subscriptions/app/views.py:449`. [Paso a paso](backend.md#ruta-get-api-suscripciones).
   - **Base de datos y otros:** lee `subscription`.
   - **Respuesta:** 200 con la página de suscripciones. 400 si un filtro o el orden no son válidos.
4. **De vuelta en la pantalla:** la respuesta llega a la misma función del paso 1, que actualiza lo que se ve (éxito y error están descritos ahí).
5. **A dónde lleva:** no cambia de ruta; limpia los parámetros de /home (replace)

#### aria-label «Página anterior» (ícono ‹)

- **Qué botón es:** botón de paginación, definido en `frontend/web/src/components/subscriptions/pagination.tsx:71`
- **Qué hace:** Va a la página anterior de la grilla.
- **Cuándo se ve o se bloquea:** El componente entero no se pinta con 1 página o menos (≤ 9 visibles) ni mientras carga la grilla. disabled en la página 1.

**Recorrido de los datos**

1. **En la pantalla:** Clic → goTo(currentPage-1) → onPageChange = setCurrentPage (Homepage.tsx:851) → se recalcula `paginadas`. Sin caso de error.
2. **Termina en el navegador:** no llama al backend. ninguna: la paginación es local sobre lo ya descargado (PAGE_SIZE = 9)
3. **A dónde lleva:** no navega (la página no vive en la URL)

#### Números de página: 1, 2, … N (con «…» no clicable entre medio)

- **Qué botón es:** botones de paginación (aria-current=page en la actual), definido en `frontend/web/src/components/subscriptions/pagination.tsx:87`
- **Qué hace:** Salta a esa página de la grilla.
- **Cuándo se ve o se bloquea:** Solo con más de una página. El de la página actual no está deshabilitado, pero el clic no hace nada (goTo ignora la misma página).

**Recorrido de los datos**

1. **En la pantalla:** Clic → goTo(page) → si es distinta de la actual, setCurrentPage(page). Se muestran la 1, la última y la actual ±1 (siblingCount=1); el resto se resume con «…» (span, no es control).
2. **Termina en el navegador:** no llama al backend.

#### aria-label «Página siguiente» (ícono ›)

- **Qué botón es:** botón de paginación, definido en `frontend/web/src/components/subscriptions/pagination.tsx:99`
- **Qué hace:** Va a la página siguiente de la grilla.
- **Cuándo se ve o se bloquea:** Solo con más de una página. disabled en la última página.

**Recorrido de los datos**

1. **En la pantalla:** Clic → goTo(currentPage+1) → setCurrentPage.
2. **Termina en el navegador:** no llama al backend.

#### Buscar una suscripción (placeholder y aria-label del cuadro de la barra superior)

- **Qué botón es:** envío de formulario (role=search, onSubmit) + campo type=search que filtra al escribir, definido en `frontend/web/src/components/layout/BarraSuperior.tsx:79 (input en la línea 81)`
- **Qué hace:** Filtra la grilla de Inicio por nombre (ignora mayúsculas y tildes). Es de la barra superior global, pero su efecto es sobre esta pantalla.
- **Cuándo se ve o se bloquea:** Aparece en todas las páginas con AppLayout. Sin deshabilitado. Está fuera de los archivos de partida; se incluye porque es la única forma de fijar ?q=.

**Recorrido de los datos**

1. **En la pantalla:** Escribir → alEscribir → si estás en /home, navigate(urlDeBusqueda(valor.trim()), {replace:true}) → Homepage lee q, filtra `visibles`, vuelve a la página 1 y muestra «Buscando «texto»» junto a los filtros (span, no es control). Enter → enviar → navigate(urlDeBusqueda(...)).
2. **Termina en el navegador:** no llama al backend. ninguna: el filtro por nombre se aplica en el navegador sobre el listado ya traído (Homepage.tsx:361)
3. **A dónde lleva:** En /home: reescribe ?q= conservando los demás filtros (replace mientras escribes; Enter hace navigate sin replace). Desde otra página: Enter lleva a /home?q=<texto> (sin texto, a /home).

### Modal «Nueva suscripción»

- **Ruta de la web:** /home
- **Archivo:** frontend/web/src/components/subscriptions/NuevaSuscripcionForm.tsx

**Archivos que arman esta pantalla:** `components/subscriptions/NuevaSuscripcionForm.tsx`

**De dónde salen los datos**

No llama al backend ni lee la URL o el almacenamiento por su cuenta: trabaja con lo que le pasan por props o por contexto (ver Variables).

**Variables**

| Variable | Qué es | Valor inicial | Dónde se define | Quién la cambia |
|---|---|---|---|---|
| `formData` | estado (useState) | EMPTY_FORM() | `components/subscriptions/NuevaSuscripcionForm.tsx:139` | `setFormData` en líneas 162, 206, 260 |
| `errores` | estado (useState) | {} | `components/subscriptions/NuevaSuscripcionForm.tsx:189` | `setErrores` en líneas 200, 209, 234, 261 |
| `erroresGenerales` | estado (useState) | [] | `components/subscriptions/NuevaSuscripcionForm.tsx:190` | `setErroresGenerales` en líneas 196, 201, 235 |
| `{ datos, cargando, error: errorCatalogo }` | viene del hook o contexto `useCatalogos` | lo entrega `useCatalogos` | `components/subscriptions/NuevaSuscripcionForm.tsx:142` | la cambia `useCatalogos` por dentro |
| `EMPTY_FORM` | constante del archivo | (): NuevaSuscripcionFormData => ({ | `components/subscriptions/NuevaSuscripcionForm.tsx:58` | fija en el código |
| `ID_CAMPO` | constante del archivo | (objeto; ver el código) | `components/subscriptions/NuevaSuscripcionForm.tsx:87` | fija en el código |
| `ORDEN_CAMPOS` | constante del archivo | Object.keys(ID_CAMPO) as CampoSuscripcion[] | `components/subscriptions/NuevaSuscripcionForm.tsx:96` | fija en el código |
| `CAMPO_DESDE_API` | constante del archivo | (objeto; ver el código) | `components/subscriptions/NuevaSuscripcionForm.tsx:99` | fija en el código |
| `CAMPO_DEL_ERROR` | constante del archivo | (objeto; ver el código) | `components/subscriptions/NuevaSuscripcionForm.tsx:110` | fija en el código |
| `onAdd, onCancel, isSaving, error, erroresCampos, onCambiosSinGuardar` | props (`NuevaSuscripcionFormProps`) | las pasa el componente que lo monta | `components/subscriptions/NuevaSuscripcionForm.tsx:31` | las cambia el componente padre |

**Controles**

#### aria-label «Cerrar» (X del modal; también Escape y clic en el fondo)

- **Qué botón es:** botón de ícono del modal, definido en `frontend/web/src/components/ui/Modal.tsx:148 (fondo: Modal.tsx:124; Escape: Modal.tsx:86)`
- **Qué hace:** Cierra el modal; si hay cambios sin guardar, muestra antes el aviso de descarte.
- **Cuándo se ve o se bloquea:** Siempre visible en el modal. No se deshabilita mientras se guarda. El cierre por clic en el fondo solo aplica a modales tipo 'dialogo' (este lo es). Escape solo cierra el modal de más arriba.

**Recorrido de los datos**

1. **En la pantalla:** Clic → alCerrar = intentarCerrarAgregar (Homepage.tsx:557) → si hayCambiosSinGuardar.current: setConfirmandoDescarte(true) y aparece AvisoCambiosSinGuardar dentro del mismo modal; si no: cerrarAgregar() (limpia errores y setIsAdding(false)).
2. **Termina en el navegador:** no llama al backend.

#### «Actualizar opciones» / «Reintentar opciones» (si falló la carga del catálogo)

- **Qué botón es:** botón (Boton sutil s), definido en `frontend/web/src/context/CatalogosContext.tsx:58 (montado en NuevaSuscripcionForm.tsx:275)`
- **Qué hace:** Vuelve a pedir el catálogo de monedas, categorías y frecuencias.
- **Cuándo se ve o se bloquea:** Siempre visible arriba del formulario (fuera del fieldset: no se deshabilita al guardar). disabled mientras `cargando`.

**Recorrido de los datos**

1. **En la pantalla:** Clic → recargar() del CatalogosProvider → setCargando(true), se ve «Cargando opciones…» y el fieldset queda deshabilitado → éxito: setDatos, los selectores se llenan y se completan los predeterminados; error: «No pudimos cargar las opciones. Intenta de nuevo.» y el botón pasa a decir «Reintentar opciones». Si carga pero no hay opciones activas: «No hay opciones disponibles. Intenta actualizar las opciones.».
2. **Qué manda y a dónde:** GET {urlBase}/catalogos/suscripciones/?incluir_inactivos=true — getCatalogosSuscripciones() (frontend/shared/src/api/catalogos.ts:19); en el gateway /api/catalogos/suscripciones/ → subscriptions
3. **Llamada `GET /api/catalogos/suscripciones/`**
   - **Capa compartida:** `getCatalogosSuscripciones()` en `shared/src/api/catalogos.ts:19`. Sale con `urlBase` + ruta y, si la ruta es privada, con `Authorization: Bearer`.
   - **Gateway** (`gateway/app/proxy.py`): valida el token (firma, vencimiento y que la sesión siga activa); si no sirve responde 401 y no pasa. Quita el token, pone `X-Usuario-Id`, `X-Organizacion-Id`, `X-Rol`, `X-Sesion-Id` y `X-Correlation-ID`, y la reenvía a `subscriptions`.
   - **Servicio `subscriptions`:** `CatalogosSuscripcionesView.get` en `services/subscriptions/app/catalogos_api.py:29`. [Paso a paso](backend.md#ruta-get-api-catalogos-suscripciones).
   - **Base de datos y otros:** lee `moneda` y `categoria_suscripcion`.
   - **Respuesta:** 200 con `monedas`, `categorias`, `frecuencias` y `predeterminados`.
4. **De vuelta en la pantalla:** la respuesta llega a la misma función del paso 1, que actualiza lo que se ve (éxito y error están descritos ahí).

#### Servicio (placeholder «Netflix, Spotify, el gimnasio…»)

- **Qué botón es:** campo de texto, definido en `frontend/web/src/components/subscriptions/NuevaSuscripcionForm.tsx:277`
- **Qué hace:** Nombre de la suscripción.
- **Cuándo se ve o se bloquea:** Deshabilitado con el fieldset mientras isSaving o el catálogo no está listo.

**Recorrido de los datos**

1. **En la pantalla:** onChange → handleChange('nombre') → estado local, borra su error y recalcula hayCambios. Recibe el foco al abrir (autoFocus).
2. **Termina en el navegador:** no llama al backend.

#### Monto (placeholder «0»)

- **Qué botón es:** campo de texto con teclado decimal (type=text, inputMode=decimal), definido en `frontend/web/src/components/subscriptions/NuevaSuscripcionForm.tsx:293`
- **Qué hace:** Monto del cobro; acepta coma decimal.
- **Cuándo se ve o se bloquea:** Deshabilitado con el fieldset.

**Recorrido de los datos**

1. **En la pantalla:** onChange → handleChange('monto') → estado local y borra su error. Se valida al enviar (validarSuscripcion/parsearMonto).
2. **Termina en el navegador:** no llama al backend.

#### Moneda

- **Qué botón es:** selector, definido en `frontend/web/src/components/subscriptions/NuevaSuscripcionForm.tsx:305`
- **Qué hace:** Elige la moneda (solo opciones activas del catálogo).
- **Cuándo se ve o se bloquea:** Deshabilitado con el fieldset mientras isSaving o el catálogo no está listo. Si el valor no está entre las activas aparece la opción «Selecciona una moneda».

**Recorrido de los datos**

1. **En la pantalla:** onChange → handleChange('moneda') → actualiza formData, borra el error de ese campo y recalcula hayCambios (avisa a Homepage vía onCambiosSinGuardar).
2. **Termina en el navegador:** no llama al backend.

#### Se cobra

- **Qué botón es:** selector, definido en `frontend/web/src/components/subscriptions/NuevaSuscripcionForm.tsx:323`
- **Qué hace:** Elige la frecuencia de cobro.
- **Cuándo se ve o se bloquea:** Deshabilitado por el fieldset. Opción «Selecciona frecuencia» solo si está vacío.

**Recorrido de los datos**

1. **En la pantalla:** onChange → handleChange('frecuencia') → estado local y borra su error.
2. **Termina en el navegador:** no llama al backend.

#### Categoría

- **Qué botón es:** selector, definido en `frontend/web/src/components/subscriptions/NuevaSuscripcionForm.tsx:337`
- **Qué hace:** Elige la categoría (solo activas).
- **Cuándo se ve o se bloquea:** Deshabilitado por el fieldset. Opción «Selecciona una categoría» si el valor no está entre las activas.

**Recorrido de los datos**

1. **En la pantalla:** onChange → handleChange('categoria') → estado local y borra su error.
2. **Termina en el navegador:** no llama al backend.

#### Próximo cobro

- **Qué botón es:** selector de fecha (input type=date), definido en `frontend/web/src/components/subscriptions/NuevaSuscripcionForm.tsx:353`
- **Qué hace:** Fecha del próximo cobro; viaja como fecha_proximo_cobro (YYYY-MM-DD).
- **Cuándo se ve o se bloquea:** Deshabilitado por el fieldset.

**Recorrido de los datos**

1. **En la pantalla:** onChange → handleChange('fechaDeCobro') → estado local y borra su error.
2. **Termina en el navegador:** no llama al backend.

#### Está en período de prueba gratis

- **Qué botón es:** casilla, definido en `frontend/web/src/components/subscriptions/NuevaSuscripcionForm.tsx:364`
- **Qué hace:** Marca la suscripción como prueba: muestra el campo «Termina la prueba» y hace que se cree con estado 'prueba' y fin_prueba.
- **Cuándo se ve o se bloquea:** Deshabilitada por el fieldset (isSaving o catálogo no listo).

**Recorrido de los datos**

1. **En la pantalla:** onChange → handleChange('enPrueba', checked) → aparece/desaparece «Termina la prueba» (línea 373) y se borra el error de finPrueba. Al enviar: estado = 'prueba' y se agrega fin_prueba; desmarcada: estado = 'activo'.
2. **Termina en el navegador:** no llama al backend.

#### Termina la prueba (ayuda: «Te avisamos antes de que empiece a cobrar.»)

- **Qué botón es:** selector de fecha (input type=date), definido en `frontend/web/src/components/subscriptions/NuevaSuscripcionForm.tsx:373`
- **Qué hace:** Fecha en que termina la prueba gratis; viaja como fin_prueba.
- **Cuándo se ve o se bloquea:** Solo si la casilla de prueba está marcada. Deshabilitado por el fieldset.

**Recorrido de los datos**

1. **En la pantalla:** onChange → handleChange('finPrueba') → estado local y borra su error.
2. **Termina en el navegador:** no llama al backend.

#### Cancelar

- **Qué botón es:** botón (Boton secundario), definido en `frontend/web/src/components/subscriptions/NuevaSuscripcionForm.tsx:387`
- **Qué hace:** Cierra el formulario; con cambios sin guardar pregunta antes.
- **Cuándo se ve o se bloquea:** disabled mientras isSaving.

**Recorrido de los datos**

1. **En la pantalla:** Clic → onCancel = intentarCerrarAgregar (Homepage.tsx:557) → con cambios: aparece AvisoCambiosSinGuardar; sin cambios: cerrarAgregar() cierra el modal.
2. **Termina en el navegador:** no llama al backend.

#### «Guardar suscripción» / «Guardando…»

- **Qué botón es:** envío de formulario (Boton type=submit; onSubmit en la línea 268), definido en `frontend/web/src/components/subscriptions/NuevaSuscripcionForm.tsx:390`
- **Qué hace:** Valida y crea la suscripción.
- **Cuándo se ve o se bloquea:** disabled si el catálogo no está listo (!listo) o si moneda/categoría/frecuencia elegidas no están entre las opciones activas (!seleccionValida). Mientras isSaving muestra spinner + «Guardando…» y queda deshabilitado (prop cargando).

**Recorrido de los datos**

1. **En la pantalla:** Submit → handleSubmit (línea 216): si el catálogo no está listo o isSaving, no hace nada → validarSuscripcion() local; con errores los pinta junto a cada campo y enfoca el primero, sin llamar a la API → onAdd = handleAdd (Homepage.tsx:437): setIsSavingAdd(true) → crearSuscripcion. Éxito: invalida lecturas, agrega a la lista completa, limpia el aviso de cambios; si no había navegación retenida, quita los filtros de estado y fecha (cambiarVista), recarga el listado y deja anotado ir a la página donde quedó la nueva; cierra el modal y el formulario se reinicia. Error con `campos` (400 de validación): los errores van junto a cada campo y el foco al primero; los que no son de un campo van arriba. Otro error: mensaje arriba (el del ErrorDeApi o «No pudimos crear la suscripción. Intenta de nuevo.»); lo escrito se conserva. No hay toast de éxito.
2. **Qué manda y a dónde:** POST {urlBase}/suscripciones/ — crearSuscripcion() (frontend/shared/src/api/suscripciones.ts:200). Cuerpo: nombre, monto (número), moneda, frecuencia, fecha_proximo_cobro (YYYY-MM-DD), categoria, estado ('activo' o 'prueba') y fin_prueba si es prueba. Después: GET {urlBase}/suscripciones/?page=N&orden=… para refrescar el listado.
3. **Llamada `POST /api/suscripciones/`**
   - **Capa compartida:** `crearSuscripcion()` en `shared/src/api/suscripciones.ts:200`. Sale con `urlBase` + ruta y, si la ruta es privada, con `Authorization: Bearer`.
   - **Gateway** (`gateway/app/proxy.py`): valida el token (firma, vencimiento y que la sesión siga activa); si no sirve responde 401 y no pasa. Quita el token, pone `X-Usuario-Id`, `X-Organizacion-Id`, `X-Rol`, `X-Sesion-Id` y `X-Correlation-ID`, y la reenvía a `subscriptions`.
   - **Servicio `subscriptions`:** `SubscriptionViewSet.perform_create` en `services/subscriptions/app/views.py:526`. [Paso a paso](backend.md#ruta-post-api-suscripciones).
   - **Base de datos y otros:** crea filas en `subscription` y en `subscription_event_outbox`.
   - **Respuesta:** 201 con la suscripción creada. 400 con los errores por campo.
4. **Llamada `GET /api/suscripciones/`**
   - **Capa compartida:** `getSuscripciones()` en `shared/src/api/suscripciones.ts:124`; `getSuscripcionesPaginadas()` en `shared/src/api/suscripciones.ts:165`. Sale con `urlBase` + ruta y, si la ruta es privada, con `Authorization: Bearer`.
   - **Gateway** (`gateway/app/proxy.py`): valida el token (firma, vencimiento y que la sesión siga activa); si no sirve responde 401 y no pasa. Quita el token, pone `X-Usuario-Id`, `X-Organizacion-Id`, `X-Rol`, `X-Sesion-Id` y `X-Correlation-ID`, y la reenvía a `subscriptions`.
   - **Servicio `subscriptions`:** `SubscriptionViewSet.get_queryset` en `services/subscriptions/app/views.py:449`. [Paso a paso](backend.md#ruta-get-api-suscripciones).
   - **Base de datos y otros:** lee `subscription`.
   - **Respuesta:** 200 con la página de suscripciones. 400 si un filtro o el orden no son válidos.
5. **De vuelta en la pantalla:** la respuesta llega a la misma función del paso 1, que actualiza lo que se ve (éxito y error están descritos ahí).
6. **A dónde lleva:** no navega (si había una navegación retenida por el aviso de cambios, se completa al guardar)

### Modal «Editar suscripción»

- **Ruta de la web:** /home
- **Archivo:** frontend/web/src/components/subscriptions/EditarSuscripcionForm.tsx

**Archivos que arman esta pantalla:** `components/subscriptions/EditarSuscripcionForm.tsx`

**De dónde salen los datos**

No llama al backend ni lee la URL o el almacenamiento por su cuenta: trabaja con lo que le pasan por props o por contexto (ver Variables).

**Variables**

| Variable | Qué es | Valor inicial | Dónde se define | Quién la cambia |
|---|---|---|---|---|
| `formData` | estado (useState) | suscripcion | `components/subscriptions/EditarSuscripcionForm.tsx:61` | `setFormData` en líneas 84 |
| `inicial` | estado (useState) | suscripcion | `components/subscriptions/EditarSuscripcionForm.tsx:63` | no tiene función para cambiarla |
| `{ datos, cargando, error: errorCatalogo }` | viene del hook o contexto `useCatalogos` | lo entrega `useCatalogos` | `components/subscriptions/EditarSuscripcionForm.tsx:71` | la cambia `useCatalogos` por dentro |
| `DEFAULT_SUSCRIPCION` | constante del archivo | (objeto; ver el código) | `components/subscriptions/EditarSuscripcionForm.tsx:32` | fija en el código |
| `suscripcion, onSubmit, onCancel, isSaving, error, onCambiosSinGuardar` | props (`EditarSuscripcionFormProps`) | las pasa el componente que lo monta | `components/subscriptions/EditarSuscripcionForm.tsx:17` | las cambia el componente padre |

**Controles**

#### aria-label «Cerrar» (X del modal; también Escape y clic en el fondo)

- **Qué botón es:** botón de ícono del modal, definido en `frontend/web/src/components/ui/Modal.tsx:148`
- **Qué hace:** Cierra el modal de edición; con cambios sin guardar muestra el aviso de descarte.
- **Cuándo se ve o se bloquea:** Siempre visible. No se deshabilita mientras se guarda.

**Recorrido de los datos**

1. **En la pantalla:** Clic → alCerrar = intentarCerrarEditar (Homepage.tsx:561) → con cambios: setConfirmandoDescarte(true) (aparece el aviso dentro del modal); sin cambios: cerrarEditar() (setEditando(null)).
2. **Termina en el navegador:** no llama al backend.

#### «Actualizar opciones» / «Reintentar opciones»

- **Qué botón es:** botón (Boton sutil s), definido en `frontend/web/src/context/CatalogosContext.tsx:58 (montado en EditarSuscripcionForm.tsx:101)`
- **Qué hace:** Vuelve a pedir el catálogo de monedas, categorías y frecuencias.
- **Cuándo se ve o se bloquea:** Siempre visible. disabled mientras el catálogo carga.

**Recorrido de los datos**

1. **En la pantalla:** Igual que en el modal de creación: recargar() → «Cargando opciones…» → éxito llena los selectores; error muestra «No pudimos cargar las opciones. Intenta de nuevo.».
2. **Qué manda y a dónde:** GET {urlBase}/catalogos/suscripciones/?incluir_inactivos=true — getCatalogosSuscripciones() (frontend/shared/src/api/catalogos.ts:19)
3. **Llamada `GET /api/catalogos/suscripciones/`**
   - **Capa compartida:** `getCatalogosSuscripciones()` en `shared/src/api/catalogos.ts:19`. Sale con `urlBase` + ruta y, si la ruta es privada, con `Authorization: Bearer`.
   - **Gateway** (`gateway/app/proxy.py`): valida el token (firma, vencimiento y que la sesión siga activa); si no sirve responde 401 y no pasa. Quita el token, pone `X-Usuario-Id`, `X-Organizacion-Id`, `X-Rol`, `X-Sesion-Id` y `X-Correlation-ID`, y la reenvía a `subscriptions`.
   - **Servicio `subscriptions`:** `CatalogosSuscripcionesView.get` en `services/subscriptions/app/catalogos_api.py:29`. [Paso a paso](backend.md#ruta-get-api-catalogos-suscripciones).
   - **Base de datos y otros:** lee `moneda` y `categoria_suscripcion`.
   - **Respuesta:** 200 con `monedas`, `categorias`, `frecuencias` y `predeterminados`.
4. **De vuelta en la pantalla:** la respuesta llega a la misma función del paso 1, que actualiza lo que se ve (éxito y error están descritos ahí).

#### Servicio

- **Qué botón es:** campo de texto, definido en `frontend/web/src/components/subscriptions/EditarSuscripcionForm.tsx:103`
- **Qué hace:** Cambia el nombre.
- **Cuándo se ve o se bloquea:** Deshabilitado por el fieldset mientras isSaving o el catálogo no está listo.

**Recorrido de los datos**

1. **En la pantalla:** onChange → handleChange('nombre') → estado local; recalcula hayCambios. Recibe el foco al abrir (autoFocus).
2. **Termina en el navegador:** no llama al backend.

#### Monto

- **Qué botón es:** campo numérico (type=number, step 0.01, min 0), definido en `frontend/web/src/components/subscriptions/EditarSuscripcionForm.tsx:112`
- **Qué hace:** Cambia el monto.
- **Cuándo se ve o se bloquea:** Deshabilitado por el fieldset.

**Recorrido de los datos**

1. **En la pantalla:** onChange → handleChange('monto') → estado local. A diferencia de crear, acá es type=number y la validación se hace recién en handleEditSubmit.
2. **Termina en el navegador:** no llama al backend.

#### Moneda

- **Qué botón es:** selector, definido en `frontend/web/src/components/subscriptions/EditarSuscripcionForm.tsx:121`
- **Qué hace:** Cambia la moneda. Ofrece las activas más la que ya tenía la suscripción aunque esté inactiva (marcada «(inactiva)»).
- **Cuándo se ve o se bloquea:** Deshabilitado por el fieldset mientras isSaving o el catálogo no está listo. Opción «Selecciona una moneda» solo si el valor está vacío.

**Recorrido de los datos**

1. **En la pantalla:** onChange → handleChange('moneda') → estado local; recalcula hayCambios contra los datos con que se abrió.
2. **Termina en el navegador:** no llama al backend.

#### Se cobra

- **Qué botón es:** selector, definido en `frontend/web/src/components/subscriptions/EditarSuscripcionForm.tsx:137`
- **Qué hace:** Cambia la frecuencia de cobro.
- **Cuándo se ve o se bloquea:** Deshabilitado por el fieldset. Opción «Selecciona frecuencia» solo si está vacío.

**Recorrido de los datos**

1. **En la pantalla:** onChange → handleChange('frecuencia') → estado local.
2. **Termina en el navegador:** no llama al backend.

#### Categoría

- **Qué botón es:** selector, definido en `frontend/web/src/components/subscriptions/EditarSuscripcionForm.tsx:149`
- **Qué hace:** Cambia la categoría (activas más la actual aunque esté inactiva, marcada «(inactiva)»).
- **Cuándo se ve o se bloquea:** Deshabilitado por el fieldset. Opción «Selecciona una categoría» solo si está vacío.

**Recorrido de los datos**

1. **En la pantalla:** onChange → handleChange('categoria') → estado local.
2. **Termina en el navegador:** no llama al backend.

#### Cancelar

- **Qué botón es:** botón (Boton secundario), definido en `frontend/web/src/components/subscriptions/EditarSuscripcionForm.tsx:167`
- **Qué hace:** Cierra la edición; con cambios sin guardar pregunta antes.
- **Cuándo se ve o se bloquea:** disabled mientras isSaving.

**Recorrido de los datos**

1. **En la pantalla:** Clic → onCancel = intentarCerrarEditar → aviso de descarte o cierre directo.
2. **Termina en el navegador:** no llama al backend.

#### «Guardar cambios» / «Guardando…»

- **Qué botón es:** envío de formulario (Boton type=submit; onSubmit en la línea 94), definido en `frontend/web/src/components/subscriptions/EditarSuscripcionForm.tsx:170`
- **Qué hace:** Guarda nombre, monto, moneda, frecuencia y categoría de la suscripción.
- **Cuándo se ve o se bloquea:** disabled si el catálogo no está listo o la selección de moneda/categoría/frecuencia no es válida. Spinner + deshabilitado mientras isSaving. No edita fecha de cobro, estado ni fin de prueba: esos campos no están en el formulario.

**Recorrido de los datos**

1. **En la pantalla:** Submit → handleSubmit (línea 87): corta si !listo, !seleccionValida o isSaving → onSubmit = handleEditSubmit (Homepage.tsx:474): si el nombre queda vacío o el monto no es número muestra «Revisa el nombre y el monto: no pueden quedar vacíos.» sin llamar a la API → setIsSavingEdit(true) → PATCH. Éxito: invalida lecturas, reemplaza la suscripción en la lista completa y en la grilla, recargarListado(), limpia el aviso de cambios, continúa la navegación pendiente si la había y cierra el modal. Error: un solo mensaje arriba del formulario (el del ErrorDeApi o «No pudimos guardar los cambios. Intenta de nuevo.»); acá no se reparten errores por campo; el modal sigue abierto. Sin toast.
2. **Qué manda y a dónde:** PATCH {urlBase}/suscripciones/{id}/ — actualizarSuscripcion() (frontend/shared/src/api/suscripciones.ts:229). Cuerpo: { nombre, monto, moneda, frecuencia, categoria }. Después: GET {urlBase}/suscripciones/?page=N&… para reordenar el listado.
3. **Llamada `PATCH /api/suscripciones/{id}/`**
   - **Capa compartida:** `actualizarSuscripcion()` en `shared/src/api/suscripciones.ts:229`. Sale con `urlBase` + ruta y, si la ruta es privada, con `Authorization: Bearer`.
   - **Gateway** (`gateway/app/proxy.py`): valida el token (firma, vencimiento y que la sesión siga activa); si no sirve responde 401 y no pasa. Quita el token, pone `X-Usuario-Id`, `X-Organizacion-Id`, `X-Rol`, `X-Sesion-Id` y `X-Correlation-ID`, y la reenvía a `subscriptions`.
   - **Servicio `subscriptions`:** `SubscriptionViewSet.perform_update` en `services/subscriptions/app/views.py:1131`. [Paso a paso](backend.md#ruta-patch-api-suscripciones-id).
   - **Base de datos y otros:** actualiza `subscription`; crea una fila en `subscription_event_outbox` si cambió algo.
   - **Respuesta:** 200 con la suscripción actualizada. 400 con los errores.
4. **Llamada `GET /api/suscripciones/`**
   - **Capa compartida:** `getSuscripciones()` en `shared/src/api/suscripciones.ts:124`; `getSuscripcionesPaginadas()` en `shared/src/api/suscripciones.ts:165`. Sale con `urlBase` + ruta y, si la ruta es privada, con `Authorization: Bearer`.
   - **Gateway** (`gateway/app/proxy.py`): valida el token (firma, vencimiento y que la sesión siga activa); si no sirve responde 401 y no pasa. Quita el token, pone `X-Usuario-Id`, `X-Organizacion-Id`, `X-Rol`, `X-Sesion-Id` y `X-Correlation-ID`, y la reenvía a `subscriptions`.
   - **Servicio `subscriptions`:** `SubscriptionViewSet.get_queryset` en `services/subscriptions/app/views.py:449`. [Paso a paso](backend.md#ruta-get-api-suscripciones).
   - **Base de datos y otros:** lee `subscription`.
   - **Respuesta:** 200 con la página de suscripciones. 400 si un filtro o el orden no son válidos.
5. **De vuelta en la pantalla:** la respuesta llega a la misma función del paso 1, que actualiza lo que se ve (éxito y error están descritos ahí).
6. **A dónde lleva:** no navega (si había una navegación retenida, se completa al guardar)

### Aviso «Tienes cambios sin guardar. Si sales ahora, se pierden.» (dentro de los modales de crear y editar)

- **Ruta de la web:** /home
- **Archivo:** frontend/web/src/components/subscriptions/AvisoCambiosSinGuardar.tsx

**Archivos que arman esta pantalla:** `components/subscriptions/AvisoCambiosSinGuardar.tsx`

**De dónde salen los datos**

No llama al backend ni lee la URL o el almacenamiento por su cuenta: trabaja con lo que le pasan por props o por contexto (ver Variables).

**Variables**

| Variable | Qué es | Valor inicial | Dónde se define | Quién la cambia |
|---|---|---|---|---|
| `contenedor` | referencia (useRef) | null | `components/subscriptions/AvisoCambiosSinGuardar.tsx:22` | no se asigna aquí (la llena React o un hijo) |
| `focoAnterior` | referencia (useRef) | null | `components/subscriptions/AvisoCambiosSinGuardar.tsx:23` | `.current` asignado en líneas 29 |
| `onSeguirEditando, onDescartar` | props (`AvisoCambiosSinGuardarProps`) | las pasa el componente que lo monta | `components/subscriptions/AvisoCambiosSinGuardar.tsx:5` | las cambia el componente padre |

**Controles**

#### Seguir editando

- **Qué botón es:** botón (Boton secundario s), definido en `frontend/web/src/components/subscriptions/AvisoCambiosSinGuardar.tsx:37`
- **Qué hace:** Quita el aviso y vuelve al formulario sin perder nada; cancela la navegación retenida si la había.
- **Cuándo se ve o se bloquea:** El aviso se ve cuando mostrarAviso es true: se intentó cerrar el modal con cambios (confirmandoDescarte) o se intentó navegar dentro de la app con cambios (useBlocker 'blocked': otra ruta u otro query). Recibe el foco al aparecer. Sin deshabilitado.

**Recorrido de los datos**

1. **En la pantalla:** Clic → onSeguirEditando = seguirEditando (Homepage.tsx:262): setConfirmandoDescarte(false) y, si useBlocker estaba en 'blocked', navegacion.reset() → el foco vuelve al elemento que lo tenía antes del aviso.
2. **Termina en el navegador:** no llama al backend.
3. **A dónde lleva:** no navega (cancela la navegación pendiente con navegacion.reset())

#### Descartar cambios

- **Qué botón es:** botón (Boton peligro s), definido en `frontend/web/src/components/subscriptions/AvisoCambiosSinGuardar.tsx:48`
- **Qué hace:** Cierra el formulario perdiendo lo escrito y deja seguir la navegación que estaba retenida.
- **Cuándo se ve o se bloquea:** Mismas que «Seguir editando». Sin deshabilitado.

**Recorrido de los datos**

1. **En la pantalla:** Clic → onDescartar (Homepage.tsx:862 en crear, :884 en editar) → cerrarAgregar()/cerrarEditar() (limpia errores, hayCambiosSinGuardar=false, cierra el modal) + continuarNavegacionPendiente().
2. **Termina en el navegador:** no llama al backend.
3. **A dónde lleva:** Si había una navegación retenida, va a esa ruta (actual.proceed()); si no, no navega

### Modal «¿Eliminar suscripción?»

- **Ruta de la web:** /home
- **Archivo:** frontend/web/src/components/subscriptions/EliminarSus.tsx

**Archivos que arman esta pantalla:** `components/subscriptions/EliminarSus.tsx`

**De dónde salen los datos**

No llama al backend ni lee la URL o el almacenamiento por su cuenta: trabaja con lo que le pasan por props o por contexto (ver Variables).

**Variables**

| Variable | Qué es | Valor inicial | Dónde se define | Quién la cambia |
|---|---|---|---|---|
| `nombreSuscripcion, onConfirm, onCancel, isDeleting, error` | props (`EliminarSuscripcionDialogProps`) | las pasa el componente que lo monta | `components/subscriptions/EliminarSus.tsx:5` | las cambia el componente padre |

**Controles**

#### aria-label «Cerrar» (X del modal; también Escape)

- **Qué botón es:** botón de ícono del modal, definido en `frontend/web/src/components/ui/Modal.tsx:148`
- **Qué hace:** Cierra la confirmación sin eliminar.
- **Cuándo se ve o se bloquea:** Modal tipo 'alerta': no se cierra tocando el fondo. La X y Escape no se bloquean mientras el DELETE está en vuelo (cerrarEliminar no revisa isDeleting): el DELETE sigue su curso con el modal ya cerrado.

**Recorrido de los datos**

1. **En la pantalla:** Clic → alCerrar = cerrarEliminar (Homepage.tsx:565): setDeleteError(null) + setEliminando(null).
2. **Termina en el navegador:** no llama al backend.

#### Cancelar

- **Qué botón es:** botón (Boton secundario), definido en `frontend/web/src/components/subscriptions/EliminarSus.tsx:40`
- **Qué hace:** Cierra la confirmación sin eliminar.
- **Cuándo se ve o se bloquea:** disabled mientras isDeleting.

**Recorrido de los datos**

1. **En la pantalla:** Clic → onCancel = cerrarEliminar → se cierra el modal.
2. **Termina en el navegador:** no llama al backend.

#### «Eliminar» / «Eliminando…»

- **Qué botón es:** botón (Boton peligro), definido en `frontend/web/src/components/subscriptions/EliminarSus.tsx:43`
- **Qué hace:** Elimina la suscripción (con su historial de uso, según el texto del diálogo: «Se borra {nombre} con su historial de uso. No se puede deshacer.»).
- **Cuándo se ve o se bloquea:** Spinner + deshabilitado mientras isDeleting (prop cargando).

**Recorrido de los datos**

1. **En la pantalla:** Clic → onConfirm = handleConfirmDelete (Homepage.tsx:514): setIsDeleting(true) → DELETE. Éxito: invalida lecturas, cierra el modal, marca la tarjeta con fade-out (280 ms) y luego la quita de la lista completa y de la grilla (resumen y conteos se actualizan); si la página queda fuera de rango vuelve a la última válida. No se vuelve a pedir el listado ni hay toast. Error: el mensaje queda dentro del diálogo (el del ErrorDeApi o «No pudimos eliminar la suscripción. Intenta de nuevo.») y la suscripción sigue en la lista.
2. **Qué manda y a dónde:** DELETE {urlBase}/suscripciones/{id}/ — eliminarSuscripcion() (frontend/shared/src/api/suscripciones.ts:241)
3. **Llamada `DELETE /api/suscripciones/{id}/`**
   - **Capa compartida:** `eliminarSuscripcion()` en `shared/src/api/suscripciones.ts:241`. Sale con `urlBase` + ruta y, si la ruta es privada, con `Authorization: Bearer`.
   - **Gateway** (`gateway/app/proxy.py`): valida el token (firma, vencimiento y que la sesión siga activa); si no sirve responde 401 y no pasa. Quita el token, pone `X-Usuario-Id`, `X-Organizacion-Id`, `X-Rol`, `X-Sesion-Id` y `X-Correlation-ID`, y la reenvía a `subscriptions`.
   - **Servicio `subscriptions`:** `SubscriptionViewSet.perform_destroy` en `services/subscriptions/app/views.py:521`. [Paso a paso](backend.md#ruta-delete-api-suscripciones-id).
   - **Base de datos y otros:** actualiza `subscription` (campo `activo`).
   - **Respuesta:** 204 sin cuerpo. 404 si no existe.
4. **De vuelta en la pantalla:** la respuesta llega a la misma función del paso 1, que actualiza lo que se ve (éxito y error están descritos ahí).

### Modal «¿Cancelar {nombre}?» (desde el interruptor de la tarjeta)

- **Ruta de la web:** /home
- **Archivo:** frontend/web/src/components/subscriptions/CancelarSus.tsx

**Archivos que arman esta pantalla:** `components/subscriptions/CancelarSus.tsx`

**De dónde salen los datos**

No llama al backend ni lee la URL o el almacenamiento por su cuenta: trabaja con lo que le pasan por props o por contexto (ver Variables).

**Variables**

| Variable | Qué es | Valor inicial | Dónde se define | Quién la cambia |
|---|---|---|---|---|
| `nombreSuscripcion, onConfirm, onVolver, isCancelling, error` | props (`CancelarSuscripcionDialogProps`) | las pasa el componente que lo monta | `components/subscriptions/CancelarSus.tsx:6` | las cambia el componente padre |

**Controles**

#### aria-label «Cerrar» (X del modal; también Escape)

- **Qué botón es:** botón de ícono del modal, definido en `frontend/web/src/components/ui/Modal.tsx:148 (modal en Homepage.tsx:914)`
- **Qué hace:** Cierra la confirmación sin cancelar.
- **Cuándo se ve o se bloquea:** Modal tipo 'alerta' (sin cierre por fondo). Mientras viaja la cancelación el clic se ignora (no se ve deshabilitado).

**Recorrido de los datos**

1. **En la pantalla:** Clic → alCerrar = cerrarCancelacion (Homepage.tsx:647): si la sesión cambió o la cancelación de esa suscripción está en vuelo, no hace nada; si no, limpia el error y setCancelando(null).
2. **Termina en el navegador:** no llama al backend.

#### Volver

- **Qué botón es:** botón (Boton secundario), definido en `frontend/web/src/components/subscriptions/CancelarSus.tsx:55`
- **Qué hace:** Cierra la confirmación sin cancelar ni llamar a la API.
- **Cuándo se ve o se bloquea:** disabled mientras isCancelling (cambiando.has(id)).

**Recorrido de los datos**

1. **En la pantalla:** Clic → onVolver = cerrarCancelacion → se cierra el modal; el interruptor queda encendido.
2. **Termina en el navegador:** no llama al backend.

#### «Cancelar suscripción» / «Cancelando…»

- **Qué botón es:** botón (Boton peligro), definido en `frontend/web/src/components/subscriptions/CancelarSus.tsx:58`
- **Qué hace:** Pasa la suscripción a estado cancelado (deja de proyectar cobros; no la borra).
- **Cuándo se ve o se bloquea:** Spinner + deshabilitado mientras isCancelling. No actúa si la sesión cambió desde que se montó Inicio (sigueVigente).

**Recorrido de los datos**

1. **En la pantalla:** Clic → onConfirm → aplicarSeguimiento(cancelando,'cancelar') (Homepage.tsx:586): reservarCambio (si la sesión cambió o ya hay una operación sobre ella, no hace nada) → POST. Éxito: actualiza lista completa y grilla (si el filtro actual es p. ej. Activas, la tarjeta sale), recargarListado(), cierra el modal y toast de éxito «Cancelaste {nombre}. Ya no contamos sus próximos cobros.». Error: el mensaje queda dentro del modal, que sigue abierto para reintentar (sin conexión / 403 «No tienes permiso para cancelar esta suscripción.» / mensaje del backend si status < 500 / «No pudimos cancelar la suscripción. Intenta de nuevo.»). Con 404: cierra el modal, toast de error «Esta suscripción ya no existe. Actualizamos tu lista.» y recarga lista completa y listado.
2. **Qué manda y a dónde:** POST {urlBase}/suscripciones/{id}/cancelar/ — cancelarSuscripcion() (frontend/shared/src/api/suscripciones.ts:253), sin cuerpo. Después: GET {urlBase}/suscripciones/?page=N&… del listado.
3. **Llamada `POST /api/suscripciones/{id}/cancelar/`**
   - **Capa compartida:** `cancelarSuscripcion()` en `shared/src/api/suscripciones.ts:253`. Sale con `urlBase` + ruta y, si la ruta es privada, con `Authorization: Bearer`.
   - **Gateway** (`gateway/app/proxy.py`): valida el token (firma, vencimiento y que la sesión siga activa); si no sirve responde 401 y no pasa. Quita el token, pone `X-Usuario-Id`, `X-Organizacion-Id`, `X-Rol`, `X-Sesion-Id` y `X-Correlation-ID`, y la reenvía a `subscriptions`.
   - **Servicio `subscriptions`:** `SubscriptionViewSet.cancelar` en `services/subscriptions/app/views.py:1245`. [Paso a paso](backend.md#ruta-post-api-suscripciones-id-cancelar).
   - **Base de datos y otros:** actualiza `subscription`; crea filas en `subscription_state_transition` y en `subscription_event_outbox`.
   - **Respuesta:** 200 con la suscripción cancelada. 400 si la transición no está permitida, 404 si no existe.
4. **Llamada `GET /api/suscripciones/`**
   - **Capa compartida:** `getSuscripciones()` en `shared/src/api/suscripciones.ts:124`; `getSuscripcionesPaginadas()` en `shared/src/api/suscripciones.ts:165`. Sale con `urlBase` + ruta y, si la ruta es privada, con `Authorization: Bearer`.
   - **Gateway** (`gateway/app/proxy.py`): valida el token (firma, vencimiento y que la sesión siga activa); si no sirve responde 401 y no pasa. Quita el token, pone `X-Usuario-Id`, `X-Organizacion-Id`, `X-Rol`, `X-Sesion-Id` y `X-Correlation-ID`, y la reenvía a `subscriptions`.
   - **Servicio `subscriptions`:** `SubscriptionViewSet.get_queryset` en `services/subscriptions/app/views.py:449`. [Paso a paso](backend.md#ruta-get-api-suscripciones).
   - **Base de datos y otros:** lee `subscription`.
   - **Respuesta:** 200 con la página de suscripciones. 400 si un filtro o el orden no son válidos.
5. **De vuelta en la pantalla:** la respuesta llega a la misma función del paso 1, que actualiza lo que se ve (éxito y error están descritos ahí).

### Detalle de suscripción

- **Ruta de la web:** /suscripciones/:id
- **Archivo:** frontend/web/src/pages/SuscripcionDetallePage.tsx

**Archivos que arman esta pantalla:** `pages/SuscripcionDetallePage.tsx`, `components/subscriptions/presentacion.ts`, `components/subscriptions/RegistrarUsoForm.tsx`, `components/subscriptions/HistorialUso.tsx`, `utils/fechas.ts`, `components/Spinner.tsx`

**De dónde salen los datos**

| Dato o llamada | De dónde sale | Función que lo trae | Dónde se usa |
|---|---|---|---|
| POST `/api/suscripciones/{id}/cancelar/` | servicio `subscriptions` | `cancelarSuscripcion()` · shared/src/api/suscripciones.ts:253 | `pages/SuscripcionDetallePage.tsx:245` |
| GET `/api/suscripciones/{id}/` | servicio `subscriptions` | `getSuscripcion()` · shared/src/api/suscripciones.ts:211 | `pages/SuscripcionDetallePage.tsx:156` |
| GET `/api/suscripciones/{id}/uso/` | servicio `subscriptions` | `getUsos()` · shared/src/api/suscripciones.ts:299 | `pages/SuscripcionDetallePage.tsx:177` |
| POST `/api/suscripciones/{id}/uso/` | servicio `subscriptions` | `registrarUso()` · shared/src/api/suscripciones.ts:311 | `pages/SuscripcionDetallePage.tsx:204` |

**Variables**

| Variable | Qué es | Valor inicial | Dónde se define | Quién la cambia |
|---|---|---|---|---|
| `estado` | estado (useState) | { tipo: 'cargando' } | `pages/SuscripcionDetallePage.tsx:81` | `setEstado` en líneas 139, 152, 158, 162, 163 |
| `historial` | estado (useState) | { tipo: 'cargando' } | `pages/SuscripcionDetallePage.tsx:82` | `setHistorial` en líneas 175, 181, 184 |
| `recargaHistorial` | estado (useState) | 0 | `pages/SuscripcionDetallePage.tsx:83` | `setRecargaHistorial` en líneas 192 |
| `confirmandoCancelacion` | estado (useState) | false | `pages/SuscripcionDetallePage.tsx:96` | `setConfirmandoCancelacion` en líneas 146, 224, 233, 248 |
| `errorCancelacion` | estado (useState) | null | `pages/SuscripcionDetallePage.tsx:97` | `setErrorCancelacion` en líneas 147, 223, 232, 243, 251 |
| `operaciones` | estado (useState) | () => new Map() | `pages/SuscripcionDetallePage.tsx:109` | `setOperaciones` en líneas 119, 128 |
| `montada` | referencia (useRef) | true | `pages/SuscripcionDetallePage.tsx:68` | `.current` asignado en líneas 70, 71 |
| `idActual` | referencia (useRef) | id | `pages/SuscripcionDetallePage.tsx:88` | `.current` asignado en líneas 143 |
| `historialDe` | referencia (useRef) | undefined | `pages/SuscripcionDetallePage.tsx:91` | `.current` asignado en líneas 180 |
| `operacionesRef` | referencia (useRef) | new Map<string, Operacion>() | `pages/SuscripcionDetallePage.tsx:108` | no se asigna aquí (la llena React o un hijo) |
| `respuestasMostradas` | referencia (useRef) | 0 | `pages/SuscripcionDetallePage.tsx:135` | `.current` asignado en líneas 138 |
| `{ id }` | parámetro de la ruta (useParams) | viene de la URL | `pages/SuscripcionDetallePage.tsx:80` | cambia al navegar a otra ruta |
| `{ capturarSesion }` | viene del hook o contexto `useAuth` | lo entrega `useAuth` | `pages/SuscripcionDetallePage.tsx:59` | la cambia `useAuth` por dentro |
| `{ capturarSesion }` | viene del hook o contexto `useAuth` | lo entrega `useAuth` | `pages/SuscripcionDetallePage.tsx:67` | la cambia `useAuth` por dentro |
| `categoriaVisual` | viene del hook o contexto `usePresentacionCategoria` | lo entrega `usePresentacionCategoria` | `pages/SuscripcionDetallePage.tsx:79` | la cambia `usePresentacionCategoria` por dentro |
| `toast` | viene del hook o contexto `useToast` | lo entrega `useToast` | `pages/SuscripcionDetallePage.tsx:95` | la cambia `useToast` por dentro |
| `categoriaVisual` | viene del hook o contexto `usePresentacionCategoria` | lo entrega `usePresentacionCategoria` | `pages/SuscripcionDetallePage.tsx:327` | la cambia `usePresentacionCategoria` por dentro |
| `suscripcion, onCancelar, cancelarDeshabilitado` | props (`ContenidoDetalleProps`) | las pasa el componente que lo monta | `pages/SuscripcionDetallePage.tsx:319` | las cambia el componente padre |
| `{ datos }` | viene del hook o contexto `useCatalogos` | lo entrega `useCatalogos` | `components/subscriptions/presentacion.ts:90` | la cambia `useCatalogos` por dentro |
| `CATEGORIA_VISUAL` | constante del archivo | (objeto; ver el código) | `components/subscriptions/presentacion.ts:36` | fija en el código |
| `DIAS_DE_AVISO` | constante del archivo | 2 | `components/subscriptions/presentacion.ts:53` | fija en el código |
| `ETIQUETA_FRECUENCIA` | constante del archivo | (objeto; ver el código) | `components/subscriptions/presentacion.ts:73` | fija en el código |
| `ESTADOS` | constante del archivo | (objeto; ver el código) | `components/subscriptions/presentacion.ts:99` | fija en el código |
| `minutos` | estado (useState) | "" | `components/subscriptions/RegistrarUsoForm.tsx:56` | `setMinutos` en líneas 89, 128 |
| `fecha` | estado (useState) | hoy | `components/subscriptions/RegistrarUsoForm.tsx:58` | `setFecha` en líneas 141 |
| `errores` | estado (useState) | {} | `components/subscriptions/RegistrarUsoForm.tsx:59` | `setErrores` en líneas 72, 95, 129, 142 |
| `errorGeneral` | estado (useState) | null | `components/subscriptions/RegistrarUsoForm.tsx:60` | `setErrorGeneral` en líneas 73, 96, 98, 100, 102 |
| `confirmacion` | estado (useState) | null | `components/subscriptions/RegistrarUsoForm.tsx:61` | `setConfirmacion` en líneas 74, 90, 130 |
| `guardando` | estado (useState) | false | `components/subscriptions/RegistrarUsoForm.tsx:62` | `setGuardando` en líneas 83, 106 |
| `enviandoRef` | referencia (useRef) | false | `components/subscriptions/RegistrarUsoForm.tsx:64` | `.current` asignado en líneas 82, 105 |
| `ID_CAMPO` | constante del archivo | { minutos: "uso-minutos", fecha: "uso-fecha" } | `components/subscriptions/RegistrarUsoForm.tsx:32` | fija en el código |
| `CAMPO_DESDE_API` | constante del archivo | { minutos: "minutos", fecha: "fecha" } | `components/subscriptions/RegistrarUsoForm.tsx:33` | fija en el código |
| `onRegistrar, bloqueado, sigueVigente` | props (`RegistrarUsoFormProps`) | las pasa el componente que lo monta | `components/subscriptions/RegistrarUsoForm.tsx:16` | las cambia el componente padre |
| `mes` | estado (useState) | TODO_EL_HISTORIAL | `components/subscriptions/HistorialUso.tsx:40` | `setMes` en líneas 77 |
| `TODO_EL_HISTORIAL` | constante del archivo | "" | `components/subscriptions/HistorialUso.tsx:19` | fija en el código |
| `estado, onReintentar` | props (`HistorialUsoProps`) | las pasa el componente que lo monta | `components/subscriptions/HistorialUso.tsx:13` | las cambia el componente padre |
| `size, etiqueta, decorativo` | props (`Props`) | las pasa el componente que lo monta | `components/Spinner.tsx:3` | las cambia el componente padre |

**Controles**

#### Volver a Inicio (con ícono flecha)

- **Qué botón es:** enlace (Link), definido en `frontend/web/src/pages/SuscripcionDetallePage.tsx:263`
- **Qué hace:** Vuelve al listado de suscripciones.
- **Cuándo se ve o se bloquea:** Siempre visible, también en los estados cargando, error y no encontrada. Sin deshabilitado.

**Recorrido de los datos**

1. **En la pantalla:** Clic → React Router navega a /home.
2. **Qué manda y a dónde:** ninguna en el clic (Inicio, al montar, hace sus GET {urlBase}/suscripciones/)
3. **Llamada `GET /api/suscripciones/`**
   - **Capa compartida:** `getSuscripciones()` en `shared/src/api/suscripciones.ts:124`; `getSuscripcionesPaginadas()` en `shared/src/api/suscripciones.ts:165`. Sale con `urlBase` + ruta y, si la ruta es privada, con `Authorization: Bearer`.
   - **Gateway** (`gateway/app/proxy.py`): valida el token (firma, vencimiento y que la sesión siga activa); si no sirve responde 401 y no pasa. Quita el token, pone `X-Usuario-Id`, `X-Organizacion-Id`, `X-Rol`, `X-Sesion-Id` y `X-Correlation-ID`, y la reenvía a `subscriptions`.
   - **Servicio `subscriptions`:** `SubscriptionViewSet.get_queryset` en `services/subscriptions/app/views.py:449`. [Paso a paso](backend.md#ruta-get-api-suscripciones).
   - **Base de datos y otros:** lee `subscription`.
   - **Respuesta:** 200 con la página de suscripciones. 400 si un filtro o el orden no son válidos.
4. **De vuelta en la pantalla:** la respuesta llega a la misma función del paso 1, que actualiza lo que se ve (éxito y error están descritos ahí).
5. **A dónde lleva:** /home (sin parámetros: no restaura los filtros ?estado/?orden/?q que tenías; eso solo pasa con Atrás del navegador)

#### Cancelar suscripción

- **Qué botón es:** botón (Boton secundario s), definido en `frontend/web/src/pages/SuscripcionDetallePage.tsx:394`
- **Qué hace:** Abre la confirmación «¿Cancelar {nombre}?».
- **Cuándo se ve o se bloquea:** Solo con la suscripción cargada y estado ≠ 'cancelado'; si ya está cancelada se muestra en su lugar el texto «La cancelaste: ya no contamos sus próximos cobros. Su historial se conserva.». disabled mientras hay una operación en curso (enCurso !== null), con title «Espera a que termine de registrarse el uso.».

**Recorrido de los datos**

1. **En la pantalla:** Clic → onCancelar = abrirCancelacion (línea 219): si la sesión no sigue vigente o ya hay una operación en vuelo sobre esta suscripción, no hace nada; si no, setErrorCancelacion(null) + setConfirmandoCancelacion(true) → se abre el modal. Mientras el modal está abierto, el formulario de uso queda bloqueado.
2. **Termina en el navegador:** no llama al backend. ninguna (la hace el botón del modal)

#### Minutos de uso (placeholder «Ej: 45»)

- **Qué botón es:** campo de texto con teclado numérico (type=text, inputMode=numeric), definido en `frontend/web/src/components/subscriptions/RegistrarUsoForm.tsx:118`
- **Qué hace:** Cantidad de minutos a registrar.
- **Cuándo se ve o se bloquea:** Visible con la suscripción cargada. No se deshabilita con `bloqueado` (solo el botón de envío).

**Recorrido de los datos**

1. **En la pantalla:** onChange → setMinutos, borra el error del campo y la confirmación anterior. Se valida al enviar (validarUso; el comentario del componente dice enteros de 1 a 44.640).
2. **Termina en el navegador:** no llama al backend.

#### Día

- **Qué botón es:** selector de fecha (input type=date, max = hoy), definido en `frontend/web/src/components/subscriptions/RegistrarUsoForm.tsx:134`
- **Qué hace:** Día al que se anota el uso; parte en hoy y se puede dejar vacío.
- **Cuándo se ve o se bloquea:** Visible con la suscripción cargada. No se deshabilita con `bloqueado`.

**Recorrido de los datos**

1. **En la pantalla:** onChange → setFecha y borra el error del campo. Vacío: la fecha no viaja y el backend usa hoy.
2. **Termina en el navegador:** no llama al backend.

#### «Registrar uso» / «Registrando…»

- **Qué botón es:** envío de formulario (Boton type=submit; onSubmit en RegistrarUsoForm.tsx:111), definido en `frontend/web/src/components/subscriptions/RegistrarUsoForm.tsx:151`
- **Qué hace:** Registra minutos de uso de la suscripción para un día (campos «Minutos de uso» y «Día»).
- **Cuándo se ve o se bloquea:** Visible con la suscripción cargada, también si está cancelada (el código no lo esconde). disabled si `bloqueado` (confirmación de cancelar abierta o cualquier operación en curso sobre esta suscripción). Spinner + deshabilitado mientras guarda.

**Recorrido de los datos**

1. **En la pantalla:** Submit → handleSubmit (RegistrarUsoForm.tsx:66): ignora si ya se está enviando, si está bloqueado o si cambió la sesión → validarUso() local (errores junto a cada campo y foco al primero, sin API) → onRegistrar = registrar (SuscripcionDetallePage.tsx:195): empezarOperacion('uso') (si hay otra en vuelo lanza error y se ve el mensaje genérico) → POST. Éxito: la respuesta trae la suscripción actualizada y se pinta tal cual (horas de uso del mes y costo por hora cambian), se recarga el historial, se vacía «Minutos de uso» y aparece «Registraste N minutos.» (si el día es de otro mes: «Registraste N minutos el {fecha}. No suma a las horas de este mes.»). Error: con `campos` del backend, junto a cada campo; ErrorDeApi sin campos, su mensaje arriba; sin red, «No pudimos conectar con el servidor. Revisa tu conexión e inténtalo de nuevo.»; otro, «No pudimos registrar el uso. Intenta de nuevo.». Lo escrito se conserva.
2. **Qué manda y a dónde:** POST {urlBase}/suscripciones/{id}/uso/ — registrarUso() (frontend/shared/src/api/suscripciones.ts:311). Cuerpo: { minutos, fecha } o solo { minutos } si «Día» quedó vacío. Después: GET {urlBase}/suscripciones/{id}/uso/ — getUsos() para refrescar el historial.
3. **Llamada `POST /api/suscripciones/{id}/uso/`**
   - **Capa compartida:** `registrarUso()` en `shared/src/api/suscripciones.ts:311`. Sale con `urlBase` + ruta y, si la ruta es privada, con `Authorization: Bearer`.
   - **Gateway** (`gateway/app/proxy.py`): valida el token (firma, vencimiento y que la sesión siga activa); si no sirve responde 401 y no pasa. Quita el token, pone `X-Usuario-Id`, `X-Organizacion-Id`, `X-Rol`, `X-Sesion-Id` y `X-Correlation-ID`, y la reenvía a `subscriptions`.
   - **Servicio `subscriptions`:** `SubscriptionViewSet.uso` en `services/subscriptions/app/views.py:1400`. [Paso a paso](backend.md#ruta-post-api-suscripciones-id-uso).
   - **Base de datos y otros:** crea una fila en `registro_uso`; actualiza `subscription`.
   - **Respuesta:** 200 con la suscripción ya actualizada. 400 si los minutos o la fecha no son válidos.
4. **Llamada `GET /api/suscripciones/{id}/uso/`**
   - **Capa compartida:** `getUsos()` en `shared/src/api/suscripciones.ts:299`; `getHistorialUso()` en `shared/src/api/suscripciones.ts:304`. Sale con `urlBase` + ruta y, si la ruta es privada, con `Authorization: Bearer`.
   - **Gateway** (`gateway/app/proxy.py`): valida el token (firma, vencimiento y que la sesión siga activa); si no sirve responde 401 y no pasa. Quita el token, pone `X-Usuario-Id`, `X-Organizacion-Id`, `X-Rol`, `X-Sesion-Id` y `X-Correlation-ID`, y la reenvía a `subscriptions`.
   - **Servicio `subscriptions`:** `SubscriptionViewSet.uso` en `services/subscriptions/app/views.py:1400`. [Paso a paso](backend.md#ruta-get-api-suscripciones-id-uso).
   - **Base de datos y otros:** lee `registro_uso`.
   - **Respuesta:** 200 con la lista de registros de uso.
5. **De vuelta en la pantalla:** la respuesta llega a la misma función del paso 1, que actualiza lo que se ve (éxito y error están descritos ahí).

#### Reintentar (historial: «No pudimos cargar el historial de uso.»)

- **Qué botón es:** botón (Boton secundario s), definido en `frontend/web/src/components/subscriptions/HistorialUso.tsx:54`
- **Qué hace:** Vuelve a pedir el historial de uso.
- **Cuándo se ve o se bloquea:** Solo si el historial quedó en estado 'error'. Sin deshabilitado.

**Recorrido de los datos**

1. **En la pantalla:** Clic → onReintentar = recargarHistorial (SuscripcionDetallePage.tsx:192) → useEffect línea 172 → getUsos. Éxito: lista de registros. Error: vuelve el mismo bloque. Durante el reintento: si el historial de esta suscripción nunca cargó, pasa a «Cargando el historial…»; si ya había cargado antes, el bloque de error sigue a la vista hasta que llegue la respuesta.
2. **Qué manda y a dónde:** GET {urlBase}/suscripciones/{id}/uso/ — getUsos() (frontend/shared/src/api/suscripciones.ts:299)
3. **Llamada `GET /api/suscripciones/{id}/uso/`**
   - **Capa compartida:** `getUsos()` en `shared/src/api/suscripciones.ts:299`; `getHistorialUso()` en `shared/src/api/suscripciones.ts:304`. Sale con `urlBase` + ruta y, si la ruta es privada, con `Authorization: Bearer`.
   - **Gateway** (`gateway/app/proxy.py`): valida el token (firma, vencimiento y que la sesión siga activa); si no sirve responde 401 y no pasa. Quita el token, pone `X-Usuario-Id`, `X-Organizacion-Id`, `X-Rol`, `X-Sesion-Id` y `X-Correlation-ID`, y la reenvía a `subscriptions`.
   - **Servicio `subscriptions`:** `SubscriptionViewSet.uso` en `services/subscriptions/app/views.py:1400`. [Paso a paso](backend.md#ruta-get-api-suscripciones-id-uso).
   - **Base de datos y otros:** lee `registro_uso`.
   - **Respuesta:** 200 con la lista de registros de uso.
4. **De vuelta en la pantalla:** la respuesta llega a la misma función del paso 1, que actualiza lo que se ve (éxito y error están descritos ahí).

#### Período — «Todo el historial» + un mes por cada mes con registros

- **Qué botón es:** selector, definido en `frontend/web/src/components/subscriptions/HistorialUso.tsx:73`
- **Qué hace:** Filtra el historial de uso por mes.
- **Cuándo se ve o se bloquea:** Solo si el historial cargó y tiene al menos un registro. Sin deshabilitado.

**Recorrido de los datos**

1. **En la pantalla:** onChange → setMes(valor) → la lista muestra solo los registros cuya fecha empieza con ese YYYY-MM. Si el mes elegido deja de tener registros, vuelve solo a «Todo el historial».
2. **Termina en el navegador:** no llama al backend. ninguna: filtra en el navegador los registros ya cargados
3. **A dónde lleva:** no navega (no vive en la URL)

#### aria-label «Cerrar» (X del modal de cancelar; también Escape)

- **Qué botón es:** botón de ícono del modal, definido en `frontend/web/src/components/ui/Modal.tsx:148 (modal en SuscripcionDetallePage.tsx:303)`
- **Qué hace:** Cierra la confirmación sin cancelar.
- **Cuándo se ve o se bloquea:** Modal tipo 'alerta' (sin cierre por fondo). Ignorado mientras viaja la cancelación.

**Recorrido de los datos**

1. **En la pantalla:** Clic → alCerrar = cerrarCancelacion (línea 228): si la sesión cambió o la cancelación está en vuelo no hace nada; si no, limpia el error y setConfirmandoCancelacion(false).
2. **Termina en el navegador:** no llama al backend.

#### Volver (modal de cancelar)

- **Qué botón es:** botón (Boton secundario), definido en `frontend/web/src/components/subscriptions/CancelarSus.tsx:55`
- **Qué hace:** Cierra la confirmación sin cancelar.
- **Cuándo se ve o se bloquea:** disabled mientras isCancelling (enCurso === 'cancelacion').

**Recorrido de los datos**

1. **En la pantalla:** Clic → onVolver = cerrarCancelacion → se cierra el modal y se desbloquea el formulario de uso.
2. **Termina en el navegador:** no llama al backend.

#### «Cancelar suscripción» / «Cancelando…» (modal de cancelar)

- **Qué botón es:** botón (Boton peligro), definido en `frontend/web/src/components/subscriptions/CancelarSus.tsx:58`
- **Qué hace:** Cancela la suscripción desde el detalle.
- **Cuándo se ve o se bloquea:** Spinner + deshabilitado mientras isCancelling. Si navegaste a otro detalle o cambió la sesión mientras viajaba, la respuesta se descarta.

**Recorrido de los datos**

1. **En la pantalla:** Clic → onConfirm = confirmarCancelacion (línea 238): empezarOperacion('cancelacion') (si hay otra en vuelo, no hace nada) → POST. Éxito: se pinta la suscripción que devuelve el servidor (insignia de cancelada, «Sin cobros pendientes», el botón se reemplaza por la nota), se cierra el modal y toast de éxito «Cancelaste {nombre}. Ya no contamos sus próximos cobros.». No se vuelve a pedir nada. Error: mensaje dentro del modal, que sigue abierto (sin conexión / 403 «No tienes permiso para cancelar esta suscripción.» / 404 «Esta suscripción ya no existe. Puede que la hayan eliminado.» / mensaje del backend con cualquier otro status, incluido 5xx si trae mensaje / «No pudimos cancelar la suscripción. Intenta de nuevo.»).
2. **Qué manda y a dónde:** POST {urlBase}/suscripciones/{id}/cancelar/ — cancelarSuscripcion() (frontend/shared/src/api/suscripciones.ts:253), sin cuerpo
3. **Llamada `POST /api/suscripciones/{id}/cancelar/`**
   - **Capa compartida:** `cancelarSuscripcion()` en `shared/src/api/suscripciones.ts:253`. Sale con `urlBase` + ruta y, si la ruta es privada, con `Authorization: Bearer`.
   - **Gateway** (`gateway/app/proxy.py`): valida el token (firma, vencimiento y que la sesión siga activa); si no sirve responde 401 y no pasa. Quita el token, pone `X-Usuario-Id`, `X-Organizacion-Id`, `X-Rol`, `X-Sesion-Id` y `X-Correlation-ID`, y la reenvía a `subscriptions`.
   - **Servicio `subscriptions`:** `SubscriptionViewSet.cancelar` en `services/subscriptions/app/views.py:1245`. [Paso a paso](backend.md#ruta-post-api-suscripciones-id-cancelar).
   - **Base de datos y otros:** actualiza `subscription`; crea filas en `subscription_state_transition` y en `subscription_event_outbox`.
   - **Respuesta:** 200 con la suscripción cancelada. 400 si la transición no está permitida, 404 si no existe.
4. **De vuelta en la pantalla:** la respuesta llega a la misma función del paso 1, que actualiza lo que se ve (éxito y error están descritos ahí).
5. **A dónde lleva:** no navega (te quedas en el detalle)

## Observaciones

Lo que apareció al revisar esta área: controles que no hacen nada, código sin usar, comportamientos que conviene conocer y lo que no se pudo confirmar solo leyendo.

- Prefijo de las rutas, confirmado: pedir() hace fetch(`${urlBase}${path}`) (frontend/shared/src/api/cliente.ts:154) y urlBase se fija en frontend/web/src/main.tsx:11 = window.ojoDesktop?.apiUrl ?? VITE_API_URL ?? "http://localhost:8000/api". Contra el gateway queda /api/suscripciones/… y /api/catalogos/suscripciones/; gateway/config/settings.py (RUTAS, línea 80) los manda a subscriptions por prefijo (gateway/app/proxy.py:39, startswith) sin cambiar la ruta. Eso cubre también /api/suscripciones/{id}/uso/, /cancelar/, /reactivar/ y /presupuesto/. Que el servicio subscriptions exponga cada una de esas rutas no lo revisé (está fuera de frontend y gateway).
- Métodos y rutas HTTP: los abrí uno por uno en frontend/shared/src/api (suscripciones.ts, presupuesto.ts, catalogos.ts) y todos los del inventario recibido estaban bien: GET listado, POST crear, PATCH editar, DELETE eliminar, POST cancelar, POST reactivar, GET y POST uso, GET y POST presupuesto, GET catálogos.
- La sección de presupuesto (src/components/presupuesto/*) no está en /home ni en el detalle: solo la monta DashboardPage (frontend/web/src/pages/DashboardPage.tsx:101), ruta /dashboard, y solo cuando el Panel cargó. La moneda llega por prop desde el selector «Moneda del panel» (DashboardPage.tsx:85-86), que no es de estos archivos y no se inventarió.
- La paginación de Inicio es local: getSuscripciones() descarga todas las páginas del backend (hasta 20, page=N) y la web corta de a 9. Los botones de página no llaman a la API y la página actual no vive en la URL (al recargar vuelve a la 1).
- La búsqueda por nombre (?q=) tampoco va a la API: se filtra en el navegador (Homepage.tsx:361). El cuadro vive en BarraSuperior (global). El resto de la barra superior (campana, usuario) y la barra lateral no se inventariaron: no son de esta área.
- En el detalle (/suscripciones/:id) no hay botones de editar, eliminar ni reactivar: una suscripción cancelada solo muestra una nota. Reactivar solo se puede con el interruptor de la tarjeta en Inicio.
- En el detalle, los estados «No pudimos cargar esta suscripción.» y «No encontramos esa suscripción. Puede que haya sido eliminada.» no tienen botón de reintento: solo queda «Volver a Inicio».
- «Registrar uso» se muestra también con la suscripción cancelada; el front no lo esconde ni lo deshabilita por estado. Qué responde el backend en ese caso no lo verifiqué.
- «Volver a Inicio» apunta a /home a secas: no lleva los filtros/orden/búsqueda con que saliste. El comentario de Homepage (línea 68) dice que se conservan «al ir a un detalle y volver», pero eso solo se cumple con Atrás del navegador.
- Modal de eliminar: la X y Escape no se bloquean mientras el DELETE viaja (cerrarEliminar no mira isDeleting), a diferencia del modal de cancelar. Leyendo el código: si cierras así y el DELETE falla, el mensaje de error queda guardado pero sin modal donde verse, y se borra al abrir otra vez la confirmación; si en el intertanto abres la confirmación de otra suscripción, el éxito del primer DELETE cierra ese segundo modal (setEliminando(null)). No lo probé corriendo la app.
- El «Cancelar» del formulario de presupuesto descarta lo escrito sin confirmación; el aviso de cambios sin guardar (AvisoCambiosSinGuardar + useBlocker + beforeunload de useAvisoAlSalir) solo existe en los modales de crear y editar de Inicio.
- En los modales de crear/editar, los campos «Minutos de uso» y «Día» del detalle y la casilla de prueba no tienen onClick propio: son entradas. Los agregué al inventario para que esté completo; ninguno llama a la API por sí solo.
- Banderas y código sin uso en esta área: USAR_DATOS_DE_EJEMPLO = false (frontend/shared/src/api/suscripciones.ts:10; en true getSuscripciones devolvería datos de ejemplo sin llamar a la API). getSuscripcionesPaginadas, reemplazarSuscripcion (PUT) y el alias getHistorialUso existen en shared pero estas pantallas no los llaman; no revisé si los usa otra parte de la app. BotonEnlace (ui/Boton.tsx:71) no se usa en estas pantallas.
- No son controles (no tienen onClick): las tres cifras del resumen de Inicio, el indicador «Buscando «…»», la flecha junto a «Ordenar por», la Insignia de estado, la barra y las cifras de ComparacionDelPresupuesto, los «…» de la paginación y las tarjetas esqueleto. En los archivos de partida no hay <a>, <NavLink>, <summary>, role=tab, type=radio ni type=file; el único <Link> es «Volver a Inicio».
- EmptyState también lo usan otras páginas (Alertas, Importaciones, Recomendaciones, Cuentas); acá solo se inventarió su uso en Inicio.
- No tracé a fondo el manejo de 401 y la renovación de token dentro de pedir() (cliente.ts:172 en adelante): aplica a todas las llamadas listadas y puede reintentar la petición o cerrar la sesión; no lo confirmé caso por caso.

# Botones de la web — Cuentas conectadas, importaciones y candidatos

[← Índice de botones de la web](../BOTONES-WEB.md)

36 controles en 4 pantallas y componentes. Cómo leer cada ficha está en el [índice](../BOTONES-WEB.md#cómo-leer-cada-control); lo común a toda la web, en [comunes.md](comunes.md); y el paso a paso de cada ruta dentro del backend, en [backend.md](backend.md).

## Pantallas de esta área

- Cuentas conectadas
- Retorno de OAuth (conexión de correo)
- Importaciones (listado y subida de CSV)
- Detalle de una importación y revisión de cobros encontrados (candidatos)

## Controles por pantalla

### Cuentas conectadas

- **Ruta de la web:** /cuentas
- **Archivo:** frontend/web/src/pages/CuentasConectadasPage.tsx

**Archivos que arman esta pantalla:** `pages/CuentasConectadasPage.tsx`, `components/Cuentas/ListaCuentas.tsx`, `utils/mensajes.ts`, `components/subscriptions/EmptyState.tsx`, `components/Spinner.tsx`

**De dónde salen los datos**

| Dato o llamada | De dónde sale | Función que lo trae | Dónde se usa |
|---|---|---|---|
| GET `/api/conectores/` | servicio `connectors` | `getCuentasConectadas()` · shared/src/api/cuentas.ts:15 | `App.tsx:132 la pasa por props` |
| POST `/api/conectores/autorizaciones/` | servicio `connectors` | `iniciarAutorizacionCorreo()` · shared/src/api/cuentas.ts:42 | `App.tsx:132 la pasa por props (envuelta en `iniciarFlujoCorreo`)` |
| DELETE `/api/conectores/{id}/` | servicio `connectors` | `desconectarCuenta()` · shared/src/api/cuentas.ts:54 | `App.tsx:132 la pasa por props` |

**Variables**

| Variable | Qué es | Valor inicial | Dónde se define | Quién la cambia |
|---|---|---|---|---|
| `estado` | estado (useState) | cargarCuentas ? { tipo: 'cargando' } : { tipo: 'no_disponib… | `pages/CuentasConectadasPage.tsx:37` | `setEstado` en líneas 80, 84, 89, 95, 99, 135 |
| `intento` | estado (useState) | 0 | `pages/CuentasConectadasPage.tsx:40` | `setIntento` en líneas 234 |
| `cuentaADesconectar` | estado (useState) | null | `pages/CuentasConectadasPage.tsx:43` | `setCuentaADesconectar` en líneas 73, 109, 114, 142 |
| `desconectando` | estado (useState) | false | `pages/CuentasConectadasPage.tsx:44` | `setDesconectando` en líneas 74, 123, 159 |
| `errorDesconexion` | estado (useState) | '' | `pages/CuentasConectadasPage.tsx:45` | `setErrorDesconexion` en líneas 75, 108, 115, 124, 152 |
| `reautorizandoId` | estado (useState) | null | `pages/CuentasConectadasPage.tsx:48` | `setReautorizandoId` en líneas 72, 171, 198 |
| `revocadasRef` | referencia (useRef) | new Map<string, CuentaConectada>() | `pages/CuentasConectadasPage.tsx:51` | no se asigna aquí (la llena React o un hijo) |
| `montadoRef` | referencia (useRef) | true | `pages/CuentasConectadasPage.tsx:54` | `.current` asignado en líneas 59, 61 |
| `generacionDesconexionRef` | referencia (useRef) | 0 | `pages/CuentasConectadasPage.tsx:55` | `.current` asignado en líneas 62, 69 |
| `generacionReautorizacionRef` | referencia (useRef) | 0 | `pages/CuentasConectadasPage.tsx:56` | `.current` asignado en líneas 63, 70 |
| `toast` | viene del hook o contexto `useToast` | lo entrega `useToast` | `pages/CuentasConectadasPage.tsx:35` | la cambia `useToast` por dentro |
| `{ sesion, capturarSesion }` | viene del hook o contexto `useAuth` | lo entrega `useAuth` | `pages/CuentasConectadasPage.tsx:36` | la cambia `useAuth` por dentro |
| `MENSAJE_ERROR` | constante del archivo | 'No pudimos cargar tus cuentas conectadas. Intenta de nuevo.' | `pages/CuentasConectadasPage.tsx:18` | fija en el código |
| `cargarCuentas, accionConectar, onDesconectar, onReautorizar, redirigir` | props (`CuentasConectadasPageProps`) | las pasa el componente que lo monta | `pages/CuentasConectadasPage.tsx:20` | las cambia el componente padre |
| `TONO_POR_ESTADO` | constante del archivo | (objeto; ver el código) | `components/Cuentas/ListaCuentas.tsx:22` | fija en el código |
| `ICONO_POR_PROVEEDOR` | constante del archivo | (objeto; ver el código) | `components/Cuentas/ListaCuentas.tsx:29` | fija en el código |
| `estado, onReintentar, onPedirDesconexion, onReautorizar, reautorizandoId` | props (`ListaCuentasProps`) | las pasa el componente que lo monta | `components/Cuentas/ListaCuentas.tsx:35` | las cambia el componente padre |
| `MENSAJE_SIN_RED` | constante del archivo | 'No pudimos conectar con el servidor. Revisa tu conexión e inténtalo … | `utils/mensajes.ts:7` | fija en el código |
| `title, description, actionLabel, onAction, icon, actionIcon, className` | props (`EmptyStateProps`) | las pasa el componente que lo monta | `components/subscriptions/EmptyState.tsx:7` | las cambia el componente padre |
| `size, etiqueta, decorativo` | props (`Props`) | las pasa el componente que lo monta | `components/Spinner.tsx:3` | las cambia el componente padre |

**Controles**

#### «Autorizo a Ojo al Gasto a leer en mi correo de Gmail solo los mensajes de cobros y suscripciones, para detectarlos. Puedo desconectar mi cuenta cuando quiera.» / la misma frase con «Outlook» (una casilla por proveedor)

- **Qué botón es:** casilla, definido en `frontend/web/src/components/Cuentas/ConectarCorreo.tsx:54`
- **Qué hace:** Marca el consentimiento de ese proveedor. Sin marcarla, el botón «Conectar …» de ese proveedor queda deshabilitado.
- **Cuándo se ve o se bloquea:** Siempre visible dentro de «Conectar una cuenta» (App.tsx:134 pasa <ConectarCorreo> como accionConectar). Deshabilitada mientras cualquiera de los dos proveedores está abriendo (cargando !== null).

**Recorrido de los datos**

1. **En la pantalla:** onChange → setConsentimiento({...consentimiento, [p]: checked}). Solo estado local: habilita o deshabilita el botón de su proveedor. No se guarda ni se manda al servidor.
2. **Termina en el navegador:** no llama al backend.

#### «Conectar Gmail» / «Conectar Outlook»; mientras carga: «Abriendo…»

- **Qué botón es:** botón, definido en `frontend/web/src/components/Cuentas/ConectarCorreo.tsx:58`
- **Qué hace:** Pide al backend la URL de autorización OAuth del proveedor y manda el navegador completo a esa URL (Google o Microsoft).
- **Cuándo se ve o se bloquea:** Siempre visible. Deshabilitado si la casilla de ese proveedor no está marcada o si hay cualquier conexión abriéndose. Spinner solo en el botón del proveedor que carga. Sin requisito de plan en el front.

**Recorrido de los datos**

1. **En la pantalla:** clic → conectar(p) (ConectarCorreo.tsx:30) → si no hay consentimiento o ya hay una carga, no hace nada → borra el error anterior, setCargando(p) → onIniciar(p, {consentimiento:true, version_texto:'correo-v1'}) = iniciarFlujoCorreo (solo usa el proveedor) → iniciarAutorizacionCorreo → POST. Éxito: valida la URL con esUrlAutorizacionValida (https, sin puerto ni usuario ni contraseña, hostname en la lista del proveedor; shared/src/api/conectores.ts:23) y redirige. URL no válida: role=alert «No pudimos iniciar la conexión de forma segura. Inténtalo de nuevo más tarde.». Cualquier error: «No pudimos iniciar la conexión. Revisa tu conexión e inténtalo de nuevo.». En finally vuelve cargando a null.
2. **Qué manda y a dónde:** POST /api/conectores/autorizaciones/ con cuerpo { proveedor, retorno: `${origin}/oauth/retorno` } — iniciarAutorizacionCorreo (frontend/shared/src/api/cuentas.ts:42), envuelta por iniciarFlujoCorreo (frontend/web/src/App.tsx:56)
3. **Llamada `POST /api/conectores/autorizaciones/`**
   - **Capa compartida:** `iniciarAutorizacionCorreo()` en `shared/src/api/cuentas.ts:42`. Sale con `urlBase` + ruta y, si la ruta es privada, con `Authorization: Bearer`.
   - **Gateway** (`gateway/app/proxy.py`): valida el token (firma, vencimiento y que la sesión siga activa); si no sirve responde 401 y no pasa. Quita el token, pone `X-Usuario-Id`, `X-Organizacion-Id`, `X-Rol`, `X-Sesion-Id` y `X-Correlation-ID`, y la reenvía a `connectors`.
   - **Servicio `connectors`:** `IniciarAutorizacionView.post` en `services/connectors/connectors/views.py:255`. [Paso a paso](backend.md#ruta-post-api-conectores-autorizaciones).
   - **Base de datos y otros:** crea una fila en `autorizacion_pendiente`.
   - **Respuesta:** 200 con `url_autorizacion`, `estado_oauth` y `expira_en`.
4. **De vuelta en la pantalla:** la respuesta llega a la misma función del paso 1, que actualiza lo que se ve (éxito y error están descritos ahí).
5. **A dónde lleva:** Sale de la web con window.location.assign(url_autorizacion) hacia accounts.google.com (Gmail) o login.microsoftonline.com / login.live.com (Outlook). El proveedor devuelve a /oauth/retorno.

#### Ver importaciones

- **Qué botón es:** enlace (BotonEnlace), definido en `frontend/web/src/pages/CuentasConectadasPage.tsx:225`
- **Qué hace:** Lleva al listado de importaciones.
- **Cuándo se ve o se bloquea:** Siempre visible en la cabecera de la sección «Tus cuentas».

**Recorrido de los datos**

1. **En la pantalla:** clic → <Link to="/importaciones">. Al montar esa página se cargan sus dos listas (ver pantalla Importaciones).
2. **Termina en el navegador:** no llama al backend.
3. **A dónde lleva:** /importaciones

#### Reintentar

- **Qué botón es:** botón, definido en `frontend/web/src/components/ui/ErrorConReintento.tsx:18 (usado en frontend/web/src/components/Cuentas/ListaCuentas.tsx:67)`
- **Qué hace:** Vuelve a pedir el listado de cuentas conectadas.
- **Cuándo se ve o se bloquea:** Solo cuando la carga del listado falló (estado.tipo === 'error').

**Recorrido de los datos**

1. **En la pantalla:** clic → onReintentar (CuentasConectadasPage.tsx:232) → revocadasRef.clear() + setIntento(+1) → el useEffect de la línea 78 pone 'cargando' (spinner «Cargando tus cuentas conectadas») y llama cargarCuentas. Éxito: lista de tarjetas o estado vacío «Todavía no conectas ninguna cuenta». Error: vuelve la caja con «No pudimos cargar tus cuentas conectadas. Intenta de nuevo.» o el mensaje de sin red si es TypeError.
2. **Qué manda y a dónde:** GET /api/conectores/?page=N&page_size=100 (una petición por página, hasta 10) — getCuentasConectadas (frontend/shared/src/api/cuentas.ts:15)
3. **Llamada `GET /api/conectores/`**
   - **Capa compartida:** `getCuentasConectadas()` en `shared/src/api/cuentas.ts:15`. Sale con `urlBase` + ruta y, si la ruta es privada, con `Authorization: Bearer`.
   - **Gateway** (`gateway/app/proxy.py`): valida el token (firma, vencimiento y que la sesión siga activa); si no sirve responde 401 y no pasa. Quita el token, pone `X-Usuario-Id`, `X-Organizacion-Id`, `X-Rol`, `X-Sesion-Id` y `X-Correlation-ID`, y la reenvía a `connectors`.
   - **Servicio `connectors`:** `CuentaConectadaViewSet.get_queryset` en `services/connectors/connectors/views.py:116`. [Paso a paso](backend.md#ruta-get-api-conectores).
   - **Base de datos y otros:** lee `cuenta_conectada`.
   - **Respuesta:** 200 con la página de cuentas conectadas. 400 si un filtro no es válido.
4. **De vuelta en la pantalla:** la respuesta llega a la misma función del paso 1, que actualiza lo que se ve (éxito y error están descritos ahí).

#### Volver a autorizar

- **Qué botón es:** botón, definido en `frontend/web/src/components/Cuentas/ListaCuentas.tsx:136`
- **Qué hace:** Inicia de nuevo la autorización OAuth del proveedor de esa cuenta y redirige al proveedor.
- **Cuándo se ve o se bloquea:** Solo en tarjetas con cuenta.necesita_reautorizacion === true y proveedor gmail u outlook (nunca csv). Deshabilitado y con spinner mientras esa cuenta se está reautorizando. No pide casilla de consentimiento.

**Recorrido de los datos**

1. **En la pantalla:** clic → onReautorizar(cuenta.proveedor) → lambda de CuentasConectadasPage.tsx:239: busca en la lista la PRIMERA cuenta con ese proveedor y necesita_reautorizacion → manejarReautorizar(objetivo) (línea 164): si ya hay una reautorización en curso no hace nada; setReautorizandoId(id) → POST. Éxito: valida la URL y redirige. URL no válida: toast de error «No pudimos iniciar la reautorización de forma segura.». Error: toast «No pudimos iniciar la reautorización. Intenta de nuevo.». El resultado se descarta si la página se desmontó, cambió la sesión o (solo en el éxito) la cuenta se desconectó mientras tanto. En finally limpia reautorizandoId.
2. **Qué manda y a dónde:** POST /api/conectores/autorizaciones/ con { proveedor, retorno } — iniciarAutorizacionCorreo (shared/src/api/cuentas.ts:42) vía iniciarFlujoCorreo (App.tsx:56, pasado como onReautorizar en App.tsx:136)
3. **Llamada `POST /api/conectores/autorizaciones/`**
   - **Capa compartida:** `iniciarAutorizacionCorreo()` en `shared/src/api/cuentas.ts:42`. Sale con `urlBase` + ruta y, si la ruta es privada, con `Authorization: Bearer`.
   - **Gateway** (`gateway/app/proxy.py`): valida el token (firma, vencimiento y que la sesión siga activa); si no sirve responde 401 y no pasa. Quita el token, pone `X-Usuario-Id`, `X-Organizacion-Id`, `X-Rol`, `X-Sesion-Id` y `X-Correlation-ID`, y la reenvía a `connectors`.
   - **Servicio `connectors`:** `IniciarAutorizacionView.post` en `services/connectors/connectors/views.py:255`. [Paso a paso](backend.md#ruta-post-api-conectores-autorizaciones).
   - **Base de datos y otros:** crea una fila en `autorizacion_pendiente`.
   - **Respuesta:** 200 con `url_autorizacion`, `estado_oauth` y `expira_en`.
4. **De vuelta en la pantalla:** la respuesta llega a la misma función del paso 1, que actualiza lo que se ve (éxito y error están descritos ahí).
5. **A dónde lleva:** Sale de la web con window.location.assign(url) hacia el proveedor; vuelve a /oauth/retorno.

#### Desconectar

- **Qué botón es:** botón, definido en `frontend/web/src/components/Cuentas/ListaCuentas.tsx:147`
- **Qué hace:** Abre el modal de confirmación «Desconectar cuenta». No desconecta todavía.
- **Cuándo se ve o se bloquea:** En toda tarjeta cuyo estado no sea 'desconectada' (incluye cuentas csv, con error o por reautorizar). Nunca se deshabilita.

**Recorrido de los datos**

1. **En la pantalla:** clic → onPedirDesconexion(cuenta) → abrirModalDesconexion (CuentasConectadasPage.tsx:107): limpia el error anterior y guarda la cuenta → se dibuja el Modal tipo alerta con «¿Seguro que quieres desconectar <correo>?» y el texto «Dejaremos de leer mensajes nuevos de este correo…».
2. **Termina en el navegador:** no llama al backend.

#### Cancelar (modal «Desconectar cuenta»)

- **Qué botón es:** botón de modal, definido en `frontend/web/src/pages/CuentasConectadasPage.tsx:272`
- **Qué hace:** Cierra el modal sin desconectar.
- **Cuándo se ve o se bloquea:** Visible con el modal abierto. Deshabilitado mientras corre la desconexión.

**Recorrido de los datos**

1. **En la pantalla:** clic → cerrarModalDesconexion (línea 112): si se está desconectando no hace nada; si no, cuentaADesconectar = null y borra el error. Al desmontarse el Modal, el foco vuelve al botón «Desconectar» que lo abrió (Modal.tsx:117).
2. **Termina en el navegador:** no llama al backend.

#### Confirmar desconexión

- **Qué botón es:** botón de modal (peligro), definido en `frontend/web/src/pages/CuentasConectadasPage.tsx:279`
- **Qué hace:** Desconecta la cuenta y revoca el acceso en el servidor; la cuenta no se borra, queda en su estado nuevo.
- **Cuándo se ve o se bloquea:** Visible con el modal abierto. Deshabilitado y con spinner mientras corre la petición.

**Recorrido de los datos**

1. **En la pantalla:** clic → confirmarDesconexion (línea 118) → setDesconectando(true) → onDesconectar(id) = desconectarCuenta → DELETE. Éxito (200 con la cuenta actualizada): guarda la cuenta en revocadasRef, reemplaza esa tarjeta en la lista (cambia la insignia y, si quedó 'desconectada', desaparece «Desconectar»), cierra el modal y muestra toast «Cuenta desconectada correctamente.». Error: el modal sigue abierto con role=alert «No pudimos desconectar la cuenta. Inténtalo de nuevo.» o el mensaje de sin red. Si cambió la sesión o se desmontó la página, se ignora el resultado.
2. **Qué manda y a dónde:** DELETE /api/conectores/<id>/ — desconectarCuenta (frontend/shared/src/api/cuentas.ts:54)
3. **Llamada `DELETE /api/conectores/{id}/`**
   - **Capa compartida:** `desconectarCuenta()` en `shared/src/api/cuentas.ts:54`. Sale con `urlBase` + ruta y, si la ruta es privada, con `Authorization: Bearer`.
   - **Gateway** (`gateway/app/proxy.py`): valida el token (firma, vencimiento y que la sesión siga activa); si no sirve responde 401 y no pasa. Quita el token, pone `X-Usuario-Id`, `X-Organizacion-Id`, `X-Rol`, `X-Sesion-Id` y `X-Correlation-ID`, y la reenvía a `connectors`.
   - **Servicio `connectors`:** `CuentaConectadaViewSet.destroy` en `services/connectors/connectors/views.py:170`. [Paso a paso](backend.md#ruta-delete-api-conectores-id).
   - **Base de datos y otros:** actualiza `cuenta_conectada`; llama al proveedor de correo (Gmail u Outlook).
   - **Respuesta:** 200 con la cuenta en su estado nuevo (no 204, para que la web no tenga que pedir la lista otra vez).
4. **De vuelta en la pantalla:** la respuesta llega a la misma función del paso 1, que actualiza lo que se ve (éxito y error están descritos ahí).

#### aria-label «Cerrar» (X del modal «Desconectar cuenta»)

- **Qué botón es:** botón de modal (ícono), definido en `frontend/web/src/components/ui/Modal.tsx:148 (el aria-label está en la línea 152)`
- **Qué hace:** Cierra el modal sin desconectar. La tecla Escape hace lo mismo.
- **Cuándo se ve o se bloquea:** Visible con el modal abierto. No se deshabilita visualmente, pero no surte efecto mientras desconectando === true.

**Recorrido de los datos**

1. **En la pantalla:** clic → cerrar.current() → cerrarModalDesconexion. Mientras se desconecta no hace nada (la función retorna). Al ser tipo 'alerta', tocar el fondo NO cierra (Modal.tsx:124).
2. **Termina en el navegador:** no llama al backend.

### Retorno de OAuth (conexión de correo)

- **Ruta de la web:** /oauth/retorno
- **Archivo:** frontend/web/src/pages/RetornoOAuthPage.tsx

**Archivos que arman esta pantalla:** `pages/RetornoOAuthPage.tsx`, `components/Spinner.tsx`

**De dónde salen los datos**

| Dato o llamada | De dónde sale | Función que lo trae | Dónde se usa |
|---|---|---|---|
| parámetro `?code=` de la URL | la barra de direcciones (React Router) | — | `pages/RetornoOAuthPage.tsx:28` |
| parámetro `?error=` de la URL | la barra de direcciones (React Router) | — | `pages/RetornoOAuthPage.tsx:28` |
| parámetro `?state=` de la URL | la barra de direcciones (React Router) | — | `pages/RetornoOAuthPage.tsx:28` |
| POST `/api/conectores/autorizaciones/callback/` | servicio `connectors` | `procesarCallbackOAuth()` · shared/src/api/cuentas.ts:90 | `pages/RetornoOAuthPage.tsx:22, 26` |

**Variables**

| Variable | Qué es | Valor inicial | Dónde se define | Quién la cambia |
|---|---|---|---|---|
| `estado` | estado (useState) | { tipo: 'procesando' } | `pages/RetornoOAuthPage.tsx:30` | `setEstado` en líneas 53, 63, 65, 73 |
| `procesadoRef` | referencia (useRef) | false | `pages/RetornoOAuthPage.tsx:31` | `.current` asignado en líneas 35 |
| `searchParams` | parámetros de la URL (useSearchParams) | claves leídas aquí: `?code=`, `?error=`, `?state=` | `pages/RetornoOAuthPage.tsx:28` | solo se lee |
| `onProcesarCallback` | props (`RetornoOAuthPageProps`) | las pasa el componente que lo monta | `pages/RetornoOAuthPage.tsx:21` | las cambia el componente padre |
| `size, etiqueta, decorativo` | props (`Props`) | las pasa el componente que lo monta | `components/Spinner.tsx:3` | las cambia el componente padre |

**Controles**

#### Volver a mis cuentas (resultado «Cuenta conectada correctamente»)

- **Qué botón es:** enlace (BotonEnlace primario), definido en `frontend/web/src/pages/RetornoOAuthPage.tsx:101`
- **Qué hace:** Vuelve a Cuentas conectadas.
- **Cuándo se ve o se bloquea:** Solo cuando el callback respondió con una cuenta (estado 'conectada'). Es el mismo resultado para una conexión nueva y para una reautorización.

**Recorrido de los datos**

1. **En la pantalla:** clic → <Link to="/cuentas">. Al montar /cuentas se pide de nuevo el listado (GET /api/conectores/).
2. **Termina en el navegador:** no llama al backend.
3. **A dónde lleva:** /cuentas

#### Volver a mis cuentas (resultado «Autorización cancelada»)

- **Qué botón es:** enlace (BotonEnlace secundario), definido en `frontend/web/src/pages/RetornoOAuthPage.tsx:116`
- **Qué hace:** Vuelve a Cuentas conectadas.
- **Cuándo se ve o se bloquea:** Solo cuando el backend respondió { resultado: 'cancelada' }.

**Recorrido de los datos**

1. **En la pantalla:** clic → <Link to="/cuentas">.
2. **Termina en el navegador:** no llama al backend.
3. **A dónde lleva:** /cuentas

#### Volver a mis cuentas (resultado «No se pudo conectar la cuenta»)

- **Qué botón es:** enlace (BotonEnlace secundario), definido en `frontend/web/src/pages/RetornoOAuthPage.tsx:129`
- **Qué hace:** Vuelve a Cuentas conectadas.
- **Cuándo se ve o se bloquea:** Solo en estado 'error': parámetros del enlace no válidos («El enlace de autorización no es válido o está incompleto. Vuelve a intentarlo desde Cuentas.») o fallo del callback («No pudimos completar la conexión con tu correo. Es posible que el permiso haya vencido.»). No hay botón de reintentar.

**Recorrido de los datos**

1. **En la pantalla:** clic → <Link to="/cuentas">.
2. **Termina en el navegador:** no llama al backend.
3. **A dónde lleva:** /cuentas

### Importaciones (listado y subida de CSV)

- **Ruta de la web:** /importaciones
- **Archivo:** frontend/web/src/pages/ImportacionesPage.tsx

**Archivos que arman esta pantalla:** `pages/ImportacionesPage.tsx`, `components/subscriptions/EmptyState.tsx`, `components/importaciones/SubirArchivoCsv.tsx`, `hooks/useListaDeImportaciones.ts`, `utils/mensajes.ts`

**De dónde salen los datos**

| Dato o llamada | De dónde sale | Función que lo trae | Dónde se usa |
|---|---|---|---|
| GET `/api/importaciones/` | servicio `connectors` | `getLecturasDeCorreo()` · shared/src/api/importaciones.ts:56 | `pages/ImportacionesPage.tsx:22` |
| GET `/api/importaciones/` | servicio `connectors` | `getMisImportaciones()` · shared/src/api/importaciones.ts:47 | `pages/ImportacionesPage.tsx:21` |
| POST `/api/importaciones/archivos/` | servicio `connectors` | `subirArchivoImportacion()` · shared/src/api/importaciones.ts:66 | `components/importaciones/SubirArchivoCsv.tsx:16, 62` |

**Variables**

| Variable | Qué es | Valor inicial | Dónde se define | Quién la cambia |
|---|---|---|---|---|
| `cartolas` | viene del hook o contexto `useListaDeImportaciones` | lo entrega `useListaDeImportaciones` | `pages/ImportacionesPage.tsx:21` | la cambia `useListaDeImportaciones` por dentro |
| `lecturas` | viene del hook o contexto `useListaDeImportaciones` | lo entrega `useListaDeImportaciones` | `pages/ImportacionesPage.tsx:22` | la cambia `useListaDeImportaciones` por dentro |
| `titulo, lista, textoCargando, textoVerMas, detalle, sinImportaciones` | props (`ListaDeImportacionesProps`) | las pasa el componente que lo monta | `pages/ImportacionesPage.tsx:70` | las cambia el componente padre |
| `title, description, actionLabel, onAction, icon, actionIcon, className` | props (`EmptyStateProps`) | las pasa el componente que lo monta | `components/subscriptions/EmptyState.tsx:7` | las cambia el componente padre |
| `archivo` | estado (useState) | null | `components/importaciones/SubirArchivoCsv.tsx:31` | `setArchivo` en líneas 98, 104 |
| `cargando` | estado (useState) | false | `components/importaciones/SubirArchivoCsv.tsx:32` | `setCargando` en líneas 58, 89 |
| `errorValidacion` | estado (useState) | '' | `components/importaciones/SubirArchivoCsv.tsx:33` | `setErrorValidacion` en líneas 52, 56, 99, 106, 108 |
| `errorSubida` | estado (useState) | '' | `components/importaciones/SubirArchivoCsv.tsx:34` | `setErrorSubida` en líneas 57, 81, 83, 85, 96 |
| `montadoRef` | referencia (useRef) | true | `components/importaciones/SubirArchivoCsv.tsx:35` | `.current` asignado en líneas 39, 41 |
| `inputRef` | referencia (useRef) | null | `components/importaciones/SubirArchivoCsv.tsx:36` | no se asigna aquí (la llena React o un hijo) |
| `{ capturarSesion }` | viene del hook o contexto `useAuth` | lo entrega `useAuth` | `components/importaciones/SubirArchivoCsv.tsx:30` | la cambia `useAuth` por dentro |
| `onSubir, onExito` | props (`SubirArchivoCsvProps`) | las pasa el componente que lo monta | `components/importaciones/SubirArchivoCsv.tsx:15` | las cambia el componente padre |
| `estado` | estado (useState) | { tipo: 'cargando' } | `hooks/useListaDeImportaciones.ts:24` | `setEstado` en líneas 34, 38, 42, 55, 58, 74 |
| `intento` | estado (useState) | 0 | `hooks/useListaDeImportaciones.ts:25` | `setIntento` en líneas 78 |
| `sesion` | estado (useState) | capturarSesion | `hooks/useListaDeImportaciones.ts:30` | no tiene función para cambiarla |
| `{ capturarSesion }` | viene del hook o contexto `useAuth` | lo entrega `useAuth` | `hooks/useListaDeImportaciones.ts:29` | la cambia `useAuth` por dentro |
| `MENSAJE_SIN_RED` | constante del archivo | 'No pudimos conectar con el servidor. Revisa tu conexión e inténtalo … | `utils/mensajes.ts:7` | fija en el código |

**Controles**

#### aria-label «Seleccionar archivo CSV»

- **Qué botón es:** subir archivo (input type=file, accept .csv,text/csv), definido en `frontend/web/src/components/importaciones/SubirArchivoCsv.tsx:129`
- **Qué hace:** Elige el archivo y lo valida en el cliente (extensión .csv, no vacío, máximo 5 MB). No sube nada.
- **Cuándo se ve o se bloquea:** Siempre visible. Deshabilitado mientras se sube (cargando).

**Recorrido de los datos**

1. **En la pantalla:** onChange → alCambiarArchivo (línea 94): borra el error de subida; sin archivo → limpia todo; con archivo → validarArchivoCsv (frontend/shared/src/validaciones.ts:230). Si no pasa, muestra role=alert con «Formato no admitido. Solo se admiten archivos .csv.», «El archivo está vacío.» o «El archivo supera el tamaño máximo permitido de 5 MB.» y deja «Subir archivo» deshabilitado. Si pasa, habilita el botón.
2. **Termina en el navegador:** no llama al backend.

#### Subir archivo

- **Qué botón es:** envío de formulario (botón submit), definido en `frontend/web/src/components/importaciones/SubirArchivoCsv.tsx:139 (form onSubmit en la línea 127)`
- **Qué hace:** Sube el CSV y lleva a la página de progreso de la importación creada.
- **Cuándo se ve o se bloquea:** Siempre visible. Deshabilitado si no hay archivo, si el archivo no pasa la validación o mientras sube (spinner). Sin requisito de plan en el front.

**Recorrido de los datos**

1. **En la pantalla:** submit → manejarEnvio (línea 45): vuelve a validar el archivo → setCargando(true) → subirArchivoImportacion(archivo, archivo.name) → POST. Éxito: navigate(`/importaciones/${id}`), sin mensaje de éxito. Error: role=alert con el mensaje de sin red (TypeError), con err.message si es ErrorDeApi (el texto del servidor: `detail`, o el campo `archivo` del cuerpo, que es lo que trae el 413 del gateway; cliente.ts:99-101), o «No pudimos subir el archivo. Intenta de nuevo.». Si la página se desmontó o cambió la sesión en vuelo, se descarta.
2. **Qué manda y a dónde:** POST /api/importaciones/archivos/, multipart/form-data con el campo `archivo` — subirArchivoImportacion (frontend/shared/src/api/importaciones.ts:66)
3. **Llamada `POST /api/importaciones/archivos/`**
   - **Capa compartida:** `subirArchivoImportacion()` en `shared/src/api/importaciones.ts:66`. Sale con `urlBase` + ruta y, si la ruta es privada, con `Authorization: Bearer`.
   - **Gateway** (`gateway/app/proxy.py`): valida el token (firma, vencimiento y que la sesión siga activa); si no sirve responde 401 y no pasa. Quita el token, pone `X-Usuario-Id`, `X-Organizacion-Id`, `X-Rol`, `X-Sesion-Id` y `X-Correlation-ID`, y la reenvía a `connectors`. En esta ruta mira primero `Content-Length`: si supera el máximo responde 413 `archivo_excedido` sin leer el archivo.
   - **Servicio `connectors`:** `SubirArchivoView.post` en `services/connectors/connectors/views.py:577`. [Paso a paso](backend.md#ruta-post-api-importaciones-archivos).
   - **Base de datos y otros:** crea filas en `importacion` y en `archivo_importacion`; encola una tarea de Celery.
   - **Respuesta:** 201 con la importación en `pendiente`; su id es lo que la web sigue consultando.
4. **De vuelta en la pantalla:** la respuesta llega a la misma función del paso 1, que actualiza lo que se ve (éxito y error están descritos ahí).
5. **A dónde lleva:** /importaciones/<id> (id que devuelve el servidor)

#### Reintentar (carga inicial de «Tus cartolas»)

- **Qué botón es:** botón, definido en `frontend/web/src/components/ui/ErrorConReintento.tsx:18 (usado en frontend/web/src/pages/ImportacionesPage.tsx:90)`
- **Qué hace:** Vuelve a pedir la primera página de las cartolas propias.
- **Cuándo se ve o se bloquea:** Solo cuando falló la carga inicial de esa sección.

**Recorrido de los datos**

1. **En la pantalla:** clic → reintentar de useListaDeImportaciones (hooks/useListaDeImportaciones.ts:78) → setIntento(+1) → el efecto pone 'cargando' («Cargando tus importaciones…») y pide la página 1. Éxito: lista o estado vacío «Todavía no tienes importaciones». Error: «No pudimos cargar tus importaciones. Intenta de nuevo.» o el mensaje de sin red.
2. **Qué manda y a dónde:** GET /api/importaciones/?mias=true&page=1 — getMisImportaciones (frontend/shared/src/api/importaciones.ts:47)
3. **Llamada `GET /api/importaciones/`**
   - **Capa compartida:** `getMisImportaciones()` en `shared/src/api/importaciones.ts:47`; `getLecturasDeCorreo()` en `shared/src/api/importaciones.ts:56`. Sale con `urlBase` + ruta y, si la ruta es privada, con `Authorization: Bearer`.
   - **Gateway** (`gateway/app/proxy.py`): valida el token (firma, vencimiento y que la sesión siga activa); si no sirve responde 401 y no pasa. Quita el token, pone `X-Usuario-Id`, `X-Organizacion-Id`, `X-Rol`, `X-Sesion-Id` y `X-Correlation-ID`, y la reenvía a `connectors`.
   - **Servicio `connectors`:** `ImportacionViewSet.get_queryset` en `services/connectors/connectors/views.py:474`. [Paso a paso](backend.md#ruta-get-api-importaciones).
   - **Base de datos y otros:** lee `importacion`.
   - **Respuesta:** 200 con la página de importaciones. 400 si un filtro no es válido.
4. **De vuelta en la pantalla:** la respuesta llega a la misma función del paso 1, que actualiza lo que se ve (éxito y error están descritos ahí).

#### Reintentar (carga inicial de «Lecturas de correo»)

- **Qué botón es:** botón, definido en `frontend/web/src/components/ui/ErrorConReintento.tsx:18 (usado en frontend/web/src/pages/ImportacionesPage.tsx:90)`
- **Qué hace:** Vuelve a pedir la primera página de las lecturas de correo de la organización.
- **Cuándo se ve o se bloquea:** Solo cuando falló la carga inicial de esa sección.

**Recorrido de los datos**

1. **En la pantalla:** Igual que el anterior, con «Cargando las lecturas de correo…» y el error «No pudimos cargar las lecturas de correo. Intenta de nuevo.».
2. **Qué manda y a dónde:** GET /api/importaciones/?origen=correo&page=1 — getLecturasDeCorreo (frontend/shared/src/api/importaciones.ts:56)
3. **Llamada `GET /api/importaciones/`**
   - **Capa compartida:** `getMisImportaciones()` en `shared/src/api/importaciones.ts:47`; `getLecturasDeCorreo()` en `shared/src/api/importaciones.ts:56`. Sale con `urlBase` + ruta y, si la ruta es privada, con `Authorization: Bearer`.
   - **Gateway** (`gateway/app/proxy.py`): valida el token (firma, vencimiento y que la sesión siga activa); si no sirve responde 401 y no pasa. Quita el token, pone `X-Usuario-Id`, `X-Organizacion-Id`, `X-Rol`, `X-Sesion-Id` y `X-Correlation-ID`, y la reenvía a `connectors`.
   - **Servicio `connectors`:** `ImportacionViewSet.get_queryset` en `services/connectors/connectors/views.py:474`. [Paso a paso](backend.md#ruta-get-api-importaciones).
   - **Base de datos y otros:** lee `importacion`.
   - **Respuesta:** 200 con la página de importaciones. 400 si un filtro no es válido.
4. **De vuelta en la pantalla:** la respuesta llega a la misma función del paso 1, que actualiza lo que se ve (éxito y error están descritos ahí).

#### Fila de importación: nombre del archivo (o el origen legible si no hay nombre), con fecha (y en lecturas completadas «N cobros encontrados» / «1 cobro encontrado» / «Sin cobros encontrados»), insignia de estado y flecha

- **Qué botón es:** enlace (Link, toda la fila), definido en `frontend/web/src/pages/ImportacionesPage.tsx:97`
- **Qué hace:** Abre el detalle y el progreso de esa importación.
- **Cuándo se ve o se bloquea:** Una por cada importación listada, en «Tus cartolas» y en «Lecturas de correo».

**Recorrido de los datos**

1. **En la pantalla:** clic → <Link to={`/importaciones/${encodeURIComponent(imp.id)}`}>.
2. **Qué manda y a dónde:** ninguna en el clic (el detalle pide GET /api/importaciones/<id>/ al montar)
3. **Llamada `GET /api/importaciones/{id}/`**
   - **Capa compartida:** `getImportacion()` en `shared/src/api/importaciones.ts:42`. Sale con `urlBase` + ruta y, si la ruta es privada, con `Authorization: Bearer`.
   - **Gateway** (`gateway/app/proxy.py`): valida el token (firma, vencimiento y que la sesión siga activa); si no sirve responde 401 y no pasa. Quita el token, pone `X-Usuario-Id`, `X-Organizacion-Id`, `X-Rol`, `X-Sesion-Id` y `X-Correlation-ID`, y la reenvía a `connectors`.
   - **Servicio `connectors`:** `ImportacionViewSet.get_queryset` en `services/connectors/connectors/views.py:474`. [Paso a paso](backend.md#ruta-get-api-importaciones-id).
   - **Base de datos y otros:** lee `importacion`.
   - **Respuesta:** 200 con la importación, su estado, sus contadores y sus errores. 404 si no existe o es de otra organización.
4. **De vuelta en la pantalla:** la respuesta llega a la misma función del paso 1, que actualiza lo que se ve (éxito y error están descritos ahí).
5. **A dónde lleva:** /importaciones/<id>

#### «Ver más» (Tus cartolas) / «Ver más lecturas» (Lecturas de correo)

- **Qué botón es:** botón (paginación acumulativa), definido en `frontend/web/src/pages/ImportacionesPage.tsx:110`
- **Qué hace:** Trae la página siguiente y la agrega al final de la lista.
- **Cuándo se ve o se bloquea:** Solo si la lista tiene filas, el servidor dijo que hay más (next !== null) y no hay un error de «ver más». Con spinner y deshabilitado mientras carga (Boton deshabilita cuando cargando; Boton.tsx:51).

**Recorrido de los datos**

1. **En la pantalla:** clic → verMas (hooks/useListaDeImportaciones.ts:49): no hace nada si ya está cargando más o si cambió la sesión → cargandoMas = true → pide la página siguiente. Éxito: agrega las filas nuevas sin repetir ids y actualiza hayMas (el botón desaparece si next es null). Error: el botón se reemplaza por la caja de error con «Reintentar» (errorMas).
2. **Qué manda y a dónde:** GET /api/importaciones/?mias=true&page=N (getMisImportaciones) o GET /api/importaciones/?origen=correo&page=N (getLecturasDeCorreo)
3. **Llamada `GET /api/importaciones/`**
   - **Capa compartida:** `getMisImportaciones()` en `shared/src/api/importaciones.ts:47`; `getLecturasDeCorreo()` en `shared/src/api/importaciones.ts:56`. Sale con `urlBase` + ruta y, si la ruta es privada, con `Authorization: Bearer`.
   - **Gateway** (`gateway/app/proxy.py`): valida el token (firma, vencimiento y que la sesión siga activa); si no sirve responde 401 y no pasa. Quita el token, pone `X-Usuario-Id`, `X-Organizacion-Id`, `X-Rol`, `X-Sesion-Id` y `X-Correlation-ID`, y la reenvía a `connectors`.
   - **Servicio `connectors`:** `ImportacionViewSet.get_queryset` en `services/connectors/connectors/views.py:474`. [Paso a paso](backend.md#ruta-get-api-importaciones).
   - **Base de datos y otros:** lee `importacion`.
   - **Respuesta:** 200 con la página de importaciones. 400 si un filtro no es válido.
4. **De vuelta en la pantalla:** la respuesta llega a la misma función del paso 1, que actualiza lo que se ve (éxito y error están descritos ahí).

#### Reintentar (tras fallar «Ver más»)

- **Qué botón es:** botón, definido en `frontend/web/src/components/ui/ErrorConReintento.tsx:18 (usado en frontend/web/src/pages/ImportacionesPage.tsx:108)`
- **Qué hace:** Reintenta traer la misma página siguiente que falló.
- **Cuándo se ve o se bloquea:** Solo cuando estado.errorMas tiene mensaje.

**Recorrido de los datos**

1. **En la pantalla:** clic → verMas otra vez: limpia errorMas y pone cargandoMas, así que la caja de error desaparece y vuelve el botón «Ver más» con spinner mientras se repite la petición. Éxito: se agregan las filas. Error: vuelve la caja de error.
2. **Qué manda y a dónde:** La misma de «Ver más»: GET /api/importaciones/?mias=true&page=N o ?origen=correo&page=N
3. **Llamada `GET /api/importaciones/`**
   - **Capa compartida:** `getMisImportaciones()` en `shared/src/api/importaciones.ts:47`; `getLecturasDeCorreo()` en `shared/src/api/importaciones.ts:56`. Sale con `urlBase` + ruta y, si la ruta es privada, con `Authorization: Bearer`.
   - **Gateway** (`gateway/app/proxy.py`): valida el token (firma, vencimiento y que la sesión siga activa); si no sirve responde 401 y no pasa. Quita el token, pone `X-Usuario-Id`, `X-Organizacion-Id`, `X-Rol`, `X-Sesion-Id` y `X-Correlation-ID`, y la reenvía a `connectors`.
   - **Servicio `connectors`:** `ImportacionViewSet.get_queryset` en `services/connectors/connectors/views.py:474`. [Paso a paso](backend.md#ruta-get-api-importaciones).
   - **Base de datos y otros:** lee `importacion`.
   - **Respuesta:** 200 con la página de importaciones. 400 si un filtro no es válido.
4. **De vuelta en la pantalla:** la respuesta llega a la misma función del paso 1, que actualiza lo que se ve (éxito y error están descritos ahí).

#### Cuentas conectadas (enlace dentro del texto «Todavía no hay lecturas de correo…»)

- **Qué botón es:** enlace (Link), definido en `frontend/web/src/pages/ImportacionesPage.tsx:50`
- **Qué hace:** Lleva a Cuentas conectadas.
- **Cuándo se ve o se bloquea:** Solo cuando la lista de lecturas de correo cargó bien y viene vacía.

**Recorrido de los datos**

1. **En la pantalla:** clic → <Link to="/cuentas">.
2. **Termina en el navegador:** no llama al backend.
3. **A dónde lleva:** /cuentas

### Detalle de una importación y revisión de cobros encontrados (candidatos)

- **Ruta de la web:** /importaciones/:id
- **Archivo:** frontend/web/src/pages/ImportacionPage.tsx

**Archivos que arman esta pantalla:** `pages/ImportacionPage.tsx`, `components/candidatos/RevisionDeCandidatos.tsx`, `components/importacion/reconexion.ts`, `hooks/useCuentaDeImportacion.ts`, `hooks/useProgresoImportacion.ts`, `hooks/useCandidatos.ts`, `hooks/useDecisionesDeCandidatos.ts`, `hooks/useSeleccionCandidatos.ts`, `components/candidatos/ListaCandidatos.tsx`, `utils/mensajes.ts`, `components/candidatos/cargaCandidatos.ts`, `components/candidatos/decisionesCandidatos.ts`, `components/candidatos/seleccionCandidatos.ts`, `components/candidatos/presentacionDeCandidato.ts`

**De dónde salen los datos**

| Dato o llamada | De dónde sale | Función que lo trae | Dónde se usa |
|---|---|---|---|
| GET `/api/conectores/` | servicio `connectors` | `getCuentasConectadas()` · shared/src/api/cuentas.ts:15 | `hooks/useCuentaDeImportacion.ts:24` |
| GET `/api/importaciones/{id}/` | servicio `connectors` | `getImportacion()` · shared/src/api/importaciones.ts:42 | `hooks/useProgresoImportacion.ts:74` |
| GET `/api/candidatos/` | servicio `connectors` | `getCandidatos()` · shared/src/api/candidatos.ts:75 | `hooks/useCandidatos.ts:38` |
| POST `/api/candidatos/{id}/confirmar/` | servicio `connectors` | `confirmarCandidato()` · shared/src/api/candidatos.ts:118 | `hooks/useDecisionesDeCandidatos.ts:48` |
| POST `/api/candidatos/{id}/rechazar/` | servicio `connectors` | `rechazarCandidato()` · shared/src/api/candidatos.ts:127 | `hooks/useDecisionesDeCandidatos.ts:54` |
| constante `TAMANO_PAGINA_CANDIDATOS` = 10 | fija en la capa compartida | shared/src/api/candidatos.ts:58 | `components/candidatos/ListaCandidatos.tsx:366` |

**Variables**

| Variable | Qué es | Valor inicial | Dónde se define | Quién la cambia |
|---|---|---|---|---|
| `{ id }` | parámetro de la ruta (useParams) | viene de la URL | `pages/ImportacionPage.tsx:26` | cambia al navegar a otra ruta |
| `{ id } = useParams<{ id: string }>(); const { estado, reintentar }` | viene del hook o contexto `useProgresoImportacion` | lo entrega `useProgresoImportacion` | `pages/ImportacionPage.tsx:26` | la cambia `useProgresoImportacion` por dentro |
| `estadoCuenta` | viene del hook o contexto `useCuentaDeImportacion` | lo entrega `useCuentaDeImportacion` | `pages/ImportacionPage.tsx:31` | la cambia `useCuentaDeImportacion` por dentro |
| `TONO_ESTADO` | constante del archivo | (objeto; ver el código) | `pages/ImportacionPage.tsx:14` | fija en el código |
| `importacion, problema, onReintentar, cuenta` | props (`DetalleImportacionProps`) | las pasa el componente que lo monta | `pages/ImportacionPage.tsx:57` | las cambia el componente padre |
| `{ carga, pagina, irAPagina, recargar }` | viene del hook o contexto `useCandidatos` | lo entrega `useCandidatos` | `components/candidatos/RevisionDeCandidatos.tsx:17` | la cambia `useCandidatos` por dentro |
| `seleccion` | viene del hook o contexto `useSeleccionCandidatos` | lo entrega `useSeleccionCandidatos` | `components/candidatos/RevisionDeCandidatos.tsx:19` | la cambia `useSeleccionCandidatos` por dentro |
| `{ accionEnCurso, resultado, confirmar, rechazar, cerrarResultado }` | viene del hook o contexto `useDecisionesDeCandidatos` | lo entrega `useDecisionesDeCandidatos` | `components/candidatos/RevisionDeCandidatos.tsx:20` | la cambia `useDecisionesDeCandidatos` por dentro |
| `importacion` | props (`RevisionDeCandidatosProps`) | las pasa el componente que lo monta | `components/candidatos/RevisionDeCandidatos.tsx:6` | las cambia el componente padre |
| `CODIGOS_QUE_PIDEN_RECONEXION` | constante del archivo | (lista; ver el código) | `components/importacion/reconexion.ts:26` | fija en el código |
| `sesion` | estado (useState) | capturarSesion | `hooks/useCuentaDeImportacion.ts:16` | no tiene función para cambiarla |
| `{ capturarSesion }` | viene del hook o contexto `useAuth` | lo entrega `useAuth` | `hooks/useCuentaDeImportacion.ts:14` | la cambia `useAuth` por dentro |
| `estado` | estado (useState) | { tipo: 'cargando' } | `hooks/useProgresoImportacion.ts:39` | `setEstado` en líneas 80, 87, 92, 95, 109 |
| `intento` | estado (useState) | 0 | `hooks/useProgresoImportacion.ts:41` | `setIntento` en líneas 119 |
| `sesion` | estado (useState) | capturarSesion | `hooks/useProgresoImportacion.ts:47` | no tiene función para cambiarla |
| `{ capturarSesion }` | viene del hook o contexto `useAuth` | lo entrega `useAuth` | `hooks/useProgresoImportacion.ts:46` | la cambia `useAuth` por dentro |
| `INTERVALO_INICIAL_MS` | constante del archivo | 1000 | `hooks/useProgresoImportacion.ts:7` | fija en el código |
| `INTERVALO_MAXIMO_MS` | constante del archivo | 10000 | `hooks/useProgresoImportacion.ts:8` | fija en el código |
| `FALLOS_ANTES_DE_DETENERSE` | constante del archivo | 3 | `hooks/useProgresoImportacion.ts:10` | fija en el código |
| `sesion` | estado (useState) | capturarSesion | `hooks/useCandidatos.ts:23` | no tiene función para cambiarla |
| `paginaElegida` | estado (useState) | { clave: clavePorFiltros, numero: 1 } | `hooks/useCandidatos.ts:28` | `setPaginaElegida` en líneas 48, 59 |
| `recargas` | estado (useState) | 0 | `hooks/useCandidatos.ts:31` | `setRecargas` en líneas 62 |
| `carga` | estado (useState) | { tipo: 'cargando' } | `hooks/useCandidatos.ts:32` | `setCarga` en líneas 37, 40, 51 |
| `{ capturarSesion }` | viene del hook o contexto `useAuth` | lo entrega `useAuth` | `hooks/useCandidatos.ts:20` | la cambia `useAuth` por dentro |
| `MENSAJE_ERROR_CANDIDATOS` | constante del archivo | 'No pudimos cargar los cobros encontrados. Intenta de nuevo.' | `hooks/useCandidatos.ts:9` | fija en el código |
| `sesion` | estado (useState) | capturarSesion | `hooks/useDecisionesDeCandidatos.ts:70` | no tiene función para cambiarla |
| `accionEnCurso` | estado (useState) | null | `hooks/useDecisionesDeCandidatos.ts:76` | `setAccionEnCurso` en líneas 95, 104 |
| `resultado` | estado (useState) | null | `hooks/useDecisionesDeCandidatos.ts:77` | `setResultado` en líneas 96, 100, 113 |
| `montado` | referencia (useRef) | false | `hooks/useDecisionesDeCandidatos.ts:71` | `.current` asignado en líneas 84, 86 |
| `hayTandaEnCurso` | referencia (useRef) | false | `hooks/useDecisionesDeCandidatos.ts:72` | `.current` asignado en líneas 94, 103 |
| `alTerminarActual` | referencia (useRef) | alTerminar | `hooks/useDecisionesDeCandidatos.ts:74` | `.current` asignado en líneas 80 |
| `{ capturarSesion }` | viene del hook o contexto `useAuth` | lo entrega `useAuth` | `hooks/useDecisionesDeCandidatos.ts:69` | la cambia `useAuth` por dentro |
| `DECISIONES` | constante del archivo | > Promise<ResultadoPorCandidato>> = { | `hooks/useDecisionesDeCandidatos.ts:44` | fija en el código |
| `elegidos` | estado (useState) | SIN_IDS | `hooks/useSeleccionCandidatos.ts:27` | `setElegidos` en líneas 35, 40, 49, 55 |
| `decidibles` | derivada (useMemo) | se calcula | `hooks/useSeleccionCandidatos.ts:24` | se recalcula sola cuando cambian sus dependencias |
| `idsDecidibles` | derivada (useMemo) | se calcula | `hooks/useSeleccionCandidatos.ts:25` | se recalcula sola cuando cambian sus dependencias |
| `vigentes` | derivada (useMemo) | se calcula | `hooks/useSeleccionCandidatos.ts:31` | se recalcula sola cuando cambian sus dependencias |
| `idsParaConfirmar` | derivada (useMemo) | se calcula | `hooks/useSeleccionCandidatos.ts:57` | se recalcula sola cuando cambian sus dependencias |
| `SIN_IDS` | constante del archivo | new Set() | `hooks/useSeleccionCandidatos.ts:9` | fija en el código |
| `preguntandoRechazo` | estado (useState) | false | `components/candidatos/ListaCandidatos.tsx:195` | `setPreguntandoRechazo` en líneas 235, 248, 251, 258 |
| `zona` | referencia (useRef) | null | `components/candidatos/ListaCandidatos.tsx:33` | no se asigna aquí (la llena React o un hijo) |
| `casillaDePagina` | referencia (useRef) | null | `components/candidatos/ListaCandidatos.tsx:186` | no se asigna aquí (la llena React o un hijo) |
| `AVISO_DE_PROVEEDOR` | constante del archivo | new Map<string, string>([ | `components/candidatos/ListaCandidatos.tsx:102` | fija en el código |
| `AVISO_DE_PROVEEDOR_GENERAL` | constante del archivo | 'Proveedor sin reconocer.' | `components/candidatos/ListaCandidatos.tsx:106` | fija en el código |
| `TEXTO_DE_LA_ORDEN` | constante del archivo | (objeto; ver el código) | `components/candidatos/ListaCandidatos.tsx:111` | fija en el código |
| `VERBO_DEL_BOTON` | constante del archivo | (objeto; ver el código) | `components/candidatos/ListaCandidatos.tsx:271` | fija en el código |
| `TEXTOS_DEL_RESULTADO` | constante del archivo | (objeto; ver el código) | `components/candidatos/ListaCandidatos.tsx:295` | fija en el código |
| `carga, pagina, alCambiarPagina, alReintentar, seleccion, decisiones` | props (`ListaCandidatosProps`) | las pasa el componente que lo monta | `components/candidatos/ListaCandidatos.tsx:13` | las cambia el componente padre |
| `pagina, total, hayAnterior, haySiguiente, alCambiar` | props (`PaginacionCandidatosProps`) | las pasa el componente que lo monta | `components/candidatos/ListaCandidatos.tsx:356` | las cambia el componente padre |
| `MENSAJE_SIN_RED` | constante del archivo | 'No pudimos conectar con el servidor. Revisa tu conexión e inténtalo … | `utils/mensajes.ts:7` | fija en el código |
| `MENSAJE_POR_CODIGO_DE_CONFIRMACION` | constante del archivo | (objeto; ver el código) | `components/candidatos/decisionesCandidatos.ts:34` | fija en el código |
| `MENSAJE_YA_CONFIRMADO` | constante del archivo | 'Ya está confirmado: desde aquí no se puede rechazar.' | `components/candidatos/decisionesCandidatos.ts:40` | fija en el código |
| `MENSAJE_COBRO_NO_ENCONTRADO` | constante del archivo | 'Ya no está disponible. Recarga la lista.' | `components/candidatos/decisionesCandidatos.ts:41` | fija en el código |
| `MENSAJE_SIN_ACCESO` | constante del archivo | 'Tu sesión no tiene acceso a este cobro. Vuelve a iniciar sesión.' | `components/candidatos/decisionesCandidatos.ts:43` | fija en el código |
| `MENSAJE_ERROR_AL_CONFIRMAR` | constante del archivo | 'No se pudo confirmar. Inténtalo de nuevo.' | `components/candidatos/decisionesCandidatos.ts:44` | fija en el código |
| `MENSAJE_ERROR_AL_RECHAZAR` | constante del archivo | 'No se pudo rechazar. Inténtalo de nuevo.' | `components/candidatos/decisionesCandidatos.ts:45` | fija en el código |
| `FECHA_SIN_INDICAR` | constante del archivo | 'fecha sin indicar' | `components/candidatos/presentacionDeCandidato.ts:15` | fija en el código |
| `FRASE_DE_LA_FECHA_POR_TIPO` | constante del archivo | new Map<string, (fecha: string) => string>([ | `components/candidatos/presentacionDeCandidato.ts:40` | fija en el código |
| `MAXIMO_DIGITOS_EXACTOS` | constante del archivo | 15 | `components/candidatos/presentacionDeCandidato.ts:72` | fija en el código |
| `MONEDA_SIN_INDICAR` | constante del archivo | 'moneda sin indicar' | `components/candidatos/presentacionDeCandidato.ts:74` | fija en el código |

**Controles**

#### Tus importaciones (con flecha a la izquierda)

- **Qué botón es:** enlace (Link), definido en `frontend/web/src/pages/ImportacionPage.tsx:35`
- **Qué hace:** Vuelve al listado de importaciones.
- **Cuándo se ve o se bloquea:** Siempre visible, en todos los estados de la página.

**Recorrido de los datos**

1. **En la pantalla:** clic → <Link to="/importaciones">.
2. **Termina en el navegador:** no llama al backend.
3. **A dónde lleva:** /importaciones

#### Reintentar (la importación nunca respondió)

- **Qué botón es:** botón, definido en `frontend/web/src/components/ui/ErrorConReintento.tsx:18 (usado en frontend/web/src/pages/ImportacionPage.tsx:44)`
- **Qué hace:** Vuelve a empezar la consulta de la importación.
- **Cuándo se ve o se bloquea:** Solo en estado 'error': fallaron 3 consultas seguidas sin haber recibido nunca la importación.

**Recorrido de los datos**

1. **En la pantalla:** clic → reintentar de useProgresoImportacion (hooks/useProgresoImportacion.ts:119) → setIntento(+1) → el efecto reinicia: estado 'cargando' («Consultando la importación…») y consulta. Éxito: se dibuja el detalle y sigue preguntando cada 1 a 10 s hasta que termine. 404: «No encontramos esta importación. Revisa que el enlace esté completo.» (sin botón). Tras 3 fallos seguidos vuelve esta caja con «No pudimos consultar la importación. Intenta de nuevo.» o el mensaje de sin red.
2. **Qué manda y a dónde:** GET /api/importaciones/<id>/ — getImportacion (frontend/shared/src/api/importaciones.ts:42)
3. **Llamada `GET /api/importaciones/{id}/`**
   - **Capa compartida:** `getImportacion()` en `shared/src/api/importaciones.ts:42`. Sale con `urlBase` + ruta y, si la ruta es privada, con `Authorization: Bearer`.
   - **Gateway** (`gateway/app/proxy.py`): valida el token (firma, vencimiento y que la sesión siga activa); si no sirve responde 401 y no pasa. Quita el token, pone `X-Usuario-Id`, `X-Organizacion-Id`, `X-Rol`, `X-Sesion-Id` y `X-Correlation-ID`, y la reenvía a `connectors`.
   - **Servicio `connectors`:** `ImportacionViewSet.get_queryset` en `services/connectors/connectors/views.py:474`. [Paso a paso](backend.md#ruta-get-api-importaciones-id).
   - **Base de datos y otros:** lee `importacion`.
   - **Respuesta:** 200 con la importación, su estado, sus contadores y sus errores. 404 si no existe o es de otra organización.
4. **De vuelta en la pantalla:** la respuesta llega a la misma función del paso 1, que actualiza lo que se ve (éxito y error están descritos ahí).

#### Reintentar (bajo «Dejamos de consultar porque no hubo respuesta. Lo que ves puede estar desactualizado.»)

- **Qué botón es:** botón, definido en `frontend/web/src/components/ui/ErrorConReintento.tsx:18 (usado en frontend/web/src/pages/ImportacionPage.tsx:90)`
- **Qué hace:** Reanuda el sondeo del progreso sin borrar lo que ya se ve.
- **Cuándo se ve o se bloquea:** Solo cuando problema === 'detenido' (3 fallos seguidos con una importación ya cargada).

**Recorrido de los datos**

1. **En la pantalla:** clic → onReintentar = reintentar del hook → setIntento(+1) → el efecto conserva la importación mostrada, pone problema = null y consulta de nuevo. Éxito: actualiza el detalle y sigue el sondeo. Error: «No pudimos consultar el avance. Seguimos intentando…» y al tercer fallo vuelve esta caja.
2. **Qué manda y a dónde:** GET /api/importaciones/<id>/ — getImportacion
3. **Llamada `GET /api/importaciones/{id}/`**
   - **Capa compartida:** `getImportacion()` en `shared/src/api/importaciones.ts:42`. Sale con `urlBase` + ruta y, si la ruta es privada, con `Authorization: Bearer`.
   - **Gateway** (`gateway/app/proxy.py`): valida el token (firma, vencimiento y que la sesión siga activa); si no sirve responde 401 y no pasa. Quita el token, pone `X-Usuario-Id`, `X-Organizacion-Id`, `X-Rol`, `X-Sesion-Id` y `X-Correlation-ID`, y la reenvía a `connectors`.
   - **Servicio `connectors`:** `ImportacionViewSet.get_queryset` en `services/connectors/connectors/views.py:474`. [Paso a paso](backend.md#ruta-get-api-importaciones-id).
   - **Base de datos y otros:** lee `importacion`.
   - **Respuesta:** 200 con la importación, su estado, sus contadores y sus errores. 404 si no existe o es de otra organización.
4. **De vuelta en la pantalla:** la respuesta llega a la misma función del paso 1, que actualiza lo que se ve (éxito y error están descritos ahí).

#### Revisar cuentas conectadas

- **Qué botón es:** enlace (BotonEnlace secundario), definido en `frontend/web/src/pages/ImportacionPage.tsx:196`
- **Qué hace:** Lleva a Cuentas conectadas para volver a autorizar el correo. No reautoriza desde aquí.
- **Cuándo se ve o se bloquea:** Solo en importaciones de origen correo, cuando hayQueReconectar da true (components/importacion/reconexion.ts:58): (a) la cuenta se encontró y tiene necesita_reautorizacion; (b) la cuenta se encontró sana, la importación trae un error con código requiere_reautorizacion / sin_credenciales / permiso_insuficiente y la cuenta no cambió después de terminada_en; (c) no hay cuenta, ya no está en el listado o falló su consulta, y la importación trae uno de esos códigos. No aparece mientras la cuenta carga ni en CSV. La cuenta solo se consulta con la importación terminada; antes de eso rige el caso (c).

**Recorrido de los datos**

1. **En la pantalla:** clic → <Link to="/cuentas">.
2. **Qué manda y a dónde:** ninguna en el clic. Para decidir si se muestra, la página pide GET /api/conectores/?page=N&page_size=100 (getCuentasConectadas, vía hooks/useCuentaDeImportacion.ts) cuando la importación ya terminó y trae `cuenta`.
3. **Llamada `GET /api/conectores/`**
   - **Capa compartida:** `getCuentasConectadas()` en `shared/src/api/cuentas.ts:15`. Sale con `urlBase` + ruta y, si la ruta es privada, con `Authorization: Bearer`.
   - **Gateway** (`gateway/app/proxy.py`): valida el token (firma, vencimiento y que la sesión siga activa); si no sirve responde 401 y no pasa. Quita el token, pone `X-Usuario-Id`, `X-Organizacion-Id`, `X-Rol`, `X-Sesion-Id` y `X-Correlation-ID`, y la reenvía a `connectors`.
   - **Servicio `connectors`:** `CuentaConectadaViewSet.get_queryset` en `services/connectors/connectors/views.py:116`. [Paso a paso](backend.md#ruta-get-api-conectores).
   - **Base de datos y otros:** lee `cuenta_conectada`.
   - **Respuesta:** 200 con la página de cuentas conectadas. 400 si un filtro no es válido.
4. **De vuelta en la pantalla:** la respuesta llega a la misma función del paso 1, que actualiza lo que se ve (éxito y error están descritos ahí).
5. **A dónde lleva:** /cuentas

#### Reintentar (falló la carga de «Cobros encontrados»)

- **Qué botón es:** botón, definido en `frontend/web/src/components/ui/ErrorConReintento.tsx:18 (usado en frontend/web/src/components/candidatos/ListaCandidatos.tsx:73)`
- **Qué hace:** Vuelve a pedir la página actual de cobros de esta importación.
- **Cuándo se ve o se bloquea:** Solo cuando falló la carga de candidatos. La sección entera existe solo si la importación está completada y candidatos_detectados > 0 (ImportacionPage.tsx:100).

**Recorrido de los datos**

1. **En la pantalla:** clic → reintentar (ListaCandidatos.tsx:40) → alReintentar = recargar de useCandidatos (hooks/useCandidatos.ts:62) → setRecargas(+1) → estado 'cargando' («Cargando los cobros encontrados…») y pide de nuevo; el foco pasa a la sección. Éxito: la lista. Error: «No pudimos cargar los cobros encontrados. Intenta de nuevo.» o sin red.
2. **Qué manda y a dónde:** GET /api/candidatos/?page=N&page_size=10&importacion=<id> — getCandidatos (frontend/shared/src/api/candidatos.ts:75)
3. **Llamada `GET /api/candidatos/`**
   - **Capa compartida:** `getCandidatos()` en `shared/src/api/candidatos.ts:75`. Sale con `urlBase` + ruta y, si la ruta es privada, con `Authorization: Bearer`.
   - **Gateway** (`gateway/app/proxy.py`): valida el token (firma, vencimiento y que la sesión siga activa); si no sirve responde 401 y no pasa. Quita el token, pone `X-Usuario-Id`, `X-Organizacion-Id`, `X-Rol`, `X-Sesion-Id` y `X-Correlation-ID`, y la reenvía a `connectors`.
   - **Servicio `connectors`:** `CobroCandidatoViewSet.get_queryset` en `services/connectors/connectors/views.py:732`. [Paso a paso](backend.md#ruta-get-api-candidatos).
   - **Base de datos y otros:** lee `cobro_candidato`.
   - **Respuesta:** 200 con la página de cobros encontrados. 400 si un filtro no es válido.
4. **De vuelta en la pantalla:** la respuesta llega a la misma función del paso 1, que actualiza lo que se ve (éxito y error están descritos ahí).

#### Seleccionar todos los de esta página

- **Qué botón es:** casilla (con estado indeterminado), definido en `frontend/web/src/components/candidatos/ListaCandidatos.tsx:211`
- **Qué hace:** Selecciona todos los cobros pendientes de la página, o los deselecciona si ya estaban todos.
- **Cuándo se ve o se bloquea:** Visible si la página tiene al menos un cobro en estado 'propuesto'. Marcada si están todos; indeterminada si hay algunos. No se deshabilita durante una tanda de confirmación o rechazo.

**Recorrido de los datos**

1. **En la pantalla:** onChange → seleccion.alAlternarPagina (hooks/useSeleccionCandidatos.ts:48): si todos los decidibles están elegidos deja el conjunto vacío, si no los elige todos. Cambian las casillas de las filas, el texto «N seleccionados» / «Ninguno seleccionado» (con «· N no se pueden confirmar: proveedor sin reconocer» si corresponde) y las etiquetas de «Confirmar» / «Rechazar».
2. **Termina en el navegador:** no llama al backend.

#### aria-label «Seleccionar <nombre>, <importe>, <fecha>» (una por cobro)

- **Qué botón es:** casilla, definido en `frontend/web/src/components/candidatos/ListaCandidatos.tsx:129`
- **Qué hace:** Agrega o quita ese cobro de la selección.
- **Cuándo se ve o se bloquea:** Solo en cobros con estado 'propuesto'. Los ya confirmados o rechazados muestran un hueco sin casilla. No se deshabilita durante una tanda.

**Recorrido de los datos**

1. **En la pantalla:** onChange → seleccion.alAlternar(id) (useSeleccionCandidatos.ts:39) → actualiza el conjunto; cambia el conteo y los botones de la barra.
2. **Termina en el navegador:** no llama al backend.

#### Limpiar selección

- **Qué botón es:** botón, definido en `frontend/web/src/components/candidatos/ListaCandidatos.tsx:218`
- **Qué hace:** Deja la selección vacía.
- **Cuándo se ve o se bloquea:** Solo con al menos un cobro seleccionado. Deshabilitado mientras corre una tanda de confirmar o rechazar.

**Recorrido de los datos**

1. **En la pantalla:** clic → limpiar (línea 192) → seleccion.alLimpiar() y el foco vuelve a la casilla «Seleccionar todos…». El botón desaparece y el conteo queda en «Ninguno seleccionado».
2. **Termina en el navegador:** no llama al backend.

#### «Confirmar» (0 confirmables) / «Confirmar 1 cobro» / «Confirmar N cobros»; mientras corre: «Confirmando…»

- **Qué botón es:** botón, definido en `frontend/web/src/components/candidatos/ListaCandidatos.tsx:224`
- **Qué hace:** Confirma, uno por uno y en paralelo, los cobros seleccionados que tienen proveedor reconocido. Confirmar deja la orden en cola: todavía no crea la suscripción ni el cobro.
- **Cuándo se ve o se bloquea:** Visible con la barra de selección (al menos un cobro 'propuesto' en la página). Deshabilitado si ninguno de los seleccionados es confirmable (sin selección, o todos sin proveedor reconocido) o si hay una tanda en curso. Spinner mientras confirma.

**Recorrido de los datos**

1. **En la pantalla:** clic → confirmar (ListaCandidatos.tsx:46) → decisiones.alConfirmar → RevisionDeCandidatos.tsx:23 filtra los elegidos que están en idsParaConfirmar → confirmar de useDecisionesDeCandidatos (hooks/useDecisionesDeCandidatos.ts:110) → decidir('confirmar'): una tanda a la vez (y nada si cambió la sesión), borra el resultado anterior, Promise.all de confirmarCandidato(id). Cada cobro queda 'hecho' (200) o 'fallido' con su mensaje: 409 candidato_rechazado «Ya está rechazado y esa decisión no se puede deshacer desde aquí.», 409 servicio_sin_resolver «No se reconoció el proveedor, así que no se puede crear la suscripción.», 409 tipo_sin_regla «No hay una regla para este tipo de cobro.», 409 importe_fuera_de_rango «El monto es mayor que el máximo que se puede registrar. Revisa el archivo o el correo.», 404 «Ya no está disponible. Recarga la lista.», 403/410 «Tu sesión no tiene acceso a este cobro. Vuelve a iniciar sesión.», sin red, o «No se pudo confirmar. Inténtalo de nuevo.». Al terminar muestra el panel «Resultado de la confirmación»: «Confirmaste N cobros. Las órdenes se envían a Suscripciones; revisa ahí la suscripción y el cobro.», «Confirmaste N de M cobros; el resto no se pudo. Las órdenes se envían a Suscripciones…», o «No se pudo confirmar el cobro.» / «…ningún cobro.»; y recarga la lista (alTerminar = recargar). Los confirmados pierden la casilla y muestran «orden pendiente de aplicar…».
2. **Qué manda y a dónde:** POST /api/candidatos/<id>/confirmar/ por cada cobro, sin cuerpo — confirmarCandidato (frontend/shared/src/api/candidatos.ts:118); al terminar, GET /api/candidatos/?page=N&page_size=10&importacion=<id> (getCandidatos)
3. **Llamada `POST /api/candidatos/{id}/confirmar/`**
   - **Capa compartida:** `confirmarCandidato()` en `shared/src/api/candidatos.ts:118`. Sale con `urlBase` + ruta y, si la ruta es privada, con `Authorization: Bearer`.
   - **Gateway** (`gateway/app/proxy.py`): valida el token (firma, vencimiento y que la sesión siga activa); si no sirve responde 401 y no pasa. Quita el token, pone `X-Usuario-Id`, `X-Organizacion-Id`, `X-Rol`, `X-Sesion-Id` y `X-Correlation-ID`, y la reenvía a `connectors`.
   - **Servicio `connectors`:** `CobroCandidatoViewSet.confirmar` en `services/connectors/connectors/views.py:817`. [Paso a paso](backend.md#ruta-post-api-candidatos-id-confirmar).
   - **Base de datos y otros:** actualiza `cobro_candidato`; crea una fila en `connectors_event_outbox`. Más tarde, por RabbitMQ, el servicio de suscripciones crea la suscripción y el cobro.
   - **Respuesta:** 200 con el candidato en `confirmado` y `aplicacion: por_enviar`. 409 con `candidato_rechazado`, `servicio_sin_resolver`, `tipo_sin_regla` o `importe_fuera_de_rango`.
4. **Llamada `GET /api/candidatos/`**
   - **Capa compartida:** `getCandidatos()` en `shared/src/api/candidatos.ts:75`. Sale con `urlBase` + ruta y, si la ruta es privada, con `Authorization: Bearer`.
   - **Gateway** (`gateway/app/proxy.py`): valida el token (firma, vencimiento y que la sesión siga activa); si no sirve responde 401 y no pasa. Quita el token, pone `X-Usuario-Id`, `X-Organizacion-Id`, `X-Rol`, `X-Sesion-Id` y `X-Correlation-ID`, y la reenvía a `connectors`.
   - **Servicio `connectors`:** `CobroCandidatoViewSet.get_queryset` en `services/connectors/connectors/views.py:732`. [Paso a paso](backend.md#ruta-get-api-candidatos).
   - **Base de datos y otros:** lee `cobro_candidato`.
   - **Respuesta:** 200 con la página de cobros encontrados. 400 si un filtro no es válido.
5. **De vuelta en la pantalla:** la respuesta llega a la misma función del paso 1, que actualiza lo que se ve (éxito y error están descritos ahí).

#### «Rechazar» (sin selección) / «Rechazar 1 cobro» / «Rechazar N cobros»; mientras corre: «Rechazando…»

- **Qué botón es:** botón, definido en `frontend/web/src/components/candidatos/ListaCandidatos.tsx:232`
- **Qué hace:** Abre la pregunta de confirmación del rechazo. No rechaza todavía.
- **Cuándo se ve o se bloquea:** Visible con la barra de selección. Deshabilitado sin selección o con una tanda en curso. Spinner mientras se rechaza.

**Recorrido de los datos**

1. **En la pantalla:** clic → setPreguntandoRechazo(true) → se abre el Modal tipo alerta «¿Rechazar N cobros?» con «No se puede deshacer.» y el foco en «Cancelar».
2. **Termina en el navegador:** no llama al backend.

#### Cancelar (modal «¿Rechazar N cobros?»)

- **Qué botón es:** botón de modal, definido en `frontend/web/src/components/candidatos/ListaCandidatos.tsx:251`
- **Qué hace:** Cierra la pregunta sin rechazar nada.
- **Cuándo se ve o se bloquea:** Visible con el modal abierto. Recibe el foco inicial (data-autofocus).

**Recorrido de los datos**

1. **En la pantalla:** clic → setPreguntandoRechazo(false). La selección se conserva.
2. **Termina en el navegador:** no llama al backend.

#### Rechazar (modal «¿Rechazar N cobros?»)

- **Qué botón es:** botón de modal (peligro), definido en `frontend/web/src/components/candidatos/ListaCandidatos.tsx:254`
- **Qué hace:** Rechaza todos los cobros seleccionados, tengan o no proveedor. Es definitivo.
- **Cuándo se ve o se bloquea:** Visible con el modal abierto. Siempre habilitado dentro del modal.

**Recorrido de los datos**

1. **En la pantalla:** clic → cierra el modal → alRechazar → rechazar (ListaCandidatos.tsx:50) → RevisionDeCandidatos.tsx:24 → rechazar de useDecisionesDeCandidatos (línea 111) → decidir('rechazar'): Promise.all de rechazarCandidato(id). Cada cobro queda 'hecho' o 'fallido': 409 candidato_ya_confirmado «Ya está confirmado: desde aquí no se puede rechazar.», 404, 403/410, sin red, o «No se pudo rechazar. Inténtalo de nuevo.». Al terminar muestra «Resultado del rechazo» («Rechazaste N cobros.» / «Rechazaste N de M cobros; el resto no se pudo.» / «No se pudo rechazar el cobro.» o «…ningún cobro.») y recarga la lista. Si la página recargada ya no existe (404 con página > 1), useCandidatos retrocede una página solo (hooks/useCandidatos.ts:47).
2. **Qué manda y a dónde:** POST /api/candidatos/<id>/rechazar/ por cada cobro, sin cuerpo — rechazarCandidato (frontend/shared/src/api/candidatos.ts:127); al terminar, GET /api/candidatos/?page=N&page_size=10&importacion=<id>
3. **Llamada `POST /api/candidatos/{id}/rechazar/`**
   - **Capa compartida:** `rechazarCandidato()` en `shared/src/api/candidatos.ts:127`. Sale con `urlBase` + ruta y, si la ruta es privada, con `Authorization: Bearer`.
   - **Gateway** (`gateway/app/proxy.py`): valida el token (firma, vencimiento y que la sesión siga activa); si no sirve responde 401 y no pasa. Quita el token, pone `X-Usuario-Id`, `X-Organizacion-Id`, `X-Rol`, `X-Sesion-Id` y `X-Correlation-ID`, y la reenvía a `connectors`.
   - **Servicio `connectors`:** `CobroCandidatoViewSet.rechazar` en `services/connectors/connectors/views.py:774`. [Paso a paso](backend.md#ruta-post-api-candidatos-id-rechazar).
   - **Base de datos y otros:** actualiza `cobro_candidato`.
   - **Respuesta:** 200 con el candidato en `rechazado`. 409 `candidato_ya_confirmado` si ya se había confirmado.
4. **Llamada `GET /api/candidatos/`**
   - **Capa compartida:** `getCandidatos()` en `shared/src/api/candidatos.ts:75`. Sale con `urlBase` + ruta y, si la ruta es privada, con `Authorization: Bearer`.
   - **Gateway** (`gateway/app/proxy.py`): valida el token (firma, vencimiento y que la sesión siga activa); si no sirve responde 401 y no pasa. Quita el token, pone `X-Usuario-Id`, `X-Organizacion-Id`, `X-Rol`, `X-Sesion-Id` y `X-Correlation-ID`, y la reenvía a `connectors`.
   - **Servicio `connectors`:** `CobroCandidatoViewSet.get_queryset` en `services/connectors/connectors/views.py:732`. [Paso a paso](backend.md#ruta-get-api-candidatos).
   - **Base de datos y otros:** lee `cobro_candidato`.
   - **Respuesta:** 200 con la página de cobros encontrados. 400 si un filtro no es válido.
5. **De vuelta en la pantalla:** la respuesta llega a la misma función del paso 1, que actualiza lo que se ve (éxito y error están descritos ahí).

#### aria-label «Cerrar» (X del modal «¿Rechazar N cobros?»)

- **Qué botón es:** botón de modal (ícono), definido en `frontend/web/src/components/ui/Modal.tsx:148 (el aria-label está en la línea 152)`
- **Qué hace:** Cierra la pregunta sin rechazar. Escape hace lo mismo.
- **Cuándo se ve o se bloquea:** Visible con el modal abierto.

**Recorrido de los datos**

1. **En la pantalla:** clic → cerrar.current() → setPreguntandoRechazo(false). Al ser tipo 'alerta', tocar el fondo no cierra.
2. **Termina en el navegador:** no llama al backend.

#### Cerrar (panel «Resultado de la confirmación» / «Resultado del rechazo»)

- **Qué botón es:** botón, definido en `frontend/web/src/components/candidatos/ListaCandidatos.tsx:331`
- **Qué hace:** Oculta el panel con el resultado de la última tanda.
- **Cuándo se ve o se bloquea:** Solo mientras hay un resultado de tanda. También desaparece solo al iniciar otra tanda. Se ve incluso mientras la lista se recarga o si la recarga falla.

**Recorrido de los datos**

1. **En la pantalla:** clic → cerrarResultado (ListaCandidatos.tsx:54) → decisiones.alCerrarResultado → setResultado(null) en useDecisionesDeCandidatos (línea 113); el foco pasa a la sección de la lista.
2. **Termina en el navegador:** no llama al backend.

#### Anterior

- **Qué botón es:** botón de paginación, definido en `frontend/web/src/components/candidatos/ListaCandidatos.tsx:369`
- **Qué hace:** Va a la página anterior de cobros encontrados.
- **Cuándo se ve o se bloquea:** Visible cuando la lista cargó con count > 0. Deshabilitado si el servidor devuelve previous === null. Desaparece mientras carga.

**Recorrido de los datos**

1. **En la pantalla:** clic → alCambiar(pagina - 1) → cambiarPagina (ListaCandidatos.tsx:36) → irAPagina de useCandidatos (línea 58) → el efecto pone 'cargando', pide la página y el foco pasa a la sección. Éxito: nueva lista y «Página X de Y». Error: caja con «Reintentar». La selección de la página que se deja se pierde (solo vale lo visible).
2. **Qué manda y a dónde:** GET /api/candidatos/?page=<N-1>&page_size=10&importacion=<id> — getCandidatos
3. **Llamada `GET /api/candidatos/`**
   - **Capa compartida:** `getCandidatos()` en `shared/src/api/candidatos.ts:75`. Sale con `urlBase` + ruta y, si la ruta es privada, con `Authorization: Bearer`.
   - **Gateway** (`gateway/app/proxy.py`): valida el token (firma, vencimiento y que la sesión siga activa); si no sirve responde 401 y no pasa. Quita el token, pone `X-Usuario-Id`, `X-Organizacion-Id`, `X-Rol`, `X-Sesion-Id` y `X-Correlation-ID`, y la reenvía a `connectors`.
   - **Servicio `connectors`:** `CobroCandidatoViewSet.get_queryset` en `services/connectors/connectors/views.py:732`. [Paso a paso](backend.md#ruta-get-api-candidatos).
   - **Base de datos y otros:** lee `cobro_candidato`.
   - **Respuesta:** 200 con la página de cobros encontrados. 400 si un filtro no es válido.
4. **De vuelta en la pantalla:** la respuesta llega a la misma función del paso 1, que actualiza lo que se ve (éxito y error están descritos ahí).
5. **A dónde lleva:** no navega (la página no va en la URL)

#### Siguiente

- **Qué botón es:** botón de paginación, definido en `frontend/web/src/components/candidatos/ListaCandidatos.tsx:381`
- **Qué hace:** Va a la página siguiente de cobros encontrados.
- **Cuándo se ve o se bloquea:** Visible cuando la lista cargó con count > 0. Deshabilitado si next === null. Desaparece mientras carga.

**Recorrido de los datos**

1. **En la pantalla:** clic → alCambiar(pagina + 1) → mismo camino que «Anterior».
2. **Qué manda y a dónde:** GET /api/candidatos/?page=<N+1>&page_size=10&importacion=<id> — getCandidatos
3. **Llamada `GET /api/candidatos/`**
   - **Capa compartida:** `getCandidatos()` en `shared/src/api/candidatos.ts:75`. Sale con `urlBase` + ruta y, si la ruta es privada, con `Authorization: Bearer`.
   - **Gateway** (`gateway/app/proxy.py`): valida el token (firma, vencimiento y que la sesión siga activa); si no sirve responde 401 y no pasa. Quita el token, pone `X-Usuario-Id`, `X-Organizacion-Id`, `X-Rol`, `X-Sesion-Id` y `X-Correlation-ID`, y la reenvía a `connectors`.
   - **Servicio `connectors`:** `CobroCandidatoViewSet.get_queryset` en `services/connectors/connectors/views.py:732`. [Paso a paso](backend.md#ruta-get-api-candidatos).
   - **Base de datos y otros:** lee `cobro_candidato`.
   - **Respuesta:** 200 con la página de cobros encontrados. 400 si un filtro no es válido.
4. **De vuelta en la pantalla:** la respuesta llega a la misma función del paso 1, que actualiza lo que se ve (éxito y error están descritos ahí).

## Observaciones

Lo que apareció al revisar esta área: controles que no hacen nada, código sin usar, comportamientos que conviene conocer y lo que no se pudo confirmar solo leyendo.

- Prefijo de las rutas: el cliente arma `${urlBase}${path}` (frontend/shared/src/api/cliente.ts:154); urlBase sale de window.ojoDesktop?.apiUrl, luego VITE_API_URL y por omisión «http://localhost:8000/api» (frontend/web/src/main.tsx:11). Con eso las rutas quedan /api/conectores/…, /api/importaciones/… y /api/candidatos/…, y el gateway manda los tres prefijos al servicio connectors (gateway/config/settings.py:98, 100 y 105). El servicio registra conectores, importaciones y candidatos en services/connectors/connectors/urls.py:17-29. No pude confirmar el valor de VITE_API_URL en producción.
- El consentimiento no llega al servidor: ConectarCorreo llama onIniciar(proveedor, {consentimiento: true, version_texto: 'correo-v1'}), pero iniciarFlujoCorreo (App.tsx:56) solo recibe el proveedor y el POST manda { proveedor, retorno }. La casilla solo habilita el botón. El comentario de ConectarCorreo.tsx:10 lo marca como «propuesta pendiente de aceptación FE-03».
- Posible error en «Volver a autorizar»: el botón pasa solo el proveedor y la página busca la PRIMERA cuenta con ese proveedor que necesite reautorización (CuentasConectadasPage.tsx:239-245). Con dos cuentas del mismo proveedor por reautorizar, apretar el botón de la segunda muestra el spinner en la primera. La petición es la misma (solo lleva el proveedor), así que lo que queda mal es el indicador de carga.
- «Volver a autorizar» no pide la casilla de consentimiento; «Conectar …» sí.
- «Desconectar» también aparece en cuentas de proveedor csv (la única condición es estado !== 'desconectada'). No revisé si el backend acepta DELETE sobre una cuenta csv.
- Retorno OAuth: no tiene botón de reintentar. La llamada POST /api/conectores/autorizaciones/callback/ con { estado_oauth, codigo | error } (procesarCallbackOAuth, shared/src/api/cuentas.ts:90) sale sola al montar, no por un control, y antes limpia state/code/error de la URL con navigate('/oauth/retorno', {replace: true}). La ruta está dentro de <RutaPrivada>; no revisé qué pasa con los parámetros si llegas sin sesión.
- Las casillas («Seleccionar todos…» y las de cada cobro) no se deshabilitan durante una tanda; solo los botones. Cambiar la selección en ese rato no afecta la tanda que ya salió. Al terminar, la lista entra a 'cargando' y la barra desaparece.
- Código sin uso desde la web: useCandidatos y getCandidatos aceptan filtros `origen` y `estado`, pero ningún selector los usa; RevisionDeCandidatos solo pasa `importacion`. ListaCandidatos admite funcionar sin `seleccion` ni `decisiones`, pero la única pantalla que la usa pasa las dos. El texto vacío «Todavía no hay cobros encontrados…» (ListaCandidatos.tsx:75) casi no se alcanza: la sección solo se monta con candidatos_detectados > 0.
- EmptyState puede mostrar un botón de acción (components/subscriptions/EmptyState.tsx:41), pero en esta área se usa sin actionLabel ni onAction, así que no dibuja ningún botón.
- CuentasConectadasPage tiene dos ramas que hoy no se alcanzan porque App.tsx siempre pasa las props: «La conexión con Gmail y Outlook todavía no está disponible.» (sin accionConectar) y el estado 'no_disponible' de la lista (sin cargarCuentas). Ninguna tiene controles.
- No hay banderas de función ni chequeos de plan o permiso en el front para esta área. Las cuatro rutas están dentro de <RutaPrivada> (App.tsx:98). Un 403 o 410 al confirmar o rechazar se muestra como «Tu sesión no tiene acceso a este cobro. Vuelve a iniciar sesión.».
- No listé los controles de AppLayout (barra lateral, encabezado, campana): son globales. El menú lateral enlaza /cuentas (components/layout/BarraLateral.tsx:21) y Configuración tiene un BotonEnlace a /cuentas (pages/ConfiguracionPage.tsx:61). Busqué '/importaciones' en todo frontend/web/src: no hay entrada de menú; se llega solo por «Ver importaciones» en Cuentas y por la redirección tras subir un CSV. No revisé si alguna alerta arma un enlace hacia allá con una URL que venga del servidor.
- Cargas automáticas sin control: GET /api/conectores/ al entrar a /cuentas y cuando cambia la sesión; GET /api/importaciones/?mias=true&page=1 y ?origen=correo&page=1 al entrar a /importaciones; sondeo de GET /api/importaciones/<id>/ cada 1 a 10 s en el detalle (se pausa con la pestaña oculta, se detiene tras 3 fallos o al terminar); GET /api/conectores/ en el detalle de una importación de correo ya terminada; GET /api/candidatos/ al mostrarse «Cobros encontrados».
- Subida de CSV: el gateway trata aparte POST /api/importaciones/archivos/ (gateway/app/proxy.py:67) y responde 413 con codigo 'archivo_excedido' y el texto en el campo `archivo`. El front muestra ese texto tal cual («La petición pesa N bytes y el máximo del archivo es …»), porque mensajeDesdeCuerpo lee `archivo` después de `detail` (cliente.ts:99-101).
- Tras confirmar, cada cobro muestra el estado de su orden: «orden por enviar a Suscripciones», «orden enviada, esperando respuesta de Suscripciones», «aplicada en Suscripciones» o «Suscripciones no pudo aplicar la orden» (ListaCandidatos.tsx:110-116). Ese estado solo se actualiza al recargar la lista de cobros encontrados.

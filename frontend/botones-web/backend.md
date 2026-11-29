# Botones de la web — Recorrido en el backend

[← Índice de botones de la web](../BOTONES-WEB.md)

Lo que pasa con cada llamada desde que entra al gateway hasta que vuelve la respuesta. Las fichas de los botones enlazan acá.

Todas entran por el gateway (`gateway/app/proxy.py`), que hace siempre lo mismo: busca a qué servicio va la ruta, descarta cualquier cabecera de identidad que venga del cliente, valida el token si la ruta no es pública (`gateway/app/identidad.py`), pone la identidad en cabeceras y reenvía la petición con el mismo método, ruta, cuerpo y consulta. Si el servicio no contesta responde 502 o 504.

### Servicio `analytics`

<a id="ruta-post-api-asistente"></a>

#### `POST /api/asistente/`

- **La usan:** 3 controles de la web
- **Función de la capa compartida:** `consultarAsistente()` en `shared/src/api/asistente.ts:30`
- **Gateway:** valida el token (firma, vencimiento y que la sesión siga activa); si no sirve responde 401 y no pasa. Quita el token, pone `X-Usuario-Id`, `X-Organizacion-Id`, `X-Rol`, `X-Sesion-Id` y `X-Correlation-ID`, y la reenvía a `analytics`. Antes de reenviar le pregunta a `auth` por el plan (`GET /api/usuarios/me/permisos/`): sin Premium vigente responde 403; con Premium agrega `X-Plan`.
- **Vista:** `asistente` en `services/analytics/analytics/views.py:104`
- **Paso a paso en el servicio:**
  1. Vuelve a comprobar que venga `X-Plan: premium` (403 si no).
  2. Exige organización y usuario y valida el mensaje con `ConsultaAsistenteSerializer`.
  3. `construir_contexto` arma los datos de la organización que se le pasan a la IA.
  4. Consulta al proveedor de IA bajo la política de tiempo máximo y cuotas (`_politica_ia`).
  5. Si la IA no responde o los datos están incompletos, arma un resumen local sin IA y marca la respuesta como degradada.
- **Base de datos y otros:** lee los datos de uso y suscripciones que junta `construir_contexto`; llama al proveedor de IA.
- **Respuesta:** 200 con `estado`, `motivo`, `datos` y `respuesta` (de la IA o el resumen local).

<a id="ruta-get-api-recomendaciones"></a>

#### `GET /api/recomendaciones/`

- **La usan:** 1 controles de la web
- **Función de la capa compartida:** `getRecomendaciones()` en `shared/src/api/recomendaciones.ts:33`
- **Gateway:** valida el token (firma, vencimiento y que la sesión siga activa); si no sirve responde 401 y no pasa. Quita el token, pone `X-Usuario-Id`, `X-Organizacion-Id`, `X-Rol`, `X-Sesion-Id` y `X-Correlation-ID`, y la reenvía a `analytics`. Antes de reenviar le pregunta a `auth` por el plan (`GET /api/usuarios/me/permisos/`): sin Premium vigente responde 403; con Premium agrega `X-Plan`.
- **Vista:** `recomendaciones_list` en `services/analytics/analytics/views.py:316`
- **Paso a paso en el servicio:**
  1. Toma la organización de las cabeceras y, si viene, valida la moneda.
  2. Lee las recomendaciones vigentes de la organización y saca las que la persona descartó y siguen descartadas.
  3. Deja solo las que superan el umbral mínimo de ahorro configurado para su moneda.
- **Base de datos y otros:** lee `recomendacion_consolidacion` y los descartes (modelo `RecomendacionDescartada`).
- **Respuesta:** 200 con `results`, `total`, si está `disponible` y, cuando no hay nada, `motivo_sin_sugerencias`.

<a id="ruta-post-api-recomendaciones-id-dismiss"></a>

#### `POST /api/recomendaciones/{id}/dismiss/`

- **La usan:** 1 controles de la web
- **Función de la capa compartida:** `descartarRecomendacion()` en `shared/src/api/recomendaciones.ts:73`
- **Gateway:** valida el token (firma, vencimiento y que la sesión siga activa); si no sirve responde 401 y no pasa. Quita el token, pone `X-Usuario-Id`, `X-Organizacion-Id`, `X-Rol`, `X-Sesion-Id` y `X-Correlation-ID`, y la reenvía a `analytics`. Antes de reenviar le pregunta a `auth` por el plan (`GET /api/usuarios/me/permisos/`): sin Premium vigente responde 403; con Premium agrega `X-Plan`.
- **Vista:** `recomendaciones_dismiss` en `services/analytics/analytics/views.py:402`
- **Paso a paso en el servicio:**
  1. Valida que el id sea un UUID y que la recomendación sea de la organización (404 si no).
  2. Valida `dias_vigencia` y `motivo`.
  3. Crea o actualiza el descarte con quién lo hizo y hasta cuándo vale.
- **Base de datos y otros:** lee `recomendacion_consolidacion`; crea o actualiza el descarte (modelo `RecomendacionDescartada`).
- **Respuesta:** 200 con el descarte guardado.

<a id="ruta-get-api-recomendaciones-id-explicar"></a>

#### `GET /api/recomendaciones/{id}/explicar/`

- **La usan:** 2 controles de la web
- **Función de la capa compartida:** `explicarRecomendacion()` en `shared/src/api/recomendaciones.ts:57`
- **Gateway:** valida el token (firma, vencimiento y que la sesión siga activa); si no sirve responde 401 y no pasa. Quita el token, pone `X-Usuario-Id`, `X-Organizacion-Id`, `X-Rol`, `X-Sesion-Id` y `X-Correlation-ID`, y la reenvía a `analytics`. Antes de reenviar le pregunta a `auth` por el plan (`GET /api/usuarios/me/permisos/`): sin Premium vigente responde 403; con Premium agrega `X-Plan`.
- **Vista:** `recomendaciones_explicar` en `services/analytics/analytics/explicaciones_api.py:43`
- **Paso a paso en el servicio:**
  1. Valida el id y busca la recomendación vigente de la organización que no esté descartada.
  2. Comprueba que supere el umbral de ahorro de su moneda (404 si no).
  3. `explicar` arma la explicación a partir de los datos de la recomendación.
- **Base de datos y otros:** lee `recomendacion_consolidacion` y los descartes.
- **Respuesta:** 200 con la explicación. 404 «Recomendación no encontrada.».

### Servicio `auth`

<a id="ruta-post-api-auth-change-password"></a>

#### `POST /api/auth/change-password/`

- **La usan:** 1 controles de la web
- **Función de la capa compartida:** `cambiarContrasena()` en `shared/src/api/usuarios.ts:62`
- **Gateway:** valida el token (firma, vencimiento y que la sesión siga activa); si no sirve responde 401 y no pasa. Quita el token, pone `X-Usuario-Id`, `X-Organizacion-Id`, `X-Rol`, `X-Sesion-Id` y `X-Correlation-ID`, y la reenvía a `auth`.
- **Vista:** `CambioClaveView.post` en `services/auth/app/perfil.py:40`
- **Paso a paso en el servicio:**
  1. Valida con `CambioClaveSerializer` (contraseña actual y nueva).
  2. Dentro de una transacción toma el usuario de las cabeceras (`usuario_del_contexto`) y lo bloquea.
  3. Si la contraseña actual no es, responde 400 en el campo `password_actual`.
  4. Guarda la contraseña nueva y registra credenciales nuevas (`registrar_credenciales`).
- **Base de datos y otros:** actualiza el modelo `User`; escribe en Redis.
- **Respuesta:** 200 «Contraseña actualizada. Inicia sesión nuevamente.». 503 si Redis no responde.

<a id="ruta-post-api-auth-email-verification-confirm"></a>

#### `POST /api/auth/email-verification/confirm/`

- **La usan:** 1 controles de la web
- **Función de la capa compartida:** `confirmarCorreo()` en `shared/src/auth.ts:630`
- **Gateway:** ruta pública: no exige token. Le pone `X-Correlation-ID` y la reenvía tal cual a `auth`.
- **Vista:** `ConfirmacionVerificacionView.post` en `services/auth/app/verificacion_correo_api.py:59`
- **Paso a paso en el servicio:**
  1. Valida el token del enlace.
  2. Llama a `confirmar_verificacion` (`verificacion_correo.py`): busca la solicitud por la huella del token, comprueba que el correo siga libre y lo deja como correo verificado del usuario.
- **Base de datos y otros:** lee `solicitud_verificacion_correo`; actualiza el modelo `User`.
- **Respuesta:** 200 «Correo verificado.». 400 si el token es inválido, está revocado o ya se consumió.

<a id="ruta-post-api-auth-email-verification-request"></a>

#### `POST /api/auth/email-verification/request/`

- **La usan:** 2 controles de la web
- **Función de la capa compartida:** `solicitarCambioCorreo()` en `shared/src/api/cambioCorreo.ts:22`; `reenviarVerificacion()` en `shared/src/api/verificacionCorreo.ts:12`
- **Gateway:** valida el token (firma, vencimiento y que la sesión siga activa); si no sirve responde 401 y no pasa. Quita el token, pone `X-Usuario-Id`, `X-Organizacion-Id`, `X-Rol`, `X-Sesion-Id` y `X-Correlation-ID`, y la reenvía a `auth`.
- **Vista:** `SolicitudVerificacionView.post` en `services/auth/app/verificacion_correo_api.py:44`
- **Paso a paso en el servicio:**
  1. Valida el cuerpo (correo y contraseña son opcionales; cambiar el correo exige la contraseña actual).
  2. Llama a `solicitar_verificacion` (`verificacion_correo.py`) con el usuario de `X-Usuario-Id`: comprueba que el correo no sea de otra cuenta, guarda la solicitud y envía el enlace por correo.
  3. El correo activo no cambia hasta que se confirme el enlace.
- **Base de datos y otros:** lee el modelo `User`; crea una fila en `solicitud_verificacion_correo`; envía un correo.
- **Respuesta:** 200 «Se envió el enlace de verificación.». Un error de negocio sale con su código, y 503 si el correo no se pudo enviar.

<a id="ruta-post-api-auth-google"></a>

#### `POST /api/auth/google/`

- **La usan:** 1 controles de la web
- **Función de la capa compartida:** `loginConGoogle()` en `shared/src/auth.ts:671`
- **Gateway:** ruta pública: no exige token. Le pone `X-Correlation-ID` y la reenvía tal cual a `auth`.
- **Vista:** `GoogleLoginView.post` en `services/auth/app/google_login.py:96`
- **Paso a paso en el servicio:**
  1. Valida el cuerpo (`id_token`, `nonce` y, si viene, `password`).
  2. Verifica el `id_token` contra Google y el nonce (`verificar_identidad`).
  3. Comprueba que el intento exista, no esté vencido y que la cookie del navegador calce; lo borra para que sea de un solo uso.
  4. Si esa cuenta de Google ya está vinculada, toma su usuario. Si no, busca un usuario con ese correo: sin usuario responde 409 `completar_registro`; con usuario exige la contraseña local (401 `vincular_google` si falta o no es) y recién ahí crea el vínculo.
  5. Emite los tokens con `emitir_tokens`, igual que el login normal.
- **Base de datos y otros:** lee y borra en `intento_google`; lee o crea en `identidad_google`; lee el modelo `User`; crea una fila en `sesion`.
- **Respuesta:** 200 con `access_token`, `refresh_token` y `usuario`. 400 cancelado, 401 `google_invalido` o `vincular_google`, 409 `completar_registro`, 503 si Google o Redis no responden.

<a id="ruta-get-api-auth-google-nonce"></a>

#### `GET /api/auth/google/nonce/`

- **La usan:** 2 controles de la web
- **Función de la capa compartida:** `pedirNonceGoogle()` en `shared/src/auth.ts:662`
- **Gateway:** ruta pública: no exige token. Le pone `X-Correlation-ID` y la reenvía tal cual a `auth`.
- **Vista:** `GoogleNonceView.get` en `services/auth/app/google_login.py:73`
- **Paso a paso en el servicio:**
  1. Si el servicio no tiene `GOOGLE_CLIENT_ID` responde 503 con `code: google_no_configurado`.
  2. Genera un nonce y un valor de navegador al azar, borra los intentos vencidos y guarda el intento nuevo (solo las huellas).
  3. Devuelve el nonce y deja el valor de navegador en una cookie `httponly` limitada a `/api/auth/google/`.
- **Base de datos y otros:** borra y crea filas en `intento_google`.
- **Respuesta:** 200 con `nonce`, `client_id` y `vence_en_segundos`, más la cookie.

<a id="ruta-post-api-auth-login"></a>

#### `POST /api/auth/login/`

- **La usan:** 1 controles de la web
- **Función de la capa compartida:** `login()` en `shared/src/auth.ts:156`
- **Gateway:** ruta pública: no exige token. Le pone `X-Correlation-ID` y la reenvía tal cual a `auth`.
- **Vista:** `LoginView.post` en `services/auth/app/views.py:151`
- **Paso a paso en el servicio:**
  1. Valida el cuerpo con `LoginSerializer` (correo y contraseña).
  2. Dentro de una transacción bloquea la fila del usuario y comprueba correo y contraseña con `authenticate`.
  3. Si no calzan responde 401 «Correo o contraseña inválidos», el mismo mensaje exista o no el correo.
  4. Registra las credenciales en Redis y llama a `emitir_tokens` (`sesiones.py`): crea la sesión, firma el token de acceso y el de renovación y deja la sesión en la caché de Redis.
- **Base de datos y otros:** lee el usuario (modelo `User`); crea una fila en `sesion`; escribe la sesión en Redis.
- **Respuesta:** 200 con `access_token`, `refresh_token` y `usuario` (id, nombre, correo). 400 si el cuerpo es inválido, 503 si Redis no responde (no se emiten tokens).

<a id="ruta-post-api-auth-logout"></a>

#### `POST /api/auth/logout/`

- **La usan:** 1 controles de la web
- **Función de la capa compartida:** `revocarSesion()` en `shared/src/auth.ts:570`
- **Gateway:** ruta pública: no exige token. Le pone `X-Correlation-ID` y la reenvía tal cual a `auth`.
- **Vista:** `LogoutView.post` en `services/auth/app/sesiones.py:106`
- **Paso a paso en el servicio:**
  1. Lee el `refresh_token` del cuerpo y valida su firma y vencimiento.
  2. Dentro de una transacción bloquea el usuario y la sesión de ese token y comprueba que el identificador del token sea el vigente.
  3. Revoca solo esa sesión (`revocar`).
- **Base de datos y otros:** lee el modelo `User`; actualiza `sesion`.
- **Respuesta:** 204 sin cuerpo. 401 si el token de renovación no sirve (no se cierra nada), 503 si Redis no responde.

<a id="ruta-post-api-auth-password-reset"></a>

#### `POST /api/auth/password-reset/`

- **La usan:** 1 controles de la web
- **Función de la capa compartida:** `solicitarRecuperacion()` en `shared/src/auth.ts:607`
- **Gateway:** ruta pública: no exige token. Le pone `X-Correlation-ID` y la reenvía tal cual a `auth`.
- **Vista:** `SolicitudRecuperacionView.post` en `services/auth/app/views.py:236`
- **Paso a paso en el servicio:**
  1. Valida el correo con `SolicitudRecuperacionSerializer`.
  2. Llama a `solicitar_recuperacion` (`recuperacion.py`): busca un usuario activo con ese correo y, si existe, le envía por correo un enlace de un solo uso.
  3. Responde lo mismo exista o no el correo, para que no se puedan enumerar cuentas.
- **Base de datos y otros:** lee el modelo `User`; envía un correo (`send_mail`).
- **Respuesta:** 200 con el mensaje neutro «Si el correo está registrado, recibirás un enlace…». 400 si el correo falta o está mal escrito.

<a id="ruta-post-api-auth-password-reset-confirm"></a>

#### `POST /api/auth/password-reset/confirm/`

- **La usan:** 1 controles de la web
- **Función de la capa compartida:** `restablecerContrasena()` en `shared/src/auth.ts:622`
- **Gateway:** ruta pública: no exige token. Le pone `X-Correlation-ID` y la reenvía tal cual a `auth`.
- **Vista:** `ConfirmacionRecuperacionView.post` en `services/auth/app/views.py:285`
- **Paso a paso en el servicio:**
  1. Valida token y contraseña nueva con `ConfirmacionRecuperacionSerializer`.
  2. Llama a `confirmar_recuperacion` (`recuperacion.py`): valida el token del enlace, cambia la contraseña y anota la huella del token para que no se pueda usar otra vez.
  3. Según la documentación de la vista, además revoca las sesiones anteriores y no inicia sesión sola.
- **Base de datos y otros:** actualiza el modelo `User`; crea una fila en `token_recuperacion_usado`.
- **Respuesta:** 200 «Contraseña restablecida. Inicia sesión nuevamente.». 400 token inválido o contraseña que no cumple, 410 enlace vencido o ya usado, 503 si no se pudieron revocar las sesiones.

<a id="ruta-post-api-auth-register"></a>

#### `POST /api/auth/register/`

- **La usan:** 1 controles de la web
- **Función de la capa compartida:** `register()` en `shared/src/auth.ts:163`
- **Gateway:** ruta pública: no exige token. Le pone `X-Correlation-ID` y la reenvía tal cual a `auth`.
- **Vista:** `RegisterView.post` en `services/auth/app/views.py:81`
- **Paso a paso en el servicio:**
  1. Valida con `RegisterSerializer` (correo, nombre, contraseña, aceptación de datos y, si viene, `codigo_organizacion`).
  2. `RegisterSerializer.create` (`serializers.py`): sin código crea una organización nueva y deja al usuario como titular; con código lo une a esa organización como integrante.
  3. Crea el usuario.
- **Base de datos y otros:** crea filas en `organizacion` (si es titular) y en el modelo `User`.
- **Respuesta:** 201 con el usuario creado, sin la contraseña. 400 con los errores por campo si la validación falla.

<a id="ruta-post-api-contrataciones"></a>

#### `POST /api/contrataciones/`

- **La usan:** 2 controles de la web
- **Función de la capa compartida:** `iniciarContratacion()` en `shared/src/api/planes.ts:42`
- **Gateway:** valida el token (firma, vencimiento y que la sesión siga activa); si no sirve responde 401 y no pasa. Quita el token, pone `X-Usuario-Id`, `X-Organizacion-Id`, `X-Rol`, `X-Sesion-Id` y `X-Correlation-ID`, y la reenvía a `auth`.
- **Vista:** `ContratacionesView.post` en `services/auth/app/contrataciones.py:78`
- **Paso a paso en el servicio:**
  1. Valida el cuerpo (`plan_codigo` y `clave_idempotencia`).
  2. Solo un titular puede contratar: si no lo es, 403.
  3. Bloquea la organización. Si ya existe una contratación con esa clave, devuelve la misma (o 409 si la clave se reusó con otro plan). Si ya hay una pendiente para ese plan, 409.
  4. Busca el plan activo y crea la contratación con su precio y moneda.
- **Base de datos y otros:** lee `plan` y `organizacion`; crea una fila en `contratacion`.
- **Respuesta:** 201 con la contratación (incluye la dirección de pago), o 200 si era una repetición. 403, 409 o 503 según el caso.

<a id="ruta-get-api-contrataciones-id"></a>

#### `GET /api/contrataciones/{id}/`

- **La usan:** 5 controles de la web
- **Función de la capa compartida:** `getContratacion()` en `shared/src/api/planes.ts:46`
- **Gateway:** valida el token (firma, vencimiento y que la sesión siga activa); si no sirve responde 401 y no pasa. Quita el token, pone `X-Usuario-Id`, `X-Organizacion-Id`, `X-Rol`, `X-Sesion-Id` y `X-Correlation-ID`, y la reenvía a `auth`.
- **Vista:** `ContratacionDetalleView.get` en `services/auth/app/contrataciones.py:106`
- **Paso a paso en el servicio:**
  1. Toma el usuario de las cabeceras.
  2. Busca la contratación por id dentro de su organización.
- **Base de datos y otros:** lee `contratacion`.
- **Respuesta:** 200 con la contratación y su estado. 404 si no existe o es de otra organización.

<a id="ruta-post-api-contrataciones-id-cancelar"></a>

#### `POST /api/contrataciones/{id}/cancelar/`

- **La usan:** 2 controles de la web
- **Función de la capa compartida:** `cancelarContratacion()` en `shared/src/api/planes.ts:48`
- **Gateway:** valida el token (firma, vencimiento y que la sesión siga activa); si no sirve responde 401 y no pasa. Quita el token, pone `X-Usuario-Id`, `X-Organizacion-Id`, `X-Rol`, `X-Sesion-Id` y `X-Correlation-ID`, y la reenvía a `auth`.
- **Vista:** `CancelarContratacionView.post` en `services/auth/app/contrataciones.py:118`
- **Paso a paso en el servicio:**
  1. Solo el titular puede cancelar: si no lo es, 403.
  2. Busca la contratación dentro de su organización y la pasa a `cancelada` (`transicionar`).
- **Base de datos y otros:** actualiza `contratacion`.
- **Respuesta:** 200 con la contratación cancelada. 400 si la transición no corresponde, 404 si no existe.

<a id="ruta-get-api-planes"></a>

#### `GET /api/planes/`

- **La usan:** 0 controles de la web (solo cargas automáticas, sin botón)
- **Función de la capa compartida:** `getPlanes()` en `shared/src/api/planes.ts:25`
- **Gateway:** valida el token (firma, vencimiento y que la sesión siga activa); si no sirve responde 401 y no pasa. Quita el token, pone `X-Usuario-Id`, `X-Organizacion-Id`, `X-Rol`, `X-Sesion-Id` y `X-Correlation-ID`, y la reenvía a `auth`.
- **Vista:** `PlanesView.get` en `services/auth/app/permisos_plan.py:49`
- **Paso a paso en el servicio:**
  1. Comprueba el usuario de las cabeceras.
  2. Lee los planes activos, ordenados por precio.
- **Base de datos y otros:** lee `plan`.
- **Respuesta:** 200 con la lista de planes y sus funciones.

<a id="ruta-delete-api-usuarios-me"></a>

#### `DELETE /api/usuarios/me/`

- **La usan:** 2 controles de la web
- **Función de la capa compartida:** `eliminarCuenta()` en `shared/src/api/eliminarCuenta.ts:42`
- **Gateway:** valida el token (firma, vencimiento y que la sesión siga activa); si no sirve responde 401 y no pasa. Quita el token, pone `X-Usuario-Id`, `X-Organizacion-Id`, `X-Rol`, `X-Sesion-Id` y `X-Correlation-ID`, y la reenvía a `auth`.
- **Vista:** `EliminarCuentaMixin.delete` en `services/auth/app/eliminacion.py:91`
- **Paso a paso en el servicio:**
  1. Valida el cuerpo (`password` y, si corresponde, `confirmacion_organizacion`).
  2. Si la eliminación no está configurada en el servicio responde 503 `eliminacion_no_configurada` y no borra nada.
  3. Dentro de una transacción bloquea la organización y sus usuarios y comprueba la contraseña (403 si no es).
  4. Si quien se va es el último titular y no mandó `ELIMINAR`, responde 409 `confirmacion_organizacion_requerida`.
  5. Borra las sesiones de Redis de los afectados, deja anotada la limpieza pendiente en los otros servicios, conserva los consentimientos de forma disociada y borra los usuarios (toda la organización si era el último titular).
- **Base de datos y otros:** borra en el modelo `User`; crea filas en `eliminacion_organizacion` o `eliminacion_usuario` y en `consentimiento_disociado`; borra claves en Redis.
- **Respuesta:** 204 sin cuerpo; o 202 con `operacion_id` y `estado: pendiente` cuando se elimina la organización completa. 503 si no se pudieron revocar las sesiones.

<a id="ruta-get-api-usuarios-me"></a>

#### `GET /api/usuarios/me/`

- **La usan:** 4 controles de la web
- **Función de la capa compartida:** `getUsuarioActual()` en `shared/src/api/usuarios.ts:27`
- **Gateway:** valida el token (firma, vencimiento y que la sesión siga activa); si no sirve responde 401 y no pasa. Quita el token, pone `X-Usuario-Id`, `X-Organizacion-Id`, `X-Rol`, `X-Sesion-Id` y `X-Correlation-ID`, y la reenvía a `auth`.
- **Vista:** `UsuarioActualView.get` en `services/auth/app/views.py:331`
- **Paso a paso en el servicio:**
  1. `usuario_del_contexto` (`contexto.py`) lee `X-Usuario-Id`, busca al usuario activo y compara `X-Organizacion-Id` con la organización que tiene hoy.
  2. Si la organización de la sesión ya no calza responde 403; si el usuario no existe o está inactivo, 404.
- **Base de datos y otros:** lee el modelo `User`.
- **Respuesta:** 200 con el usuario actual (`UsuarioActualSerializer`) y `Cache-Control: no-store`.

<a id="ruta-patch-api-usuarios-me"></a>

#### `PATCH /api/usuarios/me/`

- **La usan:** 1 controles de la web
- **Función de la capa compartida:** `actualizarNombre()` en `shared/src/api/usuarios.ts:40`
- **Gateway:** valida el token (firma, vencimiento y que la sesión siga activa); si no sirve responde 401 y no pasa. Quita el token, pone `X-Usuario-Id`, `X-Organizacion-Id`, `X-Rol`, `X-Sesion-Id` y `X-Correlation-ID`, y la reenvía a `auth`.
- **Vista:** `UsuarioActualView.patch` en `services/auth/app/views.py:341`
- **Paso a paso en el servicio:**
  1. Valida el nombre con `CambioPerfilSerializer`.
  2. Dentro de una transacción bloquea al usuario de las cabeceras y guarda solo el campo `nombre`.
- **Base de datos y otros:** actualiza el modelo `User`.
- **Respuesta:** 200 con el usuario actualizado. 400 si el nombre no es válido.

<a id="ruta-get-api-usuarios-me-historial-accesos"></a>

#### `GET /api/usuarios/me/historial-accesos/`

- **La usan:** 2 controles de la web
- **Función de la capa compartida:** `obtenerHistorialAccesos()` en `shared/src/api/historialAccesos.ts:39`
- **Gateway:** valida el token (firma, vencimiento y que la sesión siga activa); si no sirve responde 401 y no pasa. Quita el token, pone `X-Usuario-Id`, `X-Organizacion-Id`, `X-Rol`, `X-Sesion-Id` y `X-Correlation-ID`, y la reenvía a `auth`.
- **Vista:** `HistorialAccesosView.get` en `services/auth/app/historial_accesos.py:76`
- **Paso a paso en el servicio:**
  1. Toma el usuario de las cabeceras y valida `limit` y `offset`.
  2. Lee las sesiones de ese usuario, de la más reciente a la más antigua, pidiendo una de más para saber si hay otra página.
- **Base de datos y otros:** lee `sesion`.
- **Respuesta:** 200 con `resultados` (fecha de inicio y método) y `siguiente_offset` (o `null` si no hay más). 400 si la paginación es inválida.

<a id="ruta-get-api-usuarios-me-permisos"></a>

#### `GET /api/usuarios/me/permisos/`

- **La usan:** 9 controles de la web
- **Función de la capa compartida:** `getPermisosPlan()` en `shared/src/api/planes.ts:24`
- **Gateway:** valida el token (firma, vencimiento y que la sesión siga activa); si no sirve responde 401 y no pasa. Quita el token, pone `X-Usuario-Id`, `X-Organizacion-Id`, `X-Rol`, `X-Sesion-Id` y `X-Correlation-ID`, y la reenvía a `auth`.
- **Vista:** `PermisosPlanView.get` en `services/auth/app/permisos_plan.py:40`
- **Paso a paso en el servicio:**
  1. Toma el usuario de las cabeceras (`usuario_del_contexto`).
  2. `permisos_vigentes` busca el plan vigente de su organización y arma las funciones que ese plan habilita.
- **Base de datos y otros:** lee el modelo `User` y el plan vigente de la organización.
- **Respuesta:** 200 con `plan` (`free` o `premium`) y `features`, con `Cache-Control: no-store`.

### Servicio `connectors`

<a id="ruta-get-api-candidatos"></a>

#### `GET /api/candidatos/`

- **La usan:** 5 controles de la web
- **Función de la capa compartida:** `getCandidatos()` en `shared/src/api/candidatos.ts:75`
- **Gateway:** valida el token (firma, vencimiento y que la sesión siga activa); si no sirve responde 401 y no pasa. Quita el token, pone `X-Usuario-Id`, `X-Organizacion-Id`, `X-Rol`, `X-Sesion-Id` y `X-Correlation-ID`, y la reenvía a `connectors`.
- **Vista:** `CobroCandidatoViewSet.get_queryset` en `services/connectors/connectors/views.py:732`
- **Paso a paso en el servicio:**
  1. Es el listado estándar del `CobroCandidatoViewSet`.
  2. Filtra por la organización de la cabecera.
  3. Aplica los filtros `importacion` (valida que sea un UUID), `origen` y `estado`.
- **Base de datos y otros:** lee `cobro_candidato`.
- **Respuesta:** 200 con la página de cobros encontrados. 400 si un filtro no es válido.

<a id="ruta-post-api-candidatos-id-confirmar"></a>

#### `POST /api/candidatos/{id}/confirmar/`

- **La usan:** 1 controles de la web
- **Función de la capa compartida:** `confirmarCandidato()` en `shared/src/api/candidatos.ts:118`
- **Gateway:** valida el token (firma, vencimiento y que la sesión siga activa); si no sirve responde 401 y no pasa. Quita el token, pone `X-Usuario-Id`, `X-Organizacion-Id`, `X-Rol`, `X-Sesion-Id` y `X-Correlation-ID`, y la reenvía a `connectors`.
- **Vista:** `CobroCandidatoViewSet.confirmar` en `services/connectors/connectors/views.py:817`
- **Paso a paso en el servicio:**
  1. Busca el candidato dentro de la organización.
  2. `confirmacion.confirmar` (`confirmacion.py`) revisa que se pueda confirmar: no estar rechazado, tener el servicio reconocido, tener una regla para su tipo y que el monto no supere el máximo que se puede registrar como cobro.
  3. En una sola transacción deja el candidato como confirmado y guarda la orden de crear la suscripción (y el cobro, si corresponde) en la bandeja de salida.
  4. La suscripción no queda creada al responder. Después, `publicacion.py` (tarea periódica del worker) envía la orden por RabbitMQ; el servicio de suscripciones la aplica con su consumidor (`app/candidatos.py`) y contesta `candidato.aplicado`, que `resultados.py` recoge para dejar el candidato como aplicado o fallido.
  5. Repetir la confirmación devuelve lo mismo y no agrega otra orden.
- **Base de datos y otros:** actualiza `cobro_candidato`; crea una fila en `connectors_event_outbox`. Más tarde, por RabbitMQ, el servicio de suscripciones crea la suscripción y el cobro.
- **Respuesta:** 200 con el candidato en `confirmado` y `aplicacion: por_enviar`. 409 con `candidato_rechazado`, `servicio_sin_resolver`, `tipo_sin_regla` o `importe_fuera_de_rango`.

<a id="ruta-post-api-candidatos-id-rechazar"></a>

#### `POST /api/candidatos/{id}/rechazar/`

- **La usan:** 1 controles de la web
- **Función de la capa compartida:** `rechazarCandidato()` en `shared/src/api/candidatos.ts:127`
- **Gateway:** valida el token (firma, vencimiento y que la sesión siga activa); si no sirve responde 401 y no pasa. Quita el token, pone `X-Usuario-Id`, `X-Organizacion-Id`, `X-Rol`, `X-Sesion-Id` y `X-Correlation-ID`, y la reenvía a `connectors`.
- **Vista:** `CobroCandidatoViewSet.rechazar` en `services/connectors/connectors/views.py:774`
- **Paso a paso en el servicio:**
  1. Busca el candidato dentro de la organización.
  2. `candidato.rechazar` lo deja como rechazado y guarda quién lo decidió.
  3. No crea ni toca suscripciones ni cobros, y no publica eventos. Repetirlo devuelve lo mismo.
- **Base de datos y otros:** actualiza `cobro_candidato`.
- **Respuesta:** 200 con el candidato en `rechazado`. 409 `candidato_ya_confirmado` si ya se había confirmado.

<a id="ruta-get-api-conectores"></a>

#### `GET /api/conectores/`

- **La usan:** 2 controles de la web
- **Función de la capa compartida:** `getCuentasConectadas()` en `shared/src/api/cuentas.ts:15`
- **Gateway:** valida el token (firma, vencimiento y que la sesión siga activa); si no sirve responde 401 y no pasa. Quita el token, pone `X-Usuario-Id`, `X-Organizacion-Id`, `X-Rol`, `X-Sesion-Id` y `X-Correlation-ID`, y la reenvía a `connectors`.
- **Vista:** `CuentaConectadaViewSet.get_queryset` en `services/connectors/connectors/views.py:116`
- **Paso a paso en el servicio:**
  1. Es el listado estándar del `CuentaConectadaViewSet`.
  2. Filtra por la organización de la cabecera (403 si falta).
  3. Aplica los filtros opcionales `estado`, `proveedor` y `necesita_reautorizacion`.
- **Base de datos y otros:** lee `cuenta_conectada`.
- **Respuesta:** 200 con la página de cuentas conectadas. 400 si un filtro no es válido.

<a id="ruta-post-api-conectores-autorizaciones"></a>

#### `POST /api/conectores/autorizaciones/`

- **La usan:** 2 controles de la web
- **Función de la capa compartida:** `iniciarAutorizacionCorreo()` en `shared/src/api/cuentas.ts:42`
- **Gateway:** valida el token (firma, vencimiento y que la sesión siga activa); si no sirve responde 401 y no pasa. Quita el token, pone `X-Usuario-Id`, `X-Organizacion-Id`, `X-Rol`, `X-Sesion-Id` y `X-Correlation-ID`, y la reenvía a `connectors`.
- **Vista:** `IniciarAutorizacionView.post` en `services/connectors/connectors/views.py:255`
- **Paso a paso en el servicio:**
  1. Toma organización y usuario de las cabeceras y valida `proveedor` y `retorno`.
  2. Si el servicio no tiene `OAUTH_REDIRECT_URI` responde 400.
  3. Guarda el flujo como autorización pendiente (vence sola a los 10 minutos) y arma la dirección de autorización del proveedor con el estado y el desafío PKCE.
  4. No contacta al proveedor ni crea ninguna cuenta conectada todavía.
- **Base de datos y otros:** crea una fila en `autorizacion_pendiente`.
- **Respuesta:** 200 con `url_autorizacion`, `estado_oauth` y `expira_en`.

<a id="ruta-post-api-conectores-autorizaciones-callback"></a>

#### `POST /api/conectores/autorizaciones/callback/`

- **La usan:** 0 controles de la web (solo cargas automáticas, sin botón)
- **Función de la capa compartida:** `procesarCallbackOAuth()` en `shared/src/api/cuentas.ts:90`
- **Gateway:** valida el token (firma, vencimiento y que la sesión siga activa); si no sirve responde 401 y no pasa. Quita el token, pone `X-Usuario-Id`, `X-Organizacion-Id`, `X-Rol`, `X-Sesion-Id` y `X-Correlation-ID`, y la reenvía a `connectors`.
- **Vista:** `CallbackAutorizacionView.post` en `services/connectors/connectors/views.py:336`
- **Paso a paso en el servicio:**
  1. Valida `estado_oauth` y `codigo` (o `error`).
  2. Busca la autorización pendiente y exige que la cierre la misma organización, el mismo usuario y la misma sesión que la abrió (403 si no).
  3. Comprueba que siga vigente y la marca como usada antes de hablar con el proveedor (un solo uso).
  4. Si la persona canceló, responde `resultado: cancelada` y no crea nada.
  5. Canjea el código con el proveedor, obtiene el correo autorizado y crea o actualiza la cuenta conectada con sus tokens.
- **Base de datos y otros:** lee y actualiza `autorizacion_pendiente`; crea o actualiza `cuenta_conectada`; llama al proveedor de correo.
- **Respuesta:** 200 con la cuenta conectada, o con `resultado: cancelada`. 400 si el flujo no es válido, venció o el proveedor no entregó algo útil.

<a id="ruta-delete-api-conectores-id"></a>

#### `DELETE /api/conectores/{id}/`

- **La usan:** 1 controles de la web
- **Función de la capa compartida:** `desconectarCuenta()` en `shared/src/api/cuentas.ts:54`
- **Gateway:** valida el token (firma, vencimiento y que la sesión siga activa); si no sirve responde 401 y no pasa. Quita el token, pone `X-Usuario-Id`, `X-Organizacion-Id`, `X-Rol`, `X-Sesion-Id` y `X-Correlation-ID`, y la reenvía a `connectors`.
- **Vista:** `CuentaConectadaViewSet.destroy` en `services/connectors/connectors/views.py:170`
- **Paso a paso en el servicio:**
  1. Busca la cuenta dentro de la organización (una de otra organización da 404).
  2. `revocar_y_desconectar` (`revocacion.py`): pide la revocación al proveedor y deja la cuenta como desconectada. Los tokens se borran solo si el proveedor confirmó la revocación; si no, se conservan cifrados para reintentar.
  3. Si quedó desconectada, cancela la lectura de correo en curso (`cancelar_lectura`).
  4. No borra la fila: los cobros ya importados siguen apuntando a esa cuenta.
- **Base de datos y otros:** actualiza `cuenta_conectada`; llama al proveedor de correo (Gmail u Outlook).
- **Respuesta:** 200 con la cuenta en su estado nuevo (no 204, para que la web no tenga que pedir la lista otra vez).

<a id="ruta-get-api-importaciones"></a>

#### `GET /api/importaciones/`

- **La usan:** 4 controles de la web
- **Función de la capa compartida:** `getMisImportaciones()` en `shared/src/api/importaciones.ts:47`; `getLecturasDeCorreo()` en `shared/src/api/importaciones.ts:56`
- **Gateway:** valida el token (firma, vencimiento y que la sesión siga activa); si no sirve responde 401 y no pasa. Quita el token, pone `X-Usuario-Id`, `X-Organizacion-Id`, `X-Rol`, `X-Sesion-Id` y `X-Correlation-ID`, y la reenvía a `connectors`.
- **Vista:** `ImportacionViewSet.get_queryset` en `services/connectors/connectors/views.py:474`
- **Paso a paso en el servicio:**
  1. Es el listado estándar del `ImportacionViewSet`.
  2. Filtra por la organización de la cabecera.
  3. Aplica los filtros `estado`, `origen` y `mias` (con `mias=true`, solo las que pidió quien consulta).
- **Base de datos y otros:** lee `importacion`.
- **Respuesta:** 200 con la página de importaciones. 400 si un filtro no es válido.

<a id="ruta-post-api-importaciones-archivos"></a>

#### `POST /api/importaciones/archivos/`

- **La usan:** 1 controles de la web
- **Función de la capa compartida:** `subirArchivoImportacion()` en `shared/src/api/importaciones.ts:66`
- **Gateway:** valida el token (firma, vencimiento y que la sesión siga activa); si no sirve responde 401 y no pasa. Quita el token, pone `X-Usuario-Id`, `X-Organizacion-Id`, `X-Rol`, `X-Sesion-Id` y `X-Correlation-ID`, y la reenvía a `connectors`. En esta ruta mira primero `Content-Length`: si supera el máximo responde 413 `archivo_excedido` sin leer el archivo.
- **Vista:** `SubirArchivoView.post` en `services/connectors/connectors/views.py:577`
- **Paso a paso en el servicio:**
  1. Exige organización y usuario en las cabeceras y que venga el campo `archivo` (400 `falta_archivo` si no).
  2. Valida el archivo antes de guardar nada: extensión, tamaño y contenido real (`archivos.validar`). Responde 400 con un `codigo`, o 413 si excede el máximo.
  3. En una transacción toma un bloqueo por organización y cuenta las subidas del día; si se agotó la cuota responde 429 `cuota_excedida`.
  4. Crea la importación en estado pendiente y guarda el archivo con su fecha de vencimiento.
  5. Después de confirmar la transacción, encola la tarea `procesar_importacion` para el worker de Celery. No crea ni toca suscripciones.
- **Base de datos y otros:** crea filas en `importacion` y en `archivo_importacion`; encola una tarea de Celery.
- **Respuesta:** 201 con la importación en `pendiente`; su id es lo que la web sigue consultando.

<a id="ruta-get-api-importaciones-id"></a>

#### `GET /api/importaciones/{id}/`

- **La usan:** 3 controles de la web
- **Función de la capa compartida:** `getImportacion()` en `shared/src/api/importaciones.ts:42`
- **Gateway:** valida el token (firma, vencimiento y que la sesión siga activa); si no sirve responde 401 y no pasa. Quita el token, pone `X-Usuario-Id`, `X-Organizacion-Id`, `X-Rol`, `X-Sesion-Id` y `X-Correlation-ID`, y la reenvía a `connectors`.
- **Vista:** `ImportacionViewSet.get_queryset` en `services/connectors/connectors/views.py:474`
- **Paso a paso en el servicio:**
  1. Es el detalle estándar del `ImportacionViewSet`; la web lo consulta cada pocos segundos para seguir el avance.
  2. Busca la importación dentro de la organización.
- **Base de datos y otros:** lee `importacion`.
- **Respuesta:** 200 con la importación, su estado, sus contadores y sus errores. 404 si no existe o es de otra organización.

### Servicio `notifications`

<a id="ruta-get-api-alertas"></a>

#### `GET /api/alertas/`

- **La usan:** 7 controles de la web
- **Función de la capa compartida:** `getAlertas()` en `shared/src/api/alertas.ts:55`
- **Gateway:** valida el token (firma, vencimiento y que la sesión siga activa); si no sirve responde 401 y no pasa. Quita el token, pone `X-Usuario-Id`, `X-Organizacion-Id`, `X-Rol`, `X-Sesion-Id` y `X-Correlation-ID`, y la reenvía a `notifications`.
- **Vista:** `AlertaViewSet.get_queryset` en `services/notifications/notifications/views.py:80`
- **Paso a paso en el servicio:**
  1. Es el listado estándar del `AlertaViewSet`.
  2. Filtra por la organización de la cabecera y deja fuera las alertas invalidadas.
  3. Aplica los filtros `lectura`, `tipo` y `suscripcion_id`.
- **Base de datos y otros:** lee `alerta`.
- **Respuesta:** 200 con la página de alertas. 400 si un filtro no es válido.

<a id="ruta-get-api-alertas-contador"></a>

#### `GET /api/alertas/contador/`

- **La usan:** 8 controles de la web
- **Función de la capa compartida:** `getContadorAlertas()` en `shared/src/api/alertas.ts:62`
- **Gateway:** valida el token (firma, vencimiento y que la sesión siga activa); si no sirve responde 401 y no pasa. Quita el token, pone `X-Usuario-Id`, `X-Organizacion-Id`, `X-Rol`, `X-Sesion-Id` y `X-Correlation-ID`, y la reenvía a `notifications`.
- **Vista:** `AlertaViewSet.contador` en `services/notifications/notifications/views.py:140`
- **Paso a paso en el servicio:**
  1. Exige la organización de la cabecera (403 si falta).
  2. Cuenta las alertas pendientes y el total, sin las invalidadas.
- **Base de datos y otros:** lee `alerta`.
- **Respuesta:** 200 con `pendientes` y `total`; es lo que muestra la campana.

<a id="ruta-post-api-alertas-leer-todas"></a>

#### `POST /api/alertas/leer-todas/`

- **La usan:** 1 controles de la web
- **Función de la capa compartida:** `marcarTodasLasAlertasLeidas()` en `shared/src/api/alertas.ts:75`
- **Gateway:** valida el token (firma, vencimiento y que la sesión siga activa); si no sirve responde 401 y no pasa. Quita el token, pone `X-Usuario-Id`, `X-Organizacion-Id`, `X-Rol`, `X-Sesion-Id` y `X-Correlation-ID`, y la reenvía a `notifications`.
- **Vista:** `AlertaViewSet.leer_todas` en `services/notifications/notifications/views.py:166`
- **Paso a paso en el servicio:**
  1. Toma las alertas pendientes de la organización.
  2. Las recorre una por una con `marcar_leida`, para que cada una quede con su fecha de lectura.
- **Base de datos y otros:** actualiza `alerta`.
- **Respuesta:** 200 con `leidas`: cuántas cambiaron.

<a id="ruta-post-api-alertas-id-leer"></a>

#### `POST /api/alertas/{id}/leer/`

- **La usan:** 1 controles de la web
- **Función de la capa compartida:** `marcarAlertaLeida()` en `shared/src/api/alertas.ts:70`
- **Gateway:** valida el token (firma, vencimiento y que la sesión siga activa); si no sirve responde 401 y no pasa. Quita el token, pone `X-Usuario-Id`, `X-Organizacion-Id`, `X-Rol`, `X-Sesion-Id` y `X-Correlation-ID`, y la reenvía a `notifications`.
- **Vista:** `AlertaViewSet.leer` en `services/notifications/notifications/views.py:153`
- **Paso a paso en el servicio:**
  1. Busca la alerta dentro de la organización.
  2. `marcar_leida` la deja como leída con su fecha.
- **Base de datos y otros:** actualiza `alerta`.
- **Respuesta:** 200 con la alerta ya leída. 404 si no existe o es de otra organización.

<a id="ruta-get-api-preferencias-alertas"></a>

#### `GET /api/preferencias-alertas/`

- **La usan:** 1 controles de la web
- **Función de la capa compartida:** `getPreferenciasAlertas()` en `shared/src/api/preferencias.ts:45`
- **Gateway:** valida el token (firma, vencimiento y que la sesión siga activa); si no sirve responde 401 y no pasa. Quita el token, pone `X-Usuario-Id`, `X-Organizacion-Id`, `X-Rol`, `X-Sesion-Id` y `X-Correlation-ID`, y la reenvía a `notifications`.
- **Vista:** `PreferenciasNotificacionView.get` en `services/notifications/notifications/views.py:233`
- **Paso a paso en el servicio:**
  1. Exige organización y usuario en las cabeceras (403 si falta alguno).
  2. Busca las preferencias de esa persona; si es la primera vez, crea la fila con los valores por omisión.
- **Base de datos y otros:** lee o crea una fila en `preferencia_notificacion`; consulta `usuario_eliminado`.
- **Respuesta:** 200 con las preferencias propias.

<a id="ruta-patch-api-preferencias-alertas"></a>

#### `PATCH /api/preferencias-alertas/`

- **La usan:** 1 controles de la web
- **Función de la capa compartida:** `guardarPreferenciasAlertas()` en `shared/src/api/preferencias.ts:54`
- **Gateway:** valida el token (firma, vencimiento y que la sesión siga activa); si no sirve responde 401 y no pasa. Quita el token, pone `X-Usuario-Id`, `X-Organizacion-Id`, `X-Rol`, `X-Sesion-Id` y `X-Correlation-ID`, y la reenvía a `notifications`.
- **Vista:** `PreferenciasNotificacionView.patch` en `services/notifications/notifications/views.py:237`
- **Paso a paso en el servicio:**
  1. Toma las preferencias de la persona (igual que el GET).
  2. Valida solo los campos enviados; un cuerpo inválido responde 400 sin tocar lo guardado.
  3. Guarda los cambios en una transacción.
- **Base de datos y otros:** actualiza `preferencia_notificacion`.
- **Respuesta:** 200 con las preferencias actualizadas. 400 con los errores.

### Servicio `subscriptions`

<a id="ruta-get-api-catalogos-suscripciones"></a>

#### `GET /api/catalogos/suscripciones/`

- **La usan:** 7 controles de la web
- **Función de la capa compartida:** `getCatalogosSuscripciones()` en `shared/src/api/catalogos.ts:19`
- **Gateway:** valida el token (firma, vencimiento y que la sesión siga activa); si no sirve responde 401 y no pasa. Quita el token, pone `X-Usuario-Id`, `X-Organizacion-Id`, `X-Rol`, `X-Sesion-Id` y `X-Correlation-ID`, y la reenvía a `subscriptions`.
- **Vista:** `CatalogosSuscripcionesView.get` en `services/subscriptions/app/catalogos_api.py:29`
- **Paso a paso en el servicio:**
  1. Lee las monedas y las categorías del catálogo.
  2. Agrega las frecuencias posibles y los valores predeterminados (CLP, «otro» y mensual, si están activos).
- **Base de datos y otros:** lee `moneda` y `categoria_suscripcion`.
- **Respuesta:** 200 con `monedas`, `categorias`, `frecuencias` y `predeterminados`.

<a id="ruta-get-api-suscripciones"></a>

#### `GET /api/suscripciones/`

- **La usan:** 14 controles de la web
- **Función de la capa compartida:** `getSuscripciones()` en `shared/src/api/suscripciones.ts:124`; `getSuscripcionesPaginadas()` en `shared/src/api/suscripciones.ts:165`
- **Gateway:** valida el token (firma, vencimiento y que la sesión siga activa); si no sirve responde 401 y no pasa. Quita el token, pone `X-Usuario-Id`, `X-Organizacion-Id`, `X-Rol`, `X-Sesion-Id` y `X-Correlation-ID`, y la reenvía a `subscriptions`.
- **Vista:** `SubscriptionViewSet.get_queryset` en `services/subscriptions/app/views.py:449`
- **Paso a paso en el servicio:**
  1. Es el listado estándar del `SubscriptionViewSet`; lo que se devuelve lo decide `get_queryset`.
  2. Filtra por la organización de `X-Organizacion-Id` (sin esa cabecera responde 403) y solo las que tienen `activo=True`.
  3. Aplica los filtros de la consulta: `estado`, `fecha_cobro`, `nombre` y `orden` (solo nombre, monto o fecha de próximo cobro).
  4. Devuelve una página; el cliente va pidiendo `page=N` hasta juntarlas todas.
- **Base de datos y otros:** lee `subscription`.
- **Respuesta:** 200 con la página de suscripciones. 400 si un filtro o el orden no son válidos.

<a id="ruta-post-api-suscripciones"></a>

#### `POST /api/suscripciones/`

- **La usan:** 1 controles de la web
- **Función de la capa compartida:** `crearSuscripcion()` en `shared/src/api/suscripciones.ts:200`
- **Gateway:** valida el token (firma, vencimiento y que la sesión siga activa); si no sirve responde 401 y no pasa. Quita el token, pone `X-Usuario-Id`, `X-Organizacion-Id`, `X-Rol`, `X-Sesion-Id` y `X-Correlation-ID`, y la reenvía a `subscriptions`.
- **Vista:** `SubscriptionViewSet.perform_create` en `services/subscriptions/app/views.py:526`
- **Paso a paso en el servicio:**
  1. Valida el cuerpo con `SubscriptionSerializer`.
  2. `perform_create`, en una sola transacción: guarda la suscripción con la organización de la cabecera y anota el evento «suscripción creada» (`registrar_creada`) para que se publique a los demás servicios.
  3. `al_crear_suscripcion` decide cómo se despacha ese evento.
- **Base de datos y otros:** crea filas en `subscription` y en `subscription_event_outbox`.
- **Respuesta:** 201 con la suscripción creada. 400 con los errores por campo.

<a id="ruta-get-api-suscripciones-calendario-cobros"></a>

#### `GET /api/suscripciones/calendario-cobros/`

- **La usan:** 12 controles de la web
- **Función de la capa compartida:** `getCobrosDelMes()` en `shared/src/api/calendario.ts:26`
- **Gateway:** valida el token (firma, vencimiento y que la sesión siga activa); si no sirve responde 401 y no pasa. Quita el token, pone `X-Usuario-Id`, `X-Organizacion-Id`, `X-Rol`, `X-Sesion-Id` y `X-Correlation-ID`, y la reenvía a `subscriptions`.
- **Vista:** `SubscriptionViewSet.calendario_cobros` en `services/subscriptions/app/views.py:599`
- **Paso a paso en el servicio:**
  1. Valida que `mes` venga como `YYYY-MM` (400 si no).
  2. Lee los cobros confirmados de ese mes de la organización.
  3. Agrega los cobros proyectados de las suscripciones activas no canceladas, solo de hoy en adelante y solo si esa suscripción no tiene ya un cobro confirmado ese mes.
  4. Ordena por fecha y nombre del servicio.
- **Base de datos y otros:** lee `cobro` y `subscription`.
- **Respuesta:** 200 con la lista de cobros; cada uno dice si es `confirmado` o `proyectado`.

<a id="ruta-get-api-suscripciones-exportar-csv"></a>

#### `GET /api/suscripciones/exportar-csv/`

- **La usan:** 1 controles de la web
- **Función de la capa compartida:** `exportarCobrosCsv()` en `shared/src/api/informes.ts:54`
- **Gateway:** valida el token (firma, vencimiento y que la sesión siga activa); si no sirve responde 401 y no pasa. Quita el token, pone `X-Usuario-Id`, `X-Organizacion-Id`, `X-Rol`, `X-Sesion-Id` y `X-Correlation-ID`, y la reenvía a `subscriptions`.
- **Vista:** `SubscriptionViewSet.exportar_csv` en `services/subscriptions/app/views.py:1394`
- **Paso a paso en el servicio:**
  1. `_resolver_filtros_exportacion` valida el rango (`desde`, `hasta`) y los filtros de moneda y origen.
  2. `_respuesta_csv_cobros` arma el archivo con los cobros de la organización en ese rango (`construir_csv_cobros`).
- **Base de datos y otros:** lee `cobro`.
- **Respuesta:** 200 con un archivo `text/csv` adjunto llamado `cobros_<desde>_<hasta>.csv`. 400 si el rango o los filtros no son válidos.

<a id="ruta-get-api-suscripciones-presupuesto"></a>

#### `GET /api/suscripciones/presupuesto/`

- **La usan:** 6 controles de la web
- **Función de la capa compartida:** `getComparacionDePresupuesto()` en `shared/src/api/presupuesto.ts:69`
- **Gateway:** valida el token (firma, vencimiento y que la sesión siga activa); si no sirve responde 401 y no pasa. Quita el token, pone `X-Usuario-Id`, `X-Organizacion-Id`, `X-Rol`, `X-Sesion-Id` y `X-Correlation-ID`, y la reenvía a `subscriptions`.
- **Vista:** `SubscriptionViewSet.presupuesto` en `services/subscriptions/app/views.py:841`
- **Paso a paso en el servicio:**
  1. Valida que la moneda exista en el catálogo (400 si no) y resuelve el mes pedido.
  2. Lee el presupuesto guardado para esa organización, mes y moneda.
  3. Suma los cobros reales del mes y calcula lo proyectado de las suscripciones activas que todavía no tienen cobro ese mes.
  4. Compara: diferencia, porcentaje consumido y si se superó.
- **Base de datos y otros:** lee `presupuesto`, `cobro`, `subscription` y `moneda`.
- **Respuesta:** 200 con presupuesto, gasto real, gasto proyectado, total esperado, diferencia, porcentaje y `alerta_superado`.

<a id="ruta-post-api-suscripciones-presupuesto"></a>

#### `POST /api/suscripciones/presupuesto/`

- **La usan:** 1 controles de la web
- **Función de la capa compartida:** `guardarPresupuesto()` en `shared/src/api/presupuesto.ts:84`
- **Gateway:** valida el token (firma, vencimiento y que la sesión siga activa); si no sirve responde 401 y no pasa. Quita el token, pone `X-Usuario-Id`, `X-Organizacion-Id`, `X-Rol`, `X-Sesion-Id` y `X-Correlation-ID`, y la reenvía a `subscriptions`.
- **Vista:** `SubscriptionViewSet.presupuesto` en `services/subscriptions/app/views.py:841`
- **Paso a paso en el servicio:**
  1. Exige `X-Organizacion-Id` (403 si falta).
  2. Valida `mes`, `moneda` y `monto` con `PresupuestoSerializer`.
  3. Crea o reemplaza el presupuesto de esa organización para ese mes y moneda (`update_or_create`).
- **Base de datos y otros:** crea o actualiza una fila en `presupuesto`.
- **Respuesta:** 200 con el presupuesto guardado. 400 con los errores por campo.

<a id="ruta-get-api-suscripciones-resumen"></a>

#### `GET /api/suscripciones/resumen/`

- **La usan:** 10 controles de la web
- **Función de la capa compartida:** `getResumenDelMes()` en `shared/src/api/informes.ts:27`; `getResumenDelPeriodo()` en `shared/src/api/resumenPanel.ts:94`
- **Gateway:** valida el token (firma, vencimiento y que la sesión siga activa); si no sirve responde 401 y no pasa. Quita el token, pone `X-Usuario-Id`, `X-Organizacion-Id`, `X-Rol`, `X-Sesion-Id` y `X-Correlation-ID`, y la reenvía a `subscriptions`.
- **Vista:** `SubscriptionViewSet.resumen` en `services/subscriptions/app/views.py:985`
- **Paso a paso en el servicio:**
  1. Valida que la moneda exista en el catálogo (400 si no) y resuelve el mes pedido.
  2. Suma los cobros reales del mes y calcula lo proyectado de las suscripciones activas sin cobro ese mes.
  3. Cuenta cuántas suscripciones hay en cada estado.
- **Base de datos y otros:** lee `cobro`, `subscription` y `moneda`.
- **Respuesta:** 200 con periodo, moneda, gasto real, gasto proyectado, total estimado y el conteo por estado.

<a id="ruta-delete-api-suscripciones-id"></a>

#### `DELETE /api/suscripciones/{id}/`

- **La usan:** 1 controles de la web
- **Función de la capa compartida:** `eliminarSuscripcion()` en `shared/src/api/suscripciones.ts:241`
- **Gateway:** valida el token (firma, vencimiento y que la sesión siga activa); si no sirve responde 401 y no pasa. Quita el token, pone `X-Usuario-Id`, `X-Organizacion-Id`, `X-Rol`, `X-Sesion-Id` y `X-Correlation-ID`, y la reenvía a `subscriptions`.
- **Vista:** `SubscriptionViewSet.perform_destroy` en `services/subscriptions/app/views.py:521`
- **Paso a paso en el servicio:**
  1. Busca la suscripción dentro de la organización.
  2. `perform_destroy` no borra la fila: la deja con `activo=False`, así se conservan sus cobros históricos.
- **Base de datos y otros:** actualiza `subscription` (campo `activo`).
- **Respuesta:** 204 sin cuerpo. 404 si no existe.

<a id="ruta-get-api-suscripciones-id"></a>

#### `GET /api/suscripciones/{id}/`

- **La usan:** 1 controles de la web
- **Función de la capa compartida:** `getSuscripcion()` en `shared/src/api/suscripciones.ts:211`
- **Gateway:** valida el token (firma, vencimiento y que la sesión siga activa); si no sirve responde 401 y no pasa. Quita el token, pone `X-Usuario-Id`, `X-Organizacion-Id`, `X-Rol`, `X-Sesion-Id` y `X-Correlation-ID`, y la reenvía a `subscriptions`.
- **Vista:** `SubscriptionViewSet.get_queryset` en `services/subscriptions/app/views.py:449`
- **Paso a paso en el servicio:**
  1. Es el detalle estándar del `SubscriptionViewSet`.
  2. Busca la suscripción por id dentro de la organización de la cabecera y solo si sigue activa.
- **Base de datos y otros:** lee `subscription`.
- **Respuesta:** 200 con la suscripción. 404 si no existe, fue eliminada o es de otra organización.

<a id="ruta-patch-api-suscripciones-id"></a>

#### `PATCH /api/suscripciones/{id}/`

- **La usan:** 1 controles de la web
- **Función de la capa compartida:** `actualizarSuscripcion()` en `shared/src/api/suscripciones.ts:229`
- **Gateway:** valida el token (firma, vencimiento y que la sesión siga activa); si no sirve responde 401 y no pasa. Quita el token, pone `X-Usuario-Id`, `X-Organizacion-Id`, `X-Rol`, `X-Sesion-Id` y `X-Correlation-ID`, y la reenvía a `subscriptions`.
- **Vista:** `SubscriptionViewSet.perform_update` en `services/subscriptions/app/views.py:1131`
- **Paso a paso en el servicio:**
  1. Valida los campos enviados con `SubscriptionSerializer`.
  2. `perform_update`, en una transacción: bloquea la fila y guarda los cambios.
  3. No deja cambiar el estado directamente (400), salvo pedir la cancelación, que pasa por la misma transición que el botón de cancelar.
  4. Si cambió proveedor, nombre, monto, moneda, frecuencia, próximo cobro o fin de prueba, anota el evento «suscripción actualizada» con esos campos.
- **Base de datos y otros:** actualiza `subscription`; crea una fila en `subscription_event_outbox` si cambió algo.
- **Respuesta:** 200 con la suscripción actualizada. 400 con los errores.

<a id="ruta-post-api-suscripciones-id-cancelar"></a>

#### `POST /api/suscripciones/{id}/cancelar/`

- **La usan:** 2 controles de la web
- **Función de la capa compartida:** `cancelarSuscripcion()` en `shared/src/api/suscripciones.ts:253`
- **Gateway:** valida el token (firma, vencimiento y que la sesión siga activa); si no sirve responde 401 y no pasa. Quita el token, pone `X-Usuario-Id`, `X-Organizacion-Id`, `X-Rol`, `X-Sesion-Id` y `X-Correlation-ID`, y la reenvía a `subscriptions`.
- **Vista:** `SubscriptionViewSet.cancelar` en `services/subscriptions/app/views.py:1245`
- **Paso a paso en el servicio:**
  1. Busca la suscripción dentro de la organización.
  2. Exige que `X-Rol` sea titular o integrante (403 si no).
  3. En una transacción bloquea la fila. Si ya estaba cancelada, la devuelve tal cual.
  4. `transicionar` con el evento de cancelación por el usuario: cambia el estado, deja el registro de la transición (quién, rol y correlación) y anota el evento «estado cambiado».
- **Base de datos y otros:** actualiza `subscription`; crea filas en `subscription_state_transition` y en `subscription_event_outbox`.
- **Respuesta:** 200 con la suscripción cancelada. 400 si la transición no está permitida, 404 si no existe.

<a id="ruta-post-api-suscripciones-id-reactivar"></a>

#### `POST /api/suscripciones/{id}/reactivar/`

- **La usan:** 1 controles de la web
- **Función de la capa compartida:** `reactivarSuscripcion()` en `shared/src/api/suscripciones.ts:270`
- **Gateway:** valida el token (firma, vencimiento y que la sesión siga activa); si no sirve responde 401 y no pasa. Quita el token, pone `X-Usuario-Id`, `X-Organizacion-Id`, `X-Rol`, `X-Sesion-Id` y `X-Correlation-ID`, y la reenvía a `subscriptions`.
- **Vista:** `SubscriptionViewSet.reactivar` en `services/subscriptions/app/views.py:1282`
- **Paso a paso en el servicio:**
  1. Busca la suscripción dentro de la organización.
  2. Exige que `X-Rol` sea titular o integrante (403 si no).
  3. En una transacción bloquea la fila. Si ya estaba activa, la devuelve tal cual.
  4. `transicionar` con el evento de reactivación por el usuario: cambia el estado, registra la transición y anota el evento «estado cambiado».
- **Base de datos y otros:** actualiza `subscription`; crea filas en `subscription_state_transition` y en `subscription_event_outbox`.
- **Respuesta:** 200 con la suscripción activa. 400 si la transición no está permitida, 404 si no existe.

<a id="ruta-get-api-suscripciones-id-uso"></a>

#### `GET /api/suscripciones/{id}/uso/`

- **La usan:** 3 controles de la web
- **Función de la capa compartida:** `getUsos()` en `shared/src/api/suscripciones.ts:299`; `getHistorialUso()` en `shared/src/api/suscripciones.ts:304`
- **Gateway:** valida el token (firma, vencimiento y que la sesión siga activa); si no sirve responde 401 y no pasa. Quita el token, pone `X-Usuario-Id`, `X-Organizacion-Id`, `X-Rol`, `X-Sesion-Id` y `X-Correlation-ID`, y la reenvía a `subscriptions`.
- **Vista:** `SubscriptionViewSet.uso` en `services/subscriptions/app/views.py:1400`
- **Paso a paso en el servicio:**
  1. Busca la suscripción dentro de la organización.
  2. Lee todos sus registros de uso, del más reciente al más antiguo.
- **Base de datos y otros:** lee `registro_uso`.
- **Respuesta:** 200 con la lista de registros de uso.

<a id="ruta-post-api-suscripciones-id-uso"></a>

#### `POST /api/suscripciones/{id}/uso/`

- **La usan:** 1 controles de la web
- **Función de la capa compartida:** `registrarUso()` en `shared/src/api/suscripciones.ts:311`
- **Gateway:** valida el token (firma, vencimiento y que la sesión siga activa); si no sirve responde 401 y no pasa. Quita el token, pone `X-Usuario-Id`, `X-Organizacion-Id`, `X-Rol`, `X-Sesion-Id` y `X-Correlation-ID`, y la reenvía a `subscriptions`.
- **Vista:** `SubscriptionViewSet.uso` en `services/subscriptions/app/views.py:1400`
- **Paso a paso en el servicio:**
  1. Busca la suscripción dentro de la organización.
  2. Valida `minutos` y `fecha` con `RegistrarUsoSerializer` (minutos positivos y dentro del máximo; la fecha no puede ser futura).
  3. `registrar_uso` (`models.py`): crea el registro de uso, actualiza la última actividad y recalcula las horas de uso del mes desde los registros.
  4. Si la suscripción estaba en estado «fantasma», vuelve a «activo».
- **Base de datos y otros:** crea una fila en `registro_uso`; actualiza `subscription`.
- **Respuesta:** 200 con la suscripción ya actualizada. 400 si los minutos o la fecha no son válidos.

## Rutas del backend y quién las llama

Índice armado automáticamente a partir del campo «Llama a» de cada control. Sirve para ubicar rápido qué botón dispara cada ruta; la fuente de verdad es la ficha del control.

| Método | Ruta | Controles que la disparan |
|---|---|---|
| GET | `/api/alertas/` | Centro de alertas → Marcar todas como leídas; Centro de alertas → Todas / Sin leer (con número) / Leídas; Centro de alertas → Reintentar (carga de alertas); Centro de alertas → Ver todas (estado vacío); Centro de alertas → Marcar como leída (aria-label «Marcar como leída: <título>»); Centro de alertas → Anterior; Centro de alertas → Siguiente |
| GET | `/api/alertas/contador/` | Barra superior (armazón de las páginas privadas) → aria-label «Alertas» (campana; title «Alertas» o «Alerta…; Centro de alertas → Marcar todas como leídas; Centro de alertas → Todas / Sin leer (con número) / Leídas; Centro de alertas → Reintentar (carga de alertas); Centro de alertas → Ver todas (estado vacío); Centro de alertas → Marcar como leída (aria-label «Marcar como leída: <título>»); Centro de alertas → Anterior; Centro de alertas → Siguiente |
| POST | `/api/alertas/leer-todas/` | Centro de alertas → Marcar todas como leídas |
| POST | `/api/alertas/{id}/leer/` | Centro de alertas → Marcar como leída (aria-label «Marcar como leída: <título>») |
| POST | `/api/asistente/` | Asistente financiero → Cuadro «Tu pregunta» (placeholder «Por ejemplo: ¿Qué suscripción me conviene revisar…; Asistente financiero → Enviar; Asistente financiero → Reintentar (envío fallido) |
| POST | `/api/auth/change-password/` | Perfil → Cambiar contraseña / Cambiando… (modal) |
| POST | `/api/auth/email-verification/confirm/` | Verificar correo → Reintentar |
| POST | `/api/auth/email-verification/request/` | Verificar correo → «Reenviar enlace» / «Enviando…»; Perfil → Enviar enlace / Enviando… (modal «Cambiar correo») |
| POST | `/api/auth/google/` | Iniciar sesión (Login) → Botón de Google (lo dibuja la librería de Google con text='continue_with', locale … |
| GET | `/api/auth/google/nonce/` | Iniciar sesión (Login) → Botón de Google (lo dibuja la librería de Google con text='continue_with', locale …; Iniciar sesión (Login) → Reintentar con Google |
| POST | `/api/auth/login/` | Iniciar sesión (Login) → «Iniciar sesión» / «Ingresando…» (mientras carga) |
| POST | `/api/auth/logout/` | Barra superior (armazón de las páginas privadas) → «Cerrar sesión» (title y texto solo para lector de panta… |
| POST | `/api/auth/password-reset/` | Recuperar contraseña → «Enviar enlace» / «Enviando…» |
| POST | `/api/auth/password-reset/confirm/` | Restablecer contraseña → «Cambiar contraseña» / «Guardando…» |
| POST | `/api/auth/register/` | Registro → «Crear cuenta» / «Creando cuenta…» |
| GET | `/api/candidatos/` | Detalle de una importación y revisión de cobros encontrados (candidatos) → Reintentar (falló la carga de «C…; Detalle de una importación y revisión de cobros encontrados (candidatos) → «Confirmar» (0 confirmables) / «…; Detalle de una importación y revisión de cobros encontrados (candidatos) → Rechazar (modal «¿Rechazar N cob…; Detalle de una importación y revisión de cobros encontrados (candidatos) → Anterior; Detalle de una importación y revisión de cobros encontrados (candidatos) → Siguiente |
| POST | `/api/candidatos/<id>/confirmar/` | Detalle de una importación y revisión de cobros encontrados (candidatos) → «Confirmar» (0 confirmables) / «… |
| POST | `/api/candidatos/<id>/rechazar/` | Detalle de una importación y revisión de cobros encontrados (candidatos) → Rechazar (modal «¿Rechazar N cob… |
| GET | `/api/catalogos/suscripciones/` | Estado de carga de catálogos (componente común dentro de los formularios de suscripción) → «Actualizar opci…; Modal «Nueva suscripción» → «Actualizar opciones» / «Reintentar opciones» (si falló la carga del catálogo); Modal «Editar suscripción» → «Actualizar opciones» / «Reintentar opciones»; Informes → Mes anterior; Informes → Este mes; Informes → Reintentar (resumen del periodo); Informes → Reintentar (monedas del catálogo) |
| GET | `/api/conectores/` | Cuentas conectadas → Reintentar; Detalle de una importación y revisión de cobros encontrados (candidatos) → Revisar cuentas conectadas |
| DELETE | `/api/conectores/<id>/` | Cuentas conectadas → Confirmar desconexión |
| POST | `/api/conectores/autorizaciones/` | Cuentas conectadas → «Conectar Gmail» / «Conectar Outlook»; mientras carga: «Abriendo…»; Cuentas conectadas → Volver a autorizar |
| POST | `/api/contrataciones/` | Perfil → Mejorar a Premium; Ajustes (Configuración) → Mejorar a Premium / Continuar al pago / Verificar estado (x2) / Cancelar contrata… |
| GET | `/api/contrataciones/{id}/` | Perfil → Continuar al pago; Perfil → Verificar estado (con contratación pendiente); Ajustes (Configuración) → Mejorar a Premium / Continuar al pago / Verificar estado (x2) / Cancelar contrata…; Retorno del pago (Plan Premium) → Verificar estado (error de consulta); Retorno del pago (Plan Premium) → Verificar estado (resultado de la contratación) |
| POST | `/api/contrataciones/{id}/cancelar/` | Perfil → Cancelar contratación; Ajustes (Configuración) → Mejorar a Premium / Continuar al pago / Verificar estado (x2) / Cancelar contrata… |
| GET | `/api/importaciones/` | Importaciones (listado y subida de CSV) → Reintentar (carga inicial de «Tus cartolas»); Importaciones (listado y subida de CSV) → Reintentar (carga inicial de «Lecturas de correo»); Importaciones (listado y subida de CSV) → «Ver más» (Tus cartolas) / «Ver más lecturas» (Lecturas de correo); Importaciones (listado y subida de CSV) → Reintentar (tras fallar «Ver más») |
| GET | `/api/importaciones/<id>/` | Importaciones (listado y subida de CSV) → Fila de importación: nombre del archivo (o el origen legible si n…; Detalle de una importación y revisión de cobros encontrados (candidatos) → Reintentar (la importación nunca…; Detalle de una importación y revisión de cobros encontrados (candidatos) → Reintentar (bajo «Dejamos de con… |
| POST | `/api/importaciones/archivos/` | Importaciones (listado y subida de CSV) → Subir archivo |
| GET | `/api/preferencias-alertas/` | Ajustes (Configuración) → Reintentar (carga de avisos) |
| PATCH | `/api/preferencias-alertas/` | Ajustes (Configuración) → Guardar cambios |
| GET | `/api/recomendaciones/` | Consejos y Recomendaciones → Reintentar (lista de recomendaciones) |
| POST | `/api/recomendaciones/{id}/dismiss/` | Consejos y Recomendaciones → No me interesa (aria-label «No me interesa: {título}») |
| GET | `/api/recomendaciones/{id}/explicar/` | Consejos y Recomendaciones → «Ver explicación» / «Ocultar explicación» (aria-label «Ver explicación: {títul…; Consejos y Recomendaciones → Reintentar (explicación) |
| GET | `/api/suscripciones/` | Inicio (lista de suscripciones) → Reintentar (falló la primera carga; mensaje «No pudimos cargar tus suscri…; Inicio (lista de suscripciones) → Reintentar (aviso «No pudimos actualizar el resumen y los conteos: puede …; Inicio (lista de suscripciones) → Todas / Activas / Sin uso / Pruebas / Por confirmar / Canceladas (cada un…; Inicio (lista de suscripciones) → Fecha de cobro; Inicio (lista de suscripciones) → Ordenar por — opciones: «Próximo cobro: más cercano primero», «Próximo co…; Inicio (lista de suscripciones) → Limpiar filtros (barra de controles); Inicio (lista de suscripciones) → Reintentar (aviso del listado: «No pudimos cargar tus suscripciones con e…; Inicio (lista de suscripciones) → aria-label «Seguimiento de cobros de {nombre}»; title «Dejar de seguir su…; Inicio (lista de suscripciones) → Limpiar filtros (estado «Ninguna suscripción coincide»); Modal «Nueva suscripción» → «Guardar suscripción» / «Guardando…»; Modal «Editar suscripción» → «Guardar cambios» / «Guardando…»; Modal «¿Cancelar {nombre}?» (desde el interruptor de la tarjeta) → «Cancelar suscripción» / «Cancelando…»; Detalle de suscripción → Volver a Inicio (con ícono flecha); Panel → Moneda del panel (selector; opciones «CÓDIGO — nombre») |
| POST | `/api/suscripciones/` | Modal «Nueva suscripción» → «Guardar suscripción» / «Guardando…» |
| GET | `/api/suscripciones/calendario-cobros/` | Calendario (vista Mes) → aria-label «Mes anterior: {mes de año}»; Calendario (vista Mes) → Hoy; Calendario (vista Mes) → aria-label «Mes siguiente: {mes de año}»; Calendario (vista Mes) → Mes; Calendario (vista Mes) → Agenda; Calendario (vista Mes) → Reintentar (cobros del mes); Calendario (vista Mes) → Día de la cuadrícula: número del día. aria-label según el caso: «{fecha larga}» mi…; Calendario (vista Agenda) → aria-label «Mes anterior: {mes de año}»; Calendario (vista Agenda) → Hoy; Calendario (vista Agenda) → aria-label «Mes siguiente: {mes de año}»; Calendario (vista Agenda) → Mes; Calendario (vista Agenda) → Reintentar (cobros del mes) |
| GET | `/api/suscripciones/exportar-csv/` | Informes → «Descargar CSV» / «Descargando…» mientras baja |
| GET | `/api/suscripciones/presupuesto/` | Panel → Moneda del panel (selector; opciones «CÓDIGO — nombre»); Panel → aria-label «Mes anterior: {mes de año}» (flecha izquierda del Presupuesto); Panel → aria-label «Mes siguiente: {mes de año}» (flecha derecha del Presupuesto); Panel → Volver a {mes de hoy}; Panel → Reintentar (presupuesto); Panel → Guardar (formulario de presupuesto) |
| POST | `/api/suscripciones/presupuesto/` | Panel → Guardar (formulario de presupuesto) |
| GET | `/api/suscripciones/resumen/` | Panel → Moneda del panel (selector; opciones «CÓDIGO — nombre»); Panel → Reintentar (gasto del mes, tarjeta «Resumen del mes»); Panel → aria-label «Mes anterior: {mes de año}» (flecha izquierda del Presupuesto); Panel → aria-label «Mes siguiente: {mes de año}» (flecha derecha del Presupuesto); Panel → Volver a {mes de hoy}; Informes → Mes anterior; Informes → Este mes; Informes → Reintentar (resumen del periodo); Informes → Moneda (selector; opciones «CÓDIGO · nombre»); Informes → Reintentar (histórico de la moneda) |
| DELETE | `/api/suscripciones/{id}/` | Modal «¿Eliminar suscripción?» → «Eliminar» / «Eliminando…» |
| GET | `/api/suscripciones/{id}/` | Inicio (lista de suscripciones) → aria-label «Ver {nombre}» (cuerpo de la tarjeta: ícono, nombre, categoría… |
| PATCH | `/api/suscripciones/{id}/` | Modal «Editar suscripción» → «Guardar cambios» / «Guardando…» |
| POST | `/api/suscripciones/{id}/cancelar/` | Modal «¿Cancelar {nombre}?» (desde el interruptor de la tarjeta) → «Cancelar suscripción» / «Cancelando…»; Detalle de suscripción → «Cancelar suscripción» / «Cancelando…» (modal de cancelar) |
| POST | `/api/suscripciones/{id}/reactivar/` | Inicio (lista de suscripciones) → aria-label «Seguimiento de cobros de {nombre}»; title «Dejar de seguir su… |
| GET | `/api/suscripciones/{id}/uso/` | Inicio (lista de suscripciones) → aria-label «Ver {nombre}» (cuerpo de la tarjeta: ícono, nombre, categoría…; Detalle de suscripción → «Registrar uso» / «Registrando…»; Detalle de suscripción → Reintentar (historial: «No pudimos cargar el historial de uso.») |
| POST | `/api/suscripciones/{id}/uso/` | Detalle de suscripción → «Registrar uso» / «Registrando…» |
| DELETE | `/api/usuarios/me/` | Perfil → Eliminar mi cuenta; Ajustes (Configuración) → Eliminar (fila «Eliminar cuenta») y todo su diálogo |
| GET | `/api/usuarios/me/` | Iniciar sesión (Login) → «Iniciar sesión» / «Ingresando…» (mientras carga); Iniciar sesión (Login) → Botón de Google (lo dibuja la librería de Google con text='continue_with', locale …; Verificar correo → Reintentar; Barra superior (armazón de las páginas privadas) → Nombre del usuario + plan («Plan Gratuito» / «Plan Premi… |
| PATCH | `/api/usuarios/me/` | Perfil → Guardar / Guardando… (formulario «Editar nombre») |
| GET | `/api/usuarios/me/historial-accesos/` | Historial de accesos → Reintentar; Historial de accesos → Cargar más |
| GET | `/api/usuarios/me/permisos/` | Asistente financiero → Reintentar (comprobación del plan); Perfil → Reintentar (tarjeta del plan); Perfil → Verificar estado (con contratación pendiente); Perfil → Cancelar contratación; Perfil → Verificar estado (pago aprobado, plan aún gratuito); Ajustes (Configuración) → Reintentar (fila «Plan»); Ajustes (Configuración) → Mejorar a Premium / Continuar al pago / Verificar estado (x2) / Cancelar contrata…; Retorno del pago (Plan Premium) → Verificar estado (error de consulta); Retorno del pago (Plan Premium) → Verificar estado (resultado de la contratación) |

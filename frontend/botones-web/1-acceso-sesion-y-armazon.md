# Botones de la web — Acceso, sesión y armazón común

[← Índice de botones de la web](../BOTONES-WEB.md)

48 controles en 12 pantallas y componentes. Cómo leer cada ficha está en el [índice](../BOTONES-WEB.md#cómo-leer-cada-control); lo común a toda la web, en [comunes.md](comunes.md); y el paso a paso de cada ruta dentro del backend, en [backend.md](backend.md).

## Pantallas de esta área

- Iniciar sesión (Login)
- Registro
- Recuperar contraseña
- Restablecer contraseña
- Verificar correo
- Marco de las pantallas de acceso (PantallaAcceso)
- Barra superior (armazón de las páginas privadas)
- Barra lateral (menú principal)
- Notificaciones (toasts)
- Modal (componente común)
- Estado de carga de catálogos (componente común dentro de los formularios de suscripción)
- Error con reintento (componente común)

## Controles por pantalla

### Iniciar sesión (Login)

- **Ruta de la web:** /login
- **Archivo:** frontend/web/src/pages/Login.tsx

**Archivos que arman esta pantalla:** `pages/Login.tsx`, `components/Acceso/InicioConGoogle.tsx`, `utils/googleIdentity.ts`, `utils/mensajes.ts`

**De dónde salen los datos**

| Dato o llamada | De dónde sale | Función que lo trae | Dónde se usa |
|---|---|---|---|
| POST `/api/auth/login/` | servicio `auth` · pública | `login()` · shared/src/auth.ts:156 | `pages/Login.tsx:33` |
| POST `/api/auth/google/` | servicio `auth` · pública | `loginConGoogle()` · shared/src/auth.ts:671 | `components/Acceso/InicioConGoogle.tsx:21, 47` |
| GET `/api/auth/google/nonce/` | servicio `auth` · pública | `pedirNonceGoogle()` · shared/src/auth.ts:662 | `components/Acceso/InicioConGoogle.tsx:20, 46` |

**Variables**

| Variable | Qué es | Valor inicial | Dónde se define | Quién la cambia |
|---|---|---|---|---|
| `correo` | estado (useState) | "" | `pages/Login.tsx:19` | `setCorreo` en líneas 79 |
| `password` | estado (useState) | "" | `pages/Login.tsx:20` | `setPassword` en líneas 91 |
| `loading` | estado (useState) | false | `pages/Login.tsx:21` | `setLoading` en líneas 27, 56 |
| `location` | ubicación (useLocation) | ruta, query y `state` de la navegación actual | `pages/Login.tsx:16` | cambia al navegar |
| `toast` | viene del hook o contexto `useToast` | lo entrega `useToast` | `pages/Login.tsx:17` | la cambia `useToast` por dentro |
| `{ iniciarSesion, capturarSesion }` | viene del hook o contexto `useAuth` | lo entrega `useAuth` | `pages/Login.tsx:18` | la cambia `useAuth` por dentro |
| `estado` | estado (useState) | 'cargando' | `components/Acceso/InicioConGoogle.tsx:52` | `setEstado` en líneas 76, 95, 99 |
| `aviso` | estado (useState) | null | `components/Acceso/InicioConGoogle.tsx:53` | `setAviso` en líneas 107, 133, 141, 144, 146, 148, 150, 152 |
| `sinCuenta` | estado (useState) | false | `components/Acceso/InicioConGoogle.tsx:54` | `setSinCuenta` en líneas 108, 142 |
| `vinculando` | estado (useState) | false | `components/Acceso/InicioConGoogle.tsx:55` | `setVinculando` en líneas 139 |
| `password` | estado (useState) | '' | `components/Acceso/InicioConGoogle.tsx:56` | `setPassword` en líneas 180 |
| `enviando` | estado (useState) | false | `components/Acceso/InicioConGoogle.tsx:57` | `setEnviando` en líneas 106, 126 |
| `contenedor` | referencia (useRef) | null | `components/Acceso/InicioConGoogle.tsx:51` | no se asigna aquí (la llena React o un hijo) |
| `passwordRef` | referencia (useRef) | '' | `components/Acceso/InicioConGoogle.tsx:60` | `.current` asignado en líneas 179 |
| `vinculandoRef` | referencia (useRef) | false | `components/Acceso/InicioConGoogle.tsx:61` | `.current` asignado en líneas 138 |
| `intento` | referencia (useRef) | 0 | `components/Acceso/InicioConGoogle.tsx:63` | `.current` asignado en líneas 161 |
| `enviandoRef` | referencia (useRef) | false | `components/Acceso/InicioConGoogle.tsx:64` | `.current` asignado en líneas 105, 125 |
| `vivo` | referencia (useRef) | true | `components/Acceso/InicioConGoogle.tsx:65` | `.current` asignado en líneas 157, 160 |
| `iniciarSesionRef` | referencia (useRef) | alIniciarSesion | `components/Acceso/InicioConGoogle.tsx:68` | `.current` asignado en líneas 70 |
| `{ capturarSesion }` | viene del hook o contexto `useAuth` | lo entrega `useAuth` | `components/Acceso/InicioConGoogle.tsx:50` | la cambia `useAuth` por dentro |
| `MENSAJE_GENERICO` | constante del archivo | 'No pudimos iniciar sesión con Google. Inténtalo de nuevo.' | `components/Acceso/InicioConGoogle.tsx:14` | fija en el código |
| `alIniciarSesion, pedirNonce, iniciarConGoogle, cargarGoogle` | props (`InicioConGoogleProps`) | las pasa el componente que lo monta | `components/Acceso/InicioConGoogle.tsx:16` | las cambia el componente padre |
| `URL_GOOGLE` | constante del archivo | 'https://accounts.google.com/gsi/client' | `utils/googleIdentity.ts:5` | fija en el código |
| `MENSAJE_SIN_RED` | constante del archivo | 'No pudimos conectar con el servidor. Revisa tu conexión e inténtalo … | `utils/mensajes.ts:7` | fija en el código |

**Controles**

#### «Iniciar sesión» / «Ingresando…» (mientras carga)

- **Qué botón es:** envío de formulario (Boton type=submit), definido en `frontend/web/src/pages/Login.tsx:99 (form onSubmit en :70)`
- **Qué hace:** Inicia sesión con correo y contraseña.
- **Cuándo se ve o se bloquea:** Siempre visible en /login (ruta bajo SoloInvitados: con sesión activa redirige a state.desde o a /dashboard). Deshabilitado y con spinner mientras loading. El form es noValidate y no hay validación local: campos vacíos se envían igual al backend.

**Recorrido de los datos**

1. **En la pantalla:** Clic o Enter → handleSubmit (Login.tsx:25) → setLoading(true) → capturarSesion() → login({correo,password}) → si la sesión no cambió entretanto, iniciarSesion({access_token, refresh_token}) de AuthContext (:289: guarda tokens, exige JWT vigente, pasa a 'autenticado' con usuario null y lanza cargarUsuario) → navigate(destinoTrasLogin). Error, siempre como toast de error: cualquier 401 → «Usuario o contraseña inválidos»; otro AuthError → el mensaje del backend (detail o primer error); TypeError (sin red) → «No se pudo conectar con el servidor. Intenta de nuevo en un momento.»; cualquier otro (incluye TokenInvalidoError de iniciarSesion) → «No se pudo iniciar sesión. Intenta de nuevo.». Si mientras esperaba entró otra sesión (Google u otra pestaña), la respuesta o el error se descartan sin aviso. finally: setLoading(false).
2. **Qué manda y a dónde:** POST {urlBase}/auth/login/ (= /api/auth/login/ en el gateway, ruta pública) con cuerpo {email, password}; función login() de frontend/shared/src/auth.ts:156 (fetch directo, sin Authorization). Después, vía AuthContext.cargarUsuario: GET /api/usuarios/me/ (getUsuarioActual, frontend/shared/src/api/usuarios.ts:27, con pedir() y Bearer).
3. **Llamada `POST /api/auth/login/`**
   - **Capa compartida:** `login()` en `shared/src/auth.ts:156`. Sale con `urlBase` + ruta y, si la ruta es privada, con `Authorization: Bearer`.
   - **Gateway** (`gateway/app/proxy.py`): ruta pública: no exige token. Le pone `X-Correlation-ID` y la reenvía tal cual a `auth`.
   - **Servicio `auth`:** `LoginView.post` en `services/auth/app/views.py:151`. [Paso a paso](backend.md#ruta-post-api-auth-login).
   - **Base de datos y otros:** lee el usuario (modelo `User`); crea una fila en `sesion`; escribe la sesión en Redis.
   - **Respuesta:** 200 con `access_token`, `refresh_token` y `usuario` (id, nombre, correo). 400 si el cuerpo es inválido, 503 si Redis no responde (no se emiten tokens).
4. **Llamada `GET /api/usuarios/me/`**
   - **Capa compartida:** `getUsuarioActual()` en `shared/src/api/usuarios.ts:27`. Sale con `urlBase` + ruta y, si la ruta es privada, con `Authorization: Bearer`.
   - **Gateway** (`gateway/app/proxy.py`): valida el token (firma, vencimiento y que la sesión siga activa); si no sirve responde 401 y no pasa. Quita el token, pone `X-Usuario-Id`, `X-Organizacion-Id`, `X-Rol`, `X-Sesion-Id` y `X-Correlation-ID`, y la reenvía a `auth`.
   - **Servicio `auth`:** `UsuarioActualView.get` en `services/auth/app/views.py:331`. [Paso a paso](backend.md#ruta-get-api-usuarios-me).
   - **Base de datos y otros:** lee el modelo `User`.
   - **Respuesta:** 200 con el usuario actual (`UsuarioActualSerializer`) y `Cache-Control: no-store`.
5. **De vuelta en la pantalla:** la respuesta llega a la misma función del paso 1, que actualiza lo que se ve (éxito y error están descritos ahí).
6. **A dónde lleva:** En éxito: a la ruta privada que se quiso abrir sin sesión (location.state.desde, que incluye la query; solo rutas internas que empiezan con «/» y no con «//») o a /dashboard, con replace.

#### aria-label «Mostrar contraseña» (title «Mostrar contraseña» / «Ocultar contraseña»; ícono ojo / ojo tachado)

- **Qué botón es:** botón de alternancia (aria-pressed), definido en `frontend/web/src/components/ui/Campo.tsx:93 (usado en Login.tsx:84)`
- **Qué hace:** Muestra u oculta el texto de la contraseña cambiando el type del input entre password y text.
- **Cuándo se ve o se bloquea:** Siempre visible dentro del campo. Deshabilitado si el campo está disabled (en Login nunca lo está). Empieza siempre oculta.

**Recorrido de los datos**

1. **En la pantalla:** Clic → setVisible(!visible) → el input cambia de type y el ícono pasa de Eye a EyeOff. onMouseDown hace preventDefault para que el foco siga en el campo. No toca el valor ni envía el formulario (type=button). El aria-label no cambia; cambia aria-pressed y el title.
2. **Termina en el navegador:** no llama al backend.

#### ¿Olvidaste tu contraseña?

- **Qué botón es:** enlace (Link), definido en `frontend/web/src/pages/Login.tsx:96`
- **Qué hace:** Lleva a la pantalla de recuperación de contraseña.
- **Cuándo se ve o se bloquea:** Siempre visible.

**Recorrido de los datos**

1. **En la pantalla:** Clic → React Router navega a /recuperar-contrasena.
2. **Termina en el navegador:** no llama al backend.
3. **A dónde lleva:** /recuperar-contrasena

#### «Crea una» (pie: «¿No tienes cuenta? Crea una»)

- **Qué botón es:** enlace (Link), definido en `frontend/web/src/pages/Login.tsx:66`
- **Qué hace:** Lleva al registro.
- **Cuándo se ve o se bloquea:** Siempre visible.

**Recorrido de los datos**

1. **En la pantalla:** Clic → navega a /registro.
2. **Termina en el navegador:** no llama al backend.
3. **A dónde lleva:** /registro

#### Botón de Google (lo dibuja la librería de Google con text='continue_with', locale 'es'; el texto exacto lo pone Google, se espera «Continuar con Google»)

- **Qué botón es:** botón externo (Google Identity Services, renderButton), definido en `frontend/web/src/components/Acceso/InicioConGoogle.tsx:185 (contenedor; renderButton en :87; usado en Login.tsx:105)`
- **Qué hace:** Inicia sesión con la cuenta de Google (solo identidad, no lee Gmail). Si la cuenta ya existe con contraseña, sirve también para vincularla.
- **Cuándo se ve o se bloquea:** Se ve cuando el nonce y el script cargaron (estado 'listo'). Mientras carga se lee «Cargando Google…». Todo el bloque (incluido el separador «o») desaparece si el backend responde code=google_no_configurado al pedir el nonce. Una segunda credencial mientras hay un envío en curso se ignora (enviandoRef), y también la de un botón dibujado con un nonce anterior (intento). Mientras se pide el nonce nuevo tras un error, el botón viejo sigue dibujado hasta que se reemplaza; un toque en ese lapso se ignora (leído en el código, no probado).

**Recorrido de los datos**

1. **En la pantalla:** Montaje → preparar() (:73): carga Google + pide nonce en paralelo → google.initialize + renderButton → estado 'listo'. Clic → ventana de Google → callback → recibirCredencial (:103): muestra «Entrando con Google…», loginConGoogle → alIniciarSesion(tokens) = iniciarSesion + navigate (Login.tsx:106). Error (mostrarError :130) como aviso rojo bajo el botón: vincular_google → «Ya tienes una cuenta con este correo. Escribe su contraseña y toca de nuevo el botón de Google para vincularla.» y aparece el campo «Contraseña de tu cuenta» (si ya había contraseña escrita: «La contraseña no es correcta. Inténtalo de nuevo y toca el botón de Google.»); completar_registro → «No hay una cuenta con ese correo. Regístrate primero y después podrás entrar con Google.» + enlace «Crear una cuenta»; google_cancelado → «Cancelaste el inicio con Google.»; google_invalido → «No pudimos validar tu cuenta de Google. Inténtalo de nuevo.»; sin red → «No pudimos conectar con el servidor. Revisa tu conexión e inténtalo de nuevo.»; 5xx → mensaje del backend (o el genérico); resto (incluye que iniciarSesion lance por token inválido) → «No pudimos iniciar sesión con Google. Inténtalo de nuevo.». Tras cualquier error se pide un nonce nuevo y se redibuja el botón. Si la sesión cambió mientras se esperaba, la respuesta se descarta sin aviso.
2. **Qué manda y a dónde:** Al montar y después de cada intento fallido: GET {urlBase}/auth/google/nonce/ (= /api/auth/google/nonce/, pública, credentials include) con pedirNonceGoogle() (frontend/shared/src/auth.ts:662), más la carga del script https://accounts.google.com/gsi/client (utils/googleIdentity.ts, una sola vez). Al elegir cuenta: POST {urlBase}/auth/google/ (= /api/auth/google/, pública, credentials include) con {id_token, nonce, password?} mediante loginConGoogle() (auth.ts:671). Luego GET /api/usuarios/me/ vía AuthContext.
3. **Llamada `GET /api/auth/google/nonce/`**
   - **Capa compartida:** `pedirNonceGoogle()` en `shared/src/auth.ts:662`. Sale con `urlBase` + ruta y, si la ruta es privada, con `Authorization: Bearer`.
   - **Gateway** (`gateway/app/proxy.py`): ruta pública: no exige token. Le pone `X-Correlation-ID` y la reenvía tal cual a `auth`.
   - **Servicio `auth`:** `GoogleNonceView.get` en `services/auth/app/google_login.py:73`. [Paso a paso](backend.md#ruta-get-api-auth-google-nonce).
   - **Base de datos y otros:** borra y crea filas en `intento_google`.
   - **Respuesta:** 200 con `nonce`, `client_id` y `vence_en_segundos`, más la cookie.
4. **Llamada `POST /api/auth/google/`**
   - **Capa compartida:** `loginConGoogle()` en `shared/src/auth.ts:671`. Sale con `urlBase` + ruta y, si la ruta es privada, con `Authorization: Bearer`.
   - **Gateway** (`gateway/app/proxy.py`): ruta pública: no exige token. Le pone `X-Correlation-ID` y la reenvía tal cual a `auth`.
   - **Servicio `auth`:** `GoogleLoginView.post` en `services/auth/app/google_login.py:96`. [Paso a paso](backend.md#ruta-post-api-auth-google).
   - **Base de datos y otros:** lee y borra en `intento_google`; lee o crea en `identidad_google`; lee el modelo `User`; crea una fila en `sesion`.
   - **Respuesta:** 200 con `access_token`, `refresh_token` y `usuario`. 400 cancelado, 401 `google_invalido` o `vincular_google`, 409 `completar_registro`, 503 si Google o Redis no responden.
5. **Llamada `GET /api/usuarios/me/`**
   - **Capa compartida:** `getUsuarioActual()` en `shared/src/api/usuarios.ts:27`. Sale con `urlBase` + ruta y, si la ruta es privada, con `Authorization: Bearer`.
   - **Gateway** (`gateway/app/proxy.py`): valida el token (firma, vencimiento y que la sesión siga activa); si no sirve responde 401 y no pasa. Quita el token, pone `X-Usuario-Id`, `X-Organizacion-Id`, `X-Rol`, `X-Sesion-Id` y `X-Correlation-ID`, y la reenvía a `auth`.
   - **Servicio `auth`:** `UsuarioActualView.get` en `services/auth/app/views.py:331`. [Paso a paso](backend.md#ruta-get-api-usuarios-me).
   - **Base de datos y otros:** lee el modelo `User`.
   - **Respuesta:** 200 con el usuario actual (`UsuarioActualSerializer`) y `Cache-Control: no-store`.
6. **De vuelta en la pantalla:** la respuesta llega a la misma función del paso 1, que actualiza lo que se ve (éxito y error están descritos ahí).
7. **A dónde lleva:** En éxito: destinoTrasLogin (ruta guardada o /dashboard), con replace.

#### Reintentar con Google

- **Qué botón es:** botón (Boton secundario, chico), definido en `frontend/web/src/components/Acceso/InicioConGoogle.tsx:202`
- **Qué hace:** Vuelve a intentar cargar Google y pedir el nonce.
- **Cuándo se ve o se bloquea:** Solo cuando estado === 'error' (falló el script de Google o el nonce por algo distinto de google_no_configurado). Sin estado deshabilitado propio.

**Recorrido de los datos**

1. **En la pantalla:** Clic → preparar() → estado 'cargando' («Cargando Google…») → si resulta, aparece el botón de Google; si falla de nuevo, vuelve el mensaje «No pudimos cargar el inicio con Google. Puedes entrar con tu correo y contraseña.» con este botón.
2. **Qué manda y a dónde:** GET {urlBase}/auth/google/nonce/ (= /api/auth/google/nonce/) con pedirNonceGoogle() + nueva carga del script de Google si había fallado
3. **Llamada `GET /api/auth/google/nonce/`**
   - **Capa compartida:** `pedirNonceGoogle()` en `shared/src/auth.ts:662`. Sale con `urlBase` + ruta y, si la ruta es privada, con `Authorization: Bearer`.
   - **Gateway** (`gateway/app/proxy.py`): ruta pública: no exige token. Le pone `X-Correlation-ID` y la reenvía tal cual a `auth`.
   - **Servicio `auth`:** `GoogleNonceView.get` en `services/auth/app/google_login.py:73`. [Paso a paso](backend.md#ruta-get-api-auth-google-nonce).
   - **Base de datos y otros:** borra y crea filas en `intento_google`.
   - **Respuesta:** 200 con `nonce`, `client_id` y `vence_en_segundos`, más la cookie.
4. **De vuelta en la pantalla:** la respuesta llega a la misma función del paso 1, que actualiza lo que se ve (éxito y error están descritos ahí).

#### aria-label «Mostrar contraseña» del campo «Contraseña de tu cuenta» (vinculación con Google)

- **Qué botón es:** botón de alternancia (aria-pressed), definido en `frontend/web/src/components/ui/Campo.tsx:93 (usado en InicioConGoogle.tsx:172)`
- **Qué hace:** Muestra u oculta la contraseña que se escribe para vincular la cuenta con Google.
- **Cuándo se ve o se bloquea:** Solo cuando el backend respondió code=vincular_google (vinculando = true); después no se vuelve a ocultar.

**Recorrido de los datos**

1. **En la pantalla:** Clic → alterna el type del input. La contraseña escrita viaja recién en el siguiente toque al botón de Google (POST /api/auth/google/ con password). El campo no está dentro de un form: Enter no envía nada.
2. **Termina en el navegador:** no llama al backend.

#### Crear una cuenta

- **Qué botón es:** enlace (Link), definido en `frontend/web/src/components/Acceso/InicioConGoogle.tsx:213`
- **Qué hace:** Lleva al registro cuando Google dice que no hay cuenta con ese correo.
- **Cuándo se ve o se bloquea:** Solo cuando el backend respondió code=completar_registro (sinCuenta = true). Se oculta al próximo intento con Google.

**Recorrido de los datos**

1. **En la pantalla:** Clic → navega a /registro.
2. **Termina en el navegador:** no llama al backend.
3. **A dónde lleva:** /registro

### Registro

- **Ruta de la web:** /registro
- **Archivo:** frontend/web/src/pages/register.tsx

**Archivos que arman esta pantalla:** `pages/register.tsx`, `pages/registersuccess.tsx`

**De dónde salen los datos**

| Dato o llamada | De dónde sale | Función que lo trae | Dónde se usa |
|---|---|---|---|
| POST `/api/auth/register/` | servicio `auth` · pública | `register()` · shared/src/auth.ts:163 | `pages/register.tsx:78` |

**Variables**

| Variable | Qué es | Valor inicial | Dónde se define | Quién la cambia |
|---|---|---|---|---|
| `nombre` | estado (useState) | "" | `pages/register.tsx:36` | `setNombre` en líneas 137 |
| `correo` | estado (useState) | "" | `pages/register.tsx:37` | `setCorreo` en líneas 153 |
| `password` | estado (useState) | "" | `pages/register.tsx:38` | `setPassword` en líneas 170 |
| `confirm` | estado (useState) | "" | `pages/register.tsx:39` | `setConfirm` en líneas 185 |
| `accepted` | estado (useState) | false | `pages/register.tsx:40` | `setAccepted` en líneas 199 |
| `loading` | estado (useState) | false | `pages/register.tsx:41` | `setLoading` en líneas 76, 103 |
| `success` | estado (useState) | false | `pages/register.tsx:42` | `setSuccess` en líneas 86 |
| `errores` | estado (useState) | {} | `pages/register.tsx:46` | `setErrores` en líneas 50, 70, 94 |
| `toast` | viene del hook o contexto `useToast` | lo entrega `useToast` | `pages/register.tsx:35` | la cambia `useToast` por dentro |
| `ORDEN_CAMPOS` | constante del archivo | ["nombre", "correo", "password", "confirmacion", "aceptaDatos"] | `pages/register.tsx:20` | fija en el código |
| `ID_CAMPO` | constante del archivo | (objeto; ver el código) | `pages/register.tsx:21` | fija en el código |

**Controles**

#### «Crear cuenta» / «Creando cuenta…»

- **Qué botón es:** envío de formulario (Boton type=submit), definido en `frontend/web/src/pages/register.tsx:217 (form onSubmit en :127)`
- **Qué hace:** Crea la cuenta. No inicia sesión: muestra la vista «Cuenta creada».
- **Cuándo se ve o se bloquea:** Siempre visible en /registro (bajo SoloInvitados). Deshabilitado con spinner mientras loading; además handleSubmit ignora un segundo envío.

**Recorrido de los datos**

1. **En la pantalla:** Clic → handleSubmit (:57) → validarRegistro() local (shared); si hay errores se muestran bajo cada campo, el foco va al primero y NO se envía. Si pasa: setLoading(true) → register(...) con nombre y correo recortados y la contraseña tal cual → setSuccess(true) → se ve «Cuenta creada» con RegisterSuccess. Error AuthError con campos → erroresRegistroDesdeServidor: errores bajo cada campo + foco al primero, y lo general en toast de error; AuthError sin campos → toast con el mensaje; sin red → toast «No se pudo conectar con el servidor. Intenta de nuevo en un momento.»; otro → toast «No se pudo crear la cuenta. Intenta de nuevo.».
2. **Qué manda y a dónde:** POST {urlBase}/auth/register/ (= /api/auth/register/, pública) con {nombre, email, password, acepta_datos}; función register() de frontend/shared/src/auth.ts:163
3. **Llamada `POST /api/auth/register/`**
   - **Capa compartida:** `register()` en `shared/src/auth.ts:163`. Sale con `urlBase` + ruta y, si la ruta es privada, con `Authorization: Bearer`.
   - **Gateway** (`gateway/app/proxy.py`): ruta pública: no exige token. Le pone `X-Correlation-ID` y la reenvía tal cual a `auth`.
   - **Servicio `auth`:** `RegisterView.post` en `services/auth/app/views.py:81`. [Paso a paso](backend.md#ruta-post-api-auth-register).
   - **Base de datos y otros:** crea filas en `organizacion` (si es titular) y en el modelo `User`.
   - **Respuesta:** 201 con el usuario creado, sin la contraseña. 400 con los errores por campo si la validación falla.
4. **De vuelta en la pantalla:** la respuesta llega a la misma función del paso 1, que actualiza lo que se ve (éxito y error están descritos ahí).
5. **A dónde lleva:** no navega (cambia a la vista de éxito dentro de /registro)

#### Casilla «Acepto los términos y condiciones y el uso de mis datos para calcular mi gasto.»

- **Qué botón es:** casilla (checkbox), definido en `frontend/web/src/pages/register.tsx:194`
- **Qué hace:** Marca la aceptación de términos; es requisito para registrarse.
- **Cuándo se ve o se bloquea:** Siempre visible. Nunca deshabilitada.

**Recorrido de los datos**

1. **En la pantalla:** Cambio → setAccepted + limpiarError('aceptaDatos'). Si se envía sin marcar, validarRegistro pone el error bajo la casilla (id acepta-datos-error) y el foco va a ella.
2. **Termina en el navegador:** no llama al backend. ninguna (viaja como acepta_datos en el POST de registro)

#### términos y condiciones

- **Qué botón es:** enlace (Link), definido en `frontend/web/src/pages/register.tsx:206`
- **Qué hace:** Debería abrir los términos, pero la ruta no existe.
- **Cuándo se ve o se bloquea:** Siempre visible. Enlace roto (ver notas).

**Recorrido de los datos**

1. **En la pantalla:** Clic → /terminos → Navigate a /dashboard → sin sesión → /login. Se pierde lo escrito en el formulario de registro. El enlace está dentro del <label> de la casilla.
2. **Termina en el navegador:** no llama al backend.
3. **A dónde lleva:** /terminos → no está en App.tsx: cae al comodín (App.tsx:159) que redirige a /dashboard y, sin sesión, RutaPrivada manda a /login (con state.desde='/dashboard').

#### aria-label «Mostrar contraseña» (campo «Contraseña»)

- **Qué botón es:** botón de alternancia (aria-pressed), definido en `frontend/web/src/components/ui/Campo.tsx:93 (usado en register.tsx:161)`
- **Qué hace:** Muestra u oculta la contraseña.
- **Cuándo se ve o se bloquea:** Siempre visible; cada campo tiene su propio estado.

**Recorrido de los datos**

1. **En la pantalla:** Clic → alterna type password/text e ícono.
2. **Termina en el navegador:** no llama al backend.

#### aria-label «Mostrar contraseña» (campo «Repite la contraseña»)

- **Qué botón es:** botón de alternancia (aria-pressed), definido en `frontend/web/src/components/ui/Campo.tsx:93 (usado en register.tsx:177)`
- **Qué hace:** Muestra u oculta la confirmación de la contraseña.
- **Cuándo se ve o se bloquea:** Siempre visible.

**Recorrido de los datos**

1. **En la pantalla:** Clic → alterna type password/text e ícono.
2. **Termina en el navegador:** no llama al backend.

#### «Inicia sesión» (pie: «¿Ya tienes cuenta? Inicia sesión»)

- **Qué botón es:** enlace (Link), definido en `frontend/web/src/pages/register.tsx:121`
- **Qué hace:** Lleva al login.
- **Cuándo se ve o se bloquea:** Visible solo en el formulario; la vista «Cuenta creada» no lleva pie.

**Recorrido de los datos**

1. **En la pantalla:** Clic → navega a /login.
2. **Termina en el navegador:** no llama al backend.
3. **A dónde lleva:** /login

#### Ir a iniciar sesión

- **Qué botón es:** enlace con forma de botón (BotonEnlace), definido en `frontend/web/src/pages/registersuccess.tsx:15`
- **Qué hace:** Tras crear la cuenta, lleva al login.
- **Cuándo se ve o se bloquea:** Solo después de un registro exitoso (success = true).

**Recorrido de los datos**

1. **En la pantalla:** Clic → navega a /login. El texto de arriba dice «Listo, {nombre}. Ya puedes iniciar sesión con tu correo y contraseña.» (o «Listo. …» si no hay nombre).
2. **Termina en el navegador:** no llama al backend.
3. **A dónde lleva:** /login

### Recuperar contraseña

- **Ruta de la web:** /recuperar-contrasena
- **Archivo:** frontend/web/src/pages/RecuperarContrasenaPage.tsx

**Archivos que arman esta pantalla:** `pages/RecuperarContrasenaPage.tsx`

**De dónde salen los datos**

| Dato o llamada | De dónde sale | Función que lo trae | Dónde se usa |
|---|---|---|---|
| POST `/api/auth/password-reset/` | servicio `auth` · pública | `solicitarRecuperacion()` · shared/src/auth.ts:607 | `App.tsx:84 la pasa por props (envuelta en `pedirEnlaceRecuperacion`)` |

**Variables**

| Variable | Qué es | Valor inicial | Dónde se define | Quién la cambia |
|---|---|---|---|---|
| `email` | estado (useState) | '' | `pages/RecuperarContrasenaPage.tsx:37` | `setEmail` en líneas 136 |
| `isSubmitted` | estado (useState) | false | `pages/RecuperarContrasenaPage.tsx:38` | `setIsSubmitted` en líneas 73, 103 |
| `isLoading` | estado (useState) | false | `pages/RecuperarContrasenaPage.tsx:39` | `setIsLoading` en líneas 69, 81 |
| `error` | estado (useState) | null | `pages/RecuperarContrasenaPage.tsx:40` | `setError` en líneas 49, 67, 79 |
| `errorCorreo` | estado (useState) | null | `pages/RecuperarContrasenaPage.tsx:43` | `setErrorCorreo` en líneas 50, 68, 137 |
| `onSolicitarRecuperacion` | props (`RecuperarContrasenaProps`) | las pasa el componente que lo monta | `pages/RecuperarContrasenaPage.tsx:10` | las cambia el componente padre |

**Controles**

#### «Enviar enlace» / «Enviando…»

- **Qué botón es:** envío de formulario (Boton type=submit), definido en `frontend/web/src/pages/RecuperarContrasenaPage.tsx:144 (form onSubmit en :117)`
- **Qué hace:** Pide al backend que mande el correo con el enlace para crear una contraseña nueva.
- **Cuándo se ve o se bloquea:** Siempre visible (ruta pública, funciona con o sin sesión). Deshabilitado mientras isLoading (el campo de correo también) y si no se pasa onSolicitarRecuperacion (en App.tsx siempre se pasa, así que el aviso «Esta función todavía no está disponible.» no aparece en la app real).

**Recorrido de los datos**

1. **En la pantalla:** Clic → handleSubmit (:55) → validarCorreo local; si falla, error en el campo y foco al campo, sin enviar. Si pasa: setIsLoading(true) → onSolicitarRecuperacion(email.trim()) → setIsSubmitted(true): se ve «Si hay una cuenta con <correo>, te enviamos un enlace para crear una contraseña nueva. Vence en 60 minutos. Si no llega, revisa la carpeta de spam.» (mensaje neutro, no confirma si la cuenta existe). Error: AuthError con campos.email → error bajo el campo; sin red → aviso rojo «No pudimos conectar con el servidor. Revisa tu conexión e inténtalo de nuevo.»; otro AuthError → su mensaje; resto → «No pudimos procesar la solicitud. Intenta de nuevo.».
2. **Qué manda y a dónde:** POST {urlBase}/auth/password-reset/ (= /api/auth/password-reset/, pública) con {email}; solicitarRecuperacion() de frontend/shared/src/auth.ts:607, conectada en App.tsx:45 (pedirEnlaceRecuperacion)
3. **Llamada `POST /api/auth/password-reset/`**
   - **Capa compartida:** `solicitarRecuperacion()` en `shared/src/auth.ts:607`. Sale con `urlBase` + ruta y, si la ruta es privada, con `Authorization: Bearer`.
   - **Gateway** (`gateway/app/proxy.py`): ruta pública: no exige token. Le pone `X-Correlation-ID` y la reenvía tal cual a `auth`.
   - **Servicio `auth`:** `SolicitudRecuperacionView.post` en `services/auth/app/views.py:236`. [Paso a paso](backend.md#ruta-post-api-auth-password-reset).
   - **Base de datos y otros:** lee el modelo `User`; envía un correo (`send_mail`).
   - **Respuesta:** 200 con el mensaje neutro «Si el correo está registrado, recibirás un enlace…». 400 si el correo falta o está mal escrito.
4. **De vuelta en la pantalla:** la respuesta llega a la misma función del paso 1, que actualiza lo que se ve (éxito y error están descritos ahí).
5. **A dónde lleva:** no navega (cambia a la vista «Revisa tu correo»)

#### Usar otro correo

- **Qué botón es:** botón (Boton secundario), definido en `frontend/web/src/pages/RecuperarContrasenaPage.tsx:103`
- **Qué hace:** Vuelve al formulario para pedir el enlace con otro correo.
- **Cuándo se ve o se bloquea:** Solo en la vista «Revisa tu correo», después de un envío exitoso.

**Recorrido de los datos**

1. **En la pantalla:** Clic → setIsSubmitted(false) → reaparece el formulario con el correo anterior todavía escrito.
2. **Termina en el navegador:** no llama al backend.

#### «Iniciar sesión» (pie: «¿Recordaste tu clave? Iniciar sesión»)

- **Qué botón es:** enlace (Link), definido en `frontend/web/src/pages/RecuperarContrasenaPage.tsx:87`
- **Qué hace:** Lleva al login.
- **Cuándo se ve o se bloquea:** Visible en el formulario y en la vista «Revisa tu correo».

**Recorrido de los datos**

1. **En la pantalla:** Clic → navega a /login.
2. **Termina en el navegador:** no llama al backend.
3. **A dónde lleva:** /login (con sesión activa, SoloInvitados redirige a /dashboard)

### Restablecer contraseña

- **Ruta de la web:** /restablecer-contrasena?token=…
- **Archivo:** frontend/web/src/pages/RestablecerContrasenaPage.tsx

**Archivos que arman esta pantalla:** `pages/RestablecerContrasenaPage.tsx`

**De dónde salen los datos**

| Dato o llamada | De dónde sale | Función que lo trae | Dónde se usa |
|---|---|---|---|
| parámetro `?token=` de la URL | la barra de direcciones (React Router) | — | `pages/RestablecerContrasenaPage.tsx:39` |
| POST `/api/auth/password-reset/confirm/` | servicio `auth` · pública | `restablecerContrasena()` · shared/src/auth.ts:622 | `App.tsx:88 la pasa por props (envuelta en `cambiarContrasena`)` |
| POST `/api/auth/change-password/` | servicio `auth` | `cambiarContrasena()` · shared/src/api/usuarios.ts:62 | `App.tsx:88 la pasa por props` |

**Variables**

| Variable | Qué es | Valor inicial | Dónde se define | Quién la cambia |
|---|---|---|---|---|
| `password` | estado (useState) | '' | `pages/RestablecerContrasenaPage.tsx:45` | `setPassword` en líneas 185 |
| `confirmPassword` | estado (useState) | '' | `pages/RestablecerContrasenaPage.tsx:46` | `setConfirmPassword` en líneas 201 |
| `estado` | estado (useState) | token ? 'formulario' : 'invalido' | `pages/RestablecerContrasenaPage.tsx:49` | `setEstado` en líneas 92 |
| `isLoading` | estado (useState) | false | `pages/RestablecerContrasenaPage.tsx:50` | `setIsLoading` en líneas 80, 105 |
| `errores` | estado (useState) | {} | `pages/RestablecerContrasenaPage.tsx:51` | `setErrores` en líneas 72, 94, 186, 202 |
| `errorGeneral` | estado (useState) | null | `pages/RestablecerContrasenaPage.tsx:52` | `setErrorGeneral` en líneas 73, 97, 100, 102 |
| `searchParams` | parámetros de la URL (useSearchParams) | claves leídas aquí: `?token=` | `pages/RestablecerContrasenaPage.tsx:39` | solo se lee |
| `toast` | viene del hook o contexto `useToast` | lo entrega `useToast` | `pages/RestablecerContrasenaPage.tsx:42` | la cambia `useToast` por dentro |
| `{ cerrarSesionLocal }` | viene del hook o contexto `useAuth` | lo entrega `useAuth` | `pages/RestablecerContrasenaPage.tsx:43` | la cambia `useAuth` por dentro |
| `ESTADO_POR_CODIGO` | constante del archivo | (objeto; ver el código) | `pages/RestablecerContrasenaPage.tsx:26` | fija en el código |
| `MENSAJE_EXITO` | constante del archivo | 'Contraseña actualizada. Inicia sesión con tu contraseña nueva.' | `pages/RestablecerContrasenaPage.tsx:32` | fija en el código |
| `onSubmitNewPassword` | props (`RestablecerContrasenaProps`) | las pasa el componente que lo monta | `pages/RestablecerContrasenaPage.tsx:12` | las cambia el componente padre |

**Controles**

#### «Cambiar contraseña» / «Guardando…»

- **Qué botón es:** envío de formulario (Boton type=submit), definido en `frontend/web/src/pages/RestablecerContrasenaPage.tsx:209 (form onSubmit en :166)`
- **Qué hace:** Cambia la contraseña usando el token del enlace del correo.
- **Cuándo se ve o se bloquea:** Solo si la URL trae ?token= (si no, se abre directo «Enlace inválido»). Deshabilitado mientras isLoading (los dos campos también) y si falta onSubmitNewPassword (en App.tsx siempre se pasa).

**Recorrido de los datos**

1. **En la pantalla:** Clic → handleSubmit (:62) → validarPassword local y que la confirmación coincida («Repite la contraseña.» / «Las contraseñas no coinciden.»); con error, foco al primer campo malo y no se envía. Si pasa: setIsLoading(true) → onSubmitNewPassword(password, token) → cerrarSesionLocal() (borra la sesión de este navegador sin llamar al backend) → toast de éxito «Contraseña actualizada. Inicia sesión con tu contraseña nueva.» → navigate('/login'). Error: code token_expirado → vista «Enlace vencido»; token_usado → «Enlace ya utilizado»; token_invalido → «Enlace inválido»; campos.password → error bajo «Nueva contraseña» y foco ahí; sin red → aviso «No pudimos conectar con el servidor. Revisa tu conexión e inténtalo de nuevo.»; otro AuthError → su mensaje; resto → «No pudimos cambiar la contraseña. Intenta de nuevo.». Ningún error toca la sesión.
2. **Qué manda y a dónde:** POST {urlBase}/auth/password-reset/confirm/ (= /api/auth/password-reset/confirm/, pública) con {token, password}; restablecerContrasena() de frontend/shared/src/auth.ts:622, conectada en App.tsx:51 (cambiarContrasena)
3. **Llamada `POST /api/auth/password-reset/confirm/`**
   - **Capa compartida:** `restablecerContrasena()` en `shared/src/auth.ts:622`. Sale con `urlBase` + ruta y, si la ruta es privada, con `Authorization: Bearer`.
   - **Gateway** (`gateway/app/proxy.py`): ruta pública: no exige token. Le pone `X-Correlation-ID` y la reenvía tal cual a `auth`.
   - **Servicio `auth`:** `ConfirmacionRecuperacionView.post` en `services/auth/app/views.py:285`. [Paso a paso](backend.md#ruta-post-api-auth-password-reset-confirm).
   - **Base de datos y otros:** actualiza el modelo `User`; crea una fila en `token_recuperacion_usado`.
   - **Respuesta:** 200 «Contraseña restablecida. Inicia sesión nuevamente.». 400 token inválido o contraseña que no cumple, 410 enlace vencido o ya usado, 503 si no se pudieron revocar las sesiones.
4. **De vuelta en la pantalla:** la respuesta llega a la misma función del paso 1, que actualiza lo que se ve (éxito y error están descritos ahí).
5. **A dónde lleva:** En éxito: /login (replace).

#### aria-label «Mostrar contraseña» (campo «Nueva contraseña»)

- **Qué botón es:** botón de alternancia (aria-pressed), definido en `frontend/web/src/components/ui/Campo.tsx:93 (usado en RestablecerContrasenaPage.tsx:176)`
- **Qué hace:** Muestra u oculta la contraseña nueva.
- **Cuándo se ve o se bloquea:** Deshabilitado mientras se envía (hereda disabled del campo).

**Recorrido de los datos**

1. **En la pantalla:** Clic → alterna type password/text.
2. **Termina en el navegador:** no llama al backend.

#### aria-label «Mostrar contraseña» (campo «Repite la contraseña»)

- **Qué botón es:** botón de alternancia (aria-pressed), definido en `frontend/web/src/components/ui/Campo.tsx:93 (usado en RestablecerContrasenaPage.tsx:193)`
- **Qué hace:** Muestra u oculta la confirmación.
- **Cuándo se ve o se bloquea:** Deshabilitado mientras se envía.

**Recorrido de los datos**

1. **En la pantalla:** Clic → alterna type password/text.
2. **Termina en el navegador:** no llama al backend.

#### «Pedir un enlace nuevo» (vistas «Enlace vencido» y «Enlace ya utilizado») / «Ir a recuperación» (vista «Enlace inválido»)

- **Qué botón es:** enlace con forma de botón (BotonEnlace), definido en `frontend/web/src/pages/RestablecerContrasenaPage.tsx:121, :138 y :154`
- **Qué hace:** Lleva a pedir otro enlace de recuperación.
- **Cuándo se ve o se bloquea:** Uno por vista: :121 con estado 'vencido', :138 con 'usado', :154 con 'invalido' (también cuando la URL no trae token).

**Recorrido de los datos**

1. **En la pantalla:** Clic → navega a /recuperar-contrasena.
2. **Termina en el navegador:** no llama al backend.
3. **A dónde lleva:** /recuperar-contrasena

#### Volver al inicio de sesión

- **Qué botón es:** enlace (Link), definido en `frontend/web/src/pages/RestablecerContrasenaPage.tsx:109`
- **Qué hace:** Lleva al login.
- **Cuándo se ve o se bloquea:** Visible en las cuatro vistas (formulario, vencido, usado, inválido).

**Recorrido de los datos**

1. **En la pantalla:** Clic → navega a /login.
2. **Termina en el navegador:** no llama al backend.
3. **A dónde lleva:** /login (con sesión activa, SoloInvitados redirige a /dashboard)

### Verificar correo

- **Ruta de la web:** /verificar-correo?token=…
- **Archivo:** frontend/web/src/pages/VerificarCorreoPage.tsx (conectada en frontend/web/src/components/VerificarCorreoConectado.tsx)

**Archivos que arman esta pantalla:** `pages/VerificarCorreoPage.tsx`, `components/VerificarCorreoConectado.tsx`

**De dónde salen los datos**

| Dato o llamada | De dónde sale | Función que lo trae | Dónde se usa |
|---|---|---|---|
| parámetro `?token=` de la URL | la barra de direcciones (React Router) | — | `pages/VerificarCorreoPage.tsx:120` |
| POST `/api/auth/email-verification/confirm/` | servicio `auth` · pública | `confirmarCorreo()` · shared/src/auth.ts:630 | `components/VerificarCorreoConectado.tsx:39` |
| GET `/api/usuarios/me/` | servicio `auth` | `getUsuarioActual()` · shared/src/api/usuarios.ts:27 | `components/VerificarCorreoConectado.tsx:29` |
| POST `/api/auth/email-verification/request/` | servicio `auth` | `reenviarVerificacion()` · shared/src/api/verificacionCorreo.ts:12 | `components/VerificarCorreoConectado.tsx:40` |
| POST `/api/auth/login/` | servicio `auth` · pública | `login()` · shared/src/auth.ts:156 | `App.tsx:93 la pasa por props` |

**Variables**

| Variable | Qué es | Valor inicial | Dónde se define | Quién la cambia |
|---|---|---|---|---|
| `enviando` | estado (useState) | false | `pages/VerificarCorreoPage.tsx:55` | `setEnviando` en líneas 72, 80 |
| `enviado` | estado (useState) | false | `pages/VerificarCorreoPage.tsx:56` | `setEnviado` en líneas 76 |
| `error` | estado (useState) | null | `pages/VerificarCorreoPage.tsx:57` | `setError` en líneas 73, 78 |
| `estado` | estado (useState) | token ? 'verificando' : 'invalido' | `pages/VerificarCorreoPage.tsx:123` | `setEstado` en líneas 131, 136, 140, 143, 149, 159 |
| `errorGeneral` | estado (useState) | null | `pages/VerificarCorreoPage.tsx:124` | `setErrorGeneral` en líneas 132, 142, 146, 158 |
| `tokenEnviado` | referencia (useRef) | null | `pages/VerificarCorreoPage.tsx:127` | `.current` asignado en líneas 162 |
| `searchParams` | parámetros de la URL (useSearchParams) | claves leídas aquí: `?token=` | `pages/VerificarCorreoPage.tsx:120` | solo se lee |
| `ESTADO_POR_CODIGO` | constante del archivo | (objeto; ver el código) | `pages/VerificarCorreoPage.tsx:29` | fija en el código |
| `onConfirmar, onReenviar, haySesion, onVerificado` | props (`VerificarCorreoProps`) | las pasa el componente que lo monta | `pages/VerificarCorreoPage.tsx:9` | las cambia el componente padre |
| `onReenviar, haySesion` | props (`ReenviarProps`) | las pasa el componente que lo monta | `pages/VerificarCorreoPage.tsx:49` | las cambia el componente padre |
| `icono, texto, children` | props (`ResultadoProps`) | las pasa el componente que lo monta | `pages/VerificarCorreoPage.tsx:98` | las cambia el componente padre |
| `usuarioActual` | referencia (useRef) | usuario | `components/VerificarCorreoConectado.tsx:21` | `.current` asignado en líneas 23 |
| `{ usuario, capturarSesion, actualizarUsuario }` | viene del hook o contexto `useAuth` | lo entrega `useAuth` | `components/VerificarCorreoConectado.tsx:17` | la cambia `useAuth` por dentro |

**Controles**

#### «Reenviar enlace» / «Enviando…»

- **Qué botón es:** botón (Boton, ancho), definido en `frontend/web/src/pages/VerificarCorreoPage.tsx:91`
- **Qué hace:** Pide un enlace de verificación nuevo para el correo de la sesión abierta.
- **Cuándo se ve o se bloquea:** En las vistas «Enlace vencido», «Enlace ya utilizado» y «Enlace inválido», y solo si hay un access token guardado en el navegador (haySesionParaReenvio: no revisa si está vigente). Deshabilitado mientras envía o si falta onReenviar (en la app siempre se pasa).

**Recorrido de los datos**

1. **En la pantalla:** Clic → reenviar() (:70) → setEnviando(true) → onReenviar() → setEnviado(true): el botón se reemplaza por «Te enviamos un enlace nuevo. Revisa tu correo y úsalo apenas llegue.». Error (aviso rojo sobre el botón): 429 → «Pediste demasiados enlaces. Espera un minuto antes de intentar de nuevo (máximo 5 por hora).»; 401 → «Tu sesión expiró. Inicia sesión e inténtalo de nuevo.»; sin red → «No pudimos conectar con el servidor. Revisa tu conexión e inténtalo de nuevo.»; resto → «No pudimos enviar el enlace. Inténtalo de nuevo.». Como va por pedir(), un 401 primero intenta renovar el token y, si no se puede, puede disparar además el manejador de sesión expirada del AuthContext (toast info «Tu sesión expiró. Inicia sesión de nuevo.» y sesión a anónimo).
2. **Qué manda y a dónde:** POST {urlBase}/auth/email-verification/request/ (= /api/auth/email-verification/request/, NO es ruta pública del gateway: exige Authorization Bearer; cuerpo {}) con reenviarVerificacion() de frontend/shared/src/api/verificacionCorreo.ts:12, que usa pedir()
3. **Llamada `POST /api/auth/email-verification/request/`**
   - **Capa compartida:** `solicitarCambioCorreo()` en `shared/src/api/cambioCorreo.ts:22`; `reenviarVerificacion()` en `shared/src/api/verificacionCorreo.ts:12`. Sale con `urlBase` + ruta y, si la ruta es privada, con `Authorization: Bearer`.
   - **Gateway** (`gateway/app/proxy.py`): valida el token (firma, vencimiento y que la sesión siga activa); si no sirve responde 401 y no pasa. Quita el token, pone `X-Usuario-Id`, `X-Organizacion-Id`, `X-Rol`, `X-Sesion-Id` y `X-Correlation-ID`, y la reenvía a `auth`.
   - **Servicio `auth`:** `SolicitudVerificacionView.post` en `services/auth/app/verificacion_correo_api.py:44`. [Paso a paso](backend.md#ruta-post-api-auth-email-verification-request).
   - **Base de datos y otros:** lee el modelo `User`; crea una fila en `solicitud_verificacion_correo`; envía un correo.
   - **Respuesta:** 200 «Se envió el enlace de verificación.». Un error de negocio sale con su código, y 503 si el correo no se pudo enviar.
4. **De vuelta en la pantalla:** la respuesta llega a la misma función del paso 1, que actualiza lo que se ve (éxito y error están descritos ahí).

#### Inicia sesión para pedir un enlace nuevo

- **Qué botón es:** enlace con forma de botón (BotonEnlace), definido en `frontend/web/src/pages/VerificarCorreoPage.tsx:60`
- **Qué hace:** Manda al login cuando no hay sesión para poder reenviar.
- **Cuándo se ve o se bloquea:** En las vistas vencido / usado / inválido cuando NO hay access token guardado. Reemplaza a «Reenviar enlace».

**Recorrido de los datos**

1. **En la pantalla:** Clic → navega a /login. No vuelve sola a /verificar-correo después de entrar (no se pasa state.desde).
2. **Termina en el navegador:** no llama al backend.
3. **A dónde lleva:** /login

#### Reintentar

- **Qué botón es:** botón (Boton, ancho), definido en `frontend/web/src/pages/VerificarCorreoPage.tsx:239`
- **Qué hace:** Vuelve a confirmar el mismo token cuando la verificación falló por red o por un error del servidor.
- **Cuándo se ve o se bloquea:** Solo en la vista de error genérico (estado 'error') y si existe onConfirmar (en la app siempre). No tiene estado de carga propio: la pantalla pasa a «Verificando…».

**Recorrido de los datos**

1. **En la pantalla:** Clic → confirmar() (:129) → vista «Verificando tu correo» → éxito: «Correo verificado» y onVerificado → releerUsuario (VerificarCorreoConectado.tsx:26) → actualizarUsuario en AuthContext (si falla la lectura no se avisa). Error con code: token_expirado → «Enlace vencido», token_usado → «Enlace ya utilizado», token_invalido → «Enlace inválido», correo_no_disponible → «Correo no disponible»; sin red u otro → se queda en «No pudimos verificar tu correo» con el mensaje. La misma llamada se hace sola al abrir la página (useEffect :154), una vez por token.
2. **Qué manda y a dónde:** POST {urlBase}/auth/email-verification/confirm/ (= /api/auth/email-verification/confirm/, pública) con {token}; confirmarCorreo() de frontend/shared/src/auth.ts:630. En éxito y con access token guardado: GET /api/usuarios/me/ (getUsuarioActual) para refrescar el usuario.
3. **Llamada `POST /api/auth/email-verification/confirm/`**
   - **Capa compartida:** `confirmarCorreo()` en `shared/src/auth.ts:630`. Sale con `urlBase` + ruta y, si la ruta es privada, con `Authorization: Bearer`.
   - **Gateway** (`gateway/app/proxy.py`): ruta pública: no exige token. Le pone `X-Correlation-ID` y la reenvía tal cual a `auth`.
   - **Servicio `auth`:** `ConfirmacionVerificacionView.post` en `services/auth/app/verificacion_correo_api.py:59`. [Paso a paso](backend.md#ruta-post-api-auth-email-verification-confirm).
   - **Base de datos y otros:** lee `solicitud_verificacion_correo`; actualiza el modelo `User`.
   - **Respuesta:** 200 «Correo verificado.». 400 si el token es inválido, está revocado o ya se consumió.
4. **Llamada `GET /api/usuarios/me/`**
   - **Capa compartida:** `getUsuarioActual()` en `shared/src/api/usuarios.ts:27`. Sale con `urlBase` + ruta y, si la ruta es privada, con `Authorization: Bearer`.
   - **Gateway** (`gateway/app/proxy.py`): valida el token (firma, vencimiento y que la sesión siga activa); si no sirve responde 401 y no pasa. Quita el token, pone `X-Usuario-Id`, `X-Organizacion-Id`, `X-Rol`, `X-Sesion-Id` y `X-Correlation-ID`, y la reenvía a `auth`.
   - **Servicio `auth`:** `UsuarioActualView.get` en `services/auth/app/views.py:331`. [Paso a paso](backend.md#ruta-get-api-usuarios-me).
   - **Base de datos y otros:** lee el modelo `User`.
   - **Respuesta:** 200 con el usuario actual (`UsuarioActualSerializer`) y `Cache-Control: no-store`.
5. **De vuelta en la pantalla:** la respuesta llega a la misma función del paso 1, que actualiza lo que se ve (éxito y error están descritos ahí).

#### «Ir al panel» (con sesión) / «Iniciar sesión» (sin sesión)

- **Qué botón es:** enlace con forma de botón (BotonEnlace), definido en `frontend/web/src/pages/VerificarCorreoPage.tsx:185 y :187`
- **Qué hace:** Salida después de verificar el correo.
- **Cuándo se ve o se bloquea:** Solo en la vista «Correo verificado». Cuál de los dos se ve depende de haySesionParaReenvio().

**Recorrido de los datos**

1. **En la pantalla:** Clic → navega. Con un token guardado pero vencido, «Ir al panel» termina en /login por RutaPrivada.
2. **Termina en el navegador:** no llama al backend.
3. **A dónde lleva:** /dashboard si hay access token guardado; /login si no.

#### Volver al inicio de sesión

- **Qué botón es:** enlace (Link), definido en `frontend/web/src/pages/VerificarCorreoPage.tsx:166`
- **Qué hace:** Lleva al login.
- **Cuándo se ve o se bloquea:** Visible en todas las vistas de la pantalla. La vista «Correo no disponible» y la de «Verificando tu correo» no tienen ningún otro control (aparte del logo).

**Recorrido de los datos**

1. **En la pantalla:** Clic → navega a /login.
2. **Termina en el navegador:** no llama al backend.
3. **A dónde lleva:** /login (con sesión activa, SoloInvitados redirige a /dashboard)

### Marco de las pantallas de acceso (PantallaAcceso)

- **Ruta de la web:** global en las pantallas sin AppLayout: /login, /registro, /recuperar-contrasena, /restablecer-contrasena, /verificar-correo
- **Archivo:** frontend/web/src/components/layout/PantallaAcceso.tsx

**Archivos que arman esta pantalla:** `components/layout/PantallaAcceso.tsx`

**De dónde salen los datos**

No llama al backend ni lee la URL o el almacenamiento por su cuenta: trabaja con lo que le pasan por props o por contexto (ver Variables).

**Variables**

| Variable | Qué es | Valor inicial | Dónde se define | Quién la cambia |
|---|---|---|---|---|
| `titulo, descripcion, children, pie` | props (`PantallaAccesoProps`) | las pasa el componente que lo monta | `components/layout/PantallaAcceso.tsx:6` | las cambia el componente padre |

**Controles**

#### aria-label «Ojo al Gasto» (logo grande con texto «Ojo al Gasto · Tus suscripciones, a la vista»)

- **Qué botón es:** enlace (Link, componente Marca), definido en `frontend/web/src/components/layout/Marca.tsx:47 (usado en PantallaAcceso.tsx:25 con a="/login")`
- **Qué hace:** Lleva al login.
- **Cuándo se ve o se bloquea:** Siempre visible arriba de la tarjeta.

**Recorrido de los datos**

1. **En la pantalla:** Clic → navega a /login.
2. **Termina en el navegador:** no llama al backend.
3. **A dónde lleva:** /login (con sesión activa, SoloInvitados redirige a /dashboard)

### Barra superior (armazón de las páginas privadas)

- **Ruta de la web:** global en las páginas privadas que usan AppLayout
- **Archivo:** frontend/web/src/components/layout/BarraSuperior.tsx (montada por frontend/web/src/components/layout/AppLayout.tsx)

**Archivos que arman esta pantalla:** `components/layout/BarraSuperior.tsx`, `components/Spinner.tsx`

**De dónde salen los datos**

| Dato o llamada | De dónde sale | Función que lo trae | Dónde se usa |
|---|---|---|---|
| parámetro `?q=` de la URL | la barra de direcciones (React Router) | — | `components/layout/BarraSuperior.tsx:36` |

**Variables**

| Variable | Qué es | Valor inicial | Dónde se define | Quién la cambia |
|---|---|---|---|---|
| `busqueda` | estado (useState) | parametros.get('q') ?? '' | `components/layout/BarraSuperior.tsx:37` | `setBusqueda` en líneas 46, 66 |
| `parametros` | parámetros de la URL (useSearchParams) | claves leídas aquí: `?q=` | `components/layout/BarraSuperior.tsx:36` | solo se lee |
| `location` | ubicación (useLocation) | ruta, query y `state` de la navegación actual | `components/layout/BarraSuperior.tsx:35` | cambia al navegar |
| `pendientes` | viene del hook o contexto `useContadorAlertas` | lo entrega `useContadorAlertas` | `components/layout/BarraSuperior.tsx:41` | la cambia `useContadorAlertas` por dentro |
| `nombreUsuario, plan, alCerrarSesion, cerrandoSesion` | props (`BarraSuperiorProps`) | las pasa el componente que lo monta | `components/layout/BarraSuperior.tsx:10` | las cambia el componente padre |
| `size, etiqueta, decorativo` | props (`Props`) | las pasa el componente que lo monta | `components/Spinner.tsx:3` | las cambia el componente padre |

**Controles**

#### aria-label «Ojo al Gasto» (logo con texto)

- **Qué botón es:** enlace (Link, componente Marca), definido en `frontend/web/src/components/layout/Marca.tsx:47 (usado en BarraSuperior.tsx:76, destino por defecto /home)`
- **Qué hace:** Lleva a Inicio.
- **Cuándo se ve o se bloquea:** Siempre visible: BarraSuperior.module.css no la esconde en ningún ancho (en ≤900 px la barra solo se reordena).

**Recorrido de los datos**

1. **En la pantalla:** Clic → navega a /home.
2. **Termina en el navegador:** no llama al backend.
3. **A dónde lleva:** /home

#### Buscador: aria-label y placeholder «Buscar una suscripción»

- **Qué botón es:** formulario de búsqueda (role=search; se envía con Enter, no tiene botón), definido en `frontend/web/src/components/layout/BarraSuperior.tsx:79 (form) y :81 (input)`
- **Qué hace:** Busca suscripciones dejando la consulta en la URL (/home?q=…).
- **Cuándo se ve o se bloquea:** Siempre visible en la barra (en ≤900 px baja a una segunda línea a todo el ancho). Nunca deshabilitado.

**Recorrido de los datos**

1. **En la pantalla:** Escribir → alEscribir (:65): si ya estás en /home, navigate con replace en cada tecla (filtra mientras escribes); en otra página solo guarda el texto. Enter → enviar (:60) → navigate a /home?q=texto recortado (sin replace). Si la URL cambia por fuera, el cuadro se sincroniza con ?q=.
2. **Termina en el navegador:** no llama al backend. ninguna en este componente (la página Inicio lee ?q=; qué pide ella no es parte de esta área)
3. **A dónde lleva:** /home?q=<texto> (o /home si queda vacío). Estando ya en /home conserva los demás parámetros (filtros, orden).

#### aria-label «Alertas» (campana; title «Alertas» o «Alertas · 1 alerta sin leer» / «Alertas · N alertas sin leer»; globo con el número o «9+»)

- **Qué botón es:** enlace (Link), definido en `frontend/web/src/components/layout/BarraSuperior.tsx:95`
- **Qué hace:** Abre el Centro de alertas.
- **Cuándo se ve o se bloquea:** Siempre visible. El globo solo aparece con pendientes > 0; null (todavía no se sabe) se muestra como cero.

**Recorrido de los datos**

1. **En la pantalla:** Clic → navega a /alertas. Si el contador falla, se queda el último número conocido (sin mensaje).
2. **Qué manda y a dónde:** ninguna al hacer clic. El número viene de GET {urlBase}/alertas/contador/ (= /api/alertas/contador/, servicio notifications) con getContadorAlertas() (frontend/shared/src/api/alertas.ts:62), que ContadorAlertasProvider pide al montar y cada vez que la pestaña vuelve a estar visible.
3. **Llamada `GET /api/alertas/contador/`**
   - **Capa compartida:** `getContadorAlertas()` en `shared/src/api/alertas.ts:62`. Sale con `urlBase` + ruta y, si la ruta es privada, con `Authorization: Bearer`.
   - **Gateway** (`gateway/app/proxy.py`): valida el token (firma, vencimiento y que la sesión siga activa); si no sirve responde 401 y no pasa. Quita el token, pone `X-Usuario-Id`, `X-Organizacion-Id`, `X-Rol`, `X-Sesion-Id` y `X-Correlation-ID`, y la reenvía a `notifications`.
   - **Servicio `notifications`:** `AlertaViewSet.contador` en `services/notifications/notifications/views.py:140`. [Paso a paso](backend.md#ruta-get-api-alertas-contador).
   - **Base de datos y otros:** lee `alerta`.
   - **Respuesta:** 200 con `pendientes` y `total`; es lo que muestra la campana.
4. **De vuelta en la pantalla:** la respuesta llega a la misma función del paso 1, que actualiza lo que se ve (éxito y error están descritos ahí).
5. **A dónde lleva:** /alertas

#### Nombre del usuario + plan («Plan Gratuito» / «Plan Premium») con avatar de iniciales; sin datos: «Usuario · Plan Gratuito»

- **Qué botón es:** enlace (NavLink), definido en `frontend/web/src/components/layout/BarraSuperior.tsx:115`
- **Qué hace:** Abre el Perfil.
- **Cuándo se ve o se bloquea:** Siempre visible. En pantallas de 1100 px o menos se esconde el texto (nombre y plan) y queda solo el avatar, sin aria-label propio. Muestra los textos de relleno mientras /usuarios/me/ no responde o si falló.

**Recorrido de los datos**

1. **En la pantalla:** Clic → navega a /perfil; se marca como activo (clase usuarioActivo) cuando estás en /perfil.
2. **Qué manda y a dónde:** ninguna al hacer clic. Los datos vienen de GET /api/usuarios/me/ (AuthContext.cargarUsuario).
3. **Llamada `GET /api/usuarios/me/`**
   - **Capa compartida:** `getUsuarioActual()` en `shared/src/api/usuarios.ts:27`. Sale con `urlBase` + ruta y, si la ruta es privada, con `Authorization: Bearer`.
   - **Gateway** (`gateway/app/proxy.py`): valida el token (firma, vencimiento y que la sesión siga activa); si no sirve responde 401 y no pasa. Quita el token, pone `X-Usuario-Id`, `X-Organizacion-Id`, `X-Rol`, `X-Sesion-Id` y `X-Correlation-ID`, y la reenvía a `auth`.
   - **Servicio `auth`:** `UsuarioActualView.get` en `services/auth/app/views.py:331`. [Paso a paso](backend.md#ruta-get-api-usuarios-me).
   - **Base de datos y otros:** lee el modelo `User`.
   - **Respuesta:** 200 con el usuario actual (`UsuarioActualSerializer`) y `Cache-Control: no-store`.
4. **De vuelta en la pantalla:** la respuesta llega a la misma función del paso 1, que actualiza lo que se ve (éxito y error están descritos ahí).
5. **A dónde lleva:** /perfil

#### «Cerrar sesión» (title y texto solo para lector de pantalla; ícono de salida) / «Cerrando sesión…» con spinner

- **Qué botón es:** botón, definido en `frontend/web/src/components/layout/BarraSuperior.tsx:126 (manejador en AppLayout.tsx:46)`
- **Qué hace:** Revoca la sesión en el backend, borra los tokens locales y manda al login.
- **Cuándo se ve o se bloquea:** Siempre visible. Deshabilitado mientras cerrandoSesion (evita doble revocación); no se vuelve a habilitar porque la pantalla se desmonta.

**Recorrido de los datos**

1. **En la pantalla:** Clic → manejarCerrarSesion (AppLayout.tsx:46) → setCerrandoSesion(true) → AuthContext.cerrarSesion (:306): revocarSesion() → logout() local SIEMPRE → quedarAnonimo(). Si el servidor confirmó (2xx): toast info «Cerraste sesión.»; si no (sin red, timeout, 401/403/404/5xx): toast de error «Cerraste sesión en este equipo, pero no pudimos confirmarlo con el servidor.». En ambos casos navigate('/login'). Las otras pestañas quedan anónimas por el evento storage.
2. **Qué manda y a dónde:** POST {urlBase}/auth/logout/ (= /api/auth/logout/, ruta pública del gateway: la sesión la identifica el refresh del cuerpo) con {refresh_token} y Authorization Bearer solo si el access sigue vigente; revocarSesion() de frontend/shared/src/auth.ts:570 (fetch directo con tiempo máximo, no usa pedir()). Si no hay refresh token guardado no se llama a nada y cuenta como revocada.
3. **Llamada `POST /api/auth/logout/`**
   - **Capa compartida:** `revocarSesion()` en `shared/src/auth.ts:570`. Sale con `urlBase` + ruta y, si la ruta es privada, con `Authorization: Bearer`.
   - **Gateway** (`gateway/app/proxy.py`): ruta pública: no exige token. Le pone `X-Correlation-ID` y la reenvía tal cual a `auth`.
   - **Servicio `auth`:** `LogoutView.post` en `services/auth/app/sesiones.py:106`. [Paso a paso](backend.md#ruta-post-api-auth-logout).
   - **Base de datos y otros:** lee el modelo `User`; actualiza `sesion`.
   - **Respuesta:** 204 sin cuerpo. 401 si el token de renovación no sirve (no se cierra nada), 503 si Redis no responde.
4. **De vuelta en la pantalla:** la respuesta llega a la misma función del paso 1, que actualiza lo que se ve (éxito y error están descritos ahí).
5. **A dónde lleva:** /login (replace)

### Barra lateral (menú principal)

- **Ruta de la web:** global en las páginas privadas que usan AppLayout
- **Archivo:** frontend/web/src/components/layout/BarraLateral.tsx

**Archivos que arman esta pantalla:** `components/layout/BarraLateral.tsx`

**De dónde salen los datos**

No llama al backend ni lee la URL o el almacenamiento por su cuenta: trabaja con lo que le pasan por props o por contexto (ver Variables).

**Variables**

| Variable | Qué es | Valor inicial | Dónde se define | Quién la cambia |
|---|---|---|---|---|
| `DESTINOS` | constante del archivo | (lista; ver el código) | `components/layout/BarraLateral.tsx:15` | fija en el código |

**Controles**

#### aria-label «Ojo al Gasto» (ícono del ojo, sin texto)

- **Qué botón es:** enlace (NavLink), definido en `frontend/web/src/components/layout/BarraLateral.tsx:33`
- **Qué hace:** Lleva a Inicio.
- **Cuándo se ve o se bloquea:** Visible en pantallas de más de 900 px. En 900 px o menos se esconde (BarraLateral.module.css:156-158, display: none).

**Recorrido de los datos**

1. **En la pantalla:** Clic → navega a /home.
2. **Termina en el navegador:** no llama al backend.
3. **A dónde lleva:** /home

#### Inicio

- **Qué botón es:** enlace de menú (NavLink), definido en `frontend/web/src/components/layout/BarraLateral.tsx:39 (definido en DESTINOS :16)`
- **Qué hace:** Abre Inicio.
- **Cuándo se ve o se bloquea:** Siempre visible. En 900 px o menos el riel pasa a barra fija abajo.

**Recorrido de los datos**

1. **En la pantalla:** Clic → navega; el ítem toma la clase activo. RutaPrivada revisa en cada cambio de ruta que el token siga vigente; si venció, toast info «Tu sesión expiró. Inicia sesión de nuevo.» y redirige a /login guardando la ruta en state.desde.
2. **Termina en el navegador:** no llama al backend.
3. **A dónde lleva:** /home

#### Panel

- **Qué botón es:** enlace de menú (NavLink), definido en `frontend/web/src/components/layout/BarraLateral.tsx:39 (DESTINOS :17)`
- **Qué hace:** Abre el Panel.
- **Cuándo se ve o se bloquea:** Siempre visible.

**Recorrido de los datos**

1. **En la pantalla:** Clic → navega; ítem activo.
2. **Termina en el navegador:** no llama al backend.
3. **A dónde lleva:** /dashboard

#### Calendario

- **Qué botón es:** enlace de menú (NavLink), definido en `frontend/web/src/components/layout/BarraLateral.tsx:39 (DESTINOS :18)`
- **Qué hace:** Abre el Calendario.
- **Cuándo se ve o se bloquea:** Siempre visible.

**Recorrido de los datos**

1. **En la pantalla:** Clic → navega; ítem activo.
2. **Termina en el navegador:** no llama al backend.
3. **A dónde lleva:** /calendario

#### Consejos

- **Qué botón es:** enlace de menú (NavLink), definido en `frontend/web/src/components/layout/BarraLateral.tsx:39 (DESTINOS :19)`
- **Qué hace:** Abre Recomendaciones.
- **Cuándo se ve o se bloquea:** Siempre visible.

**Recorrido de los datos**

1. **En la pantalla:** Clic → navega; ítem activo. La ruta muestra RecomendacionesPage porque RECOMENDACIONES_DISPONIBLES es true (frontend/shared/src/api/recomendaciones.ts:8); si fuera false, ProximamentePage (App.tsx:121).
2. **Termina en el navegador:** no llama al backend.
3. **A dónde lleva:** /recomendaciones

#### Asistente

- **Qué botón es:** enlace de menú (NavLink), definido en `frontend/web/src/components/layout/BarraLateral.tsx:39 (DESTINOS :20)`
- **Qué hace:** Abre el chat con el asistente.
- **Cuándo se ve o se bloquea:** Siempre visible (el menú no revisa plan ni permisos).

**Recorrido de los datos**

1. **En la pantalla:** Clic → navega; ítem activo.
2. **Termina en el navegador:** no llama al backend.
3. **A dónde lleva:** /asistente

#### Cuentas

- **Qué botón es:** enlace de menú (NavLink), definido en `frontend/web/src/components/layout/BarraLateral.tsx:39 (DESTINOS :21)`
- **Qué hace:** Abre Cuentas conectadas.
- **Cuándo se ve o se bloquea:** Siempre visible.

**Recorrido de los datos**

1. **En la pantalla:** Clic → navega; ítem activo.
2. **Termina en el navegador:** no llama al backend.
3. **A dónde lleva:** /cuentas

#### Informes

- **Qué botón es:** enlace de menú (NavLink), definido en `frontend/web/src/components/layout/BarraLateral.tsx:39 (DESTINOS :22)`
- **Qué hace:** Abre Informes.
- **Cuándo se ve o se bloquea:** Siempre visible.

**Recorrido de los datos**

1. **En la pantalla:** Clic → navega; ítem activo.
2. **Termina en el navegador:** no llama al backend.
3. **A dónde lleva:** /informes

#### Ajustes

- **Qué botón es:** enlace de menú (NavLink), definido en `frontend/web/src/components/layout/BarraLateral.tsx:39 (DESTINOS :23)`
- **Qué hace:** Abre Configuración.
- **Cuándo se ve o se bloquea:** Siempre visible.

**Recorrido de los datos**

1. **En la pantalla:** Clic → navega; ítem activo (NavLink sin `end`: también queda activo en /configuracion/historial-accesos).
2. **Termina en el navegador:** no llama al backend.
3. **A dónde lleva:** /configuracion

### Notificaciones (toasts)

- **Ruta de la web:** global
- **Archivo:** frontend/web/src/components/ToastContainer.tsx (estado en frontend/web/src/context/ToastContext.tsx)

**Archivos que arman esta pantalla:** `components/ToastContainer.tsx`

**De dónde salen los datos**

No llama al backend ni lee la URL o el almacenamiento por su cuenta: trabaja con lo que le pasan por props o por contexto (ver Variables).

**Variables**

| Variable | Qué es | Valor inicial | Dónde se define | Quién la cambia |
|---|---|---|---|---|
| `ICONOS` | constante del archivo | (objeto; ver el código) | `components/ToastContainer.tsx:11` | fija en el código |
| `toasts, alCerrar` | props (`Props`) | las pasa el componente que lo monta | `components/ToastContainer.tsx:17` | las cambia el componente padre |

**Controles**

#### aria-label «Cerrar notificación» (ícono X)

- **Qué botón es:** botón, definido en `frontend/web/src/components/ToastContainer.tsx:38`
- **Qué hace:** Cierra ese toast antes de que se vaya solo.
- **Cuándo se ve o se bloquea:** Uno por cada toast visible (error, éxito o info). Cada toast se cierra solo a los 5 segundos y se muestran como máximo 4 a la vez. Los toasts no tienen ningún otro botón de acción.

**Recorrido de los datos**

1. **En la pantalla:** Clic → alCerrar(id) → ToastContext.cerrar (:34): cancela el temporizador y saca el toast de la lista.
2. **Termina en el navegador:** no llama al backend.

### Modal (componente común)

- **Ruta de la web:** global: cualquier página que abra un Modal
- **Archivo:** frontend/web/src/components/ui/Modal.tsx

**Archivos que arman esta pantalla:** `components/ui/Modal.tsx`

**De dónde salen los datos**

No llama al backend ni lee la URL o el almacenamiento por su cuenta: trabaja con lo que le pasan por props o por contexto (ver Variables).

**Variables**

| Variable | Qué es | Valor inicial | Dónde se define | Quién la cambia |
|---|---|---|---|---|
| `abridor` | estado (useState) | () => (document.activeElement instanceof HTMLElement ? docu… | `components/ui/Modal.tsx:75` | no tiene función para cambiarla |
| `panel` | referencia (useRef) | null | `components/ui/Modal.tsx:62` | no se asigna aquí (la llena React o un hijo) |
| `cerrar` | referencia (useRef) | alCerrar | `components/ui/Modal.tsx:69` | `.current` asignado en líneas 70 |
| `ENFOCABLES` | constante del archivo | (lista; ver el código) | `components/ui/Modal.tsx:16` | fija en el código |
| `titulo, descripcion, alCerrar, children, tipo, ancho` | props (`ModalProps`) | las pasa el componente que lo monta | `components/ui/Modal.tsx:5` | las cambia el componente padre |

**Controles**

#### aria-label «Cerrar» (ícono X en la cabecera)

- **Qué botón es:** botón, definido en `frontend/web/src/components/ui/Modal.tsx:148`
- **Qué hace:** Cierra el modal.
- **Cuándo se ve o se bloquea:** Presente en todo modal, de tipo 'dialogo' y 'alerta'. Nunca deshabilitado.

**Recorrido de los datos**

1. **En la pantalla:** Clic → cerrar.current() = alCerrar del padre → el modal se desmonta, se restaura el scroll del body y el foco vuelve al elemento que lo abrió (si sigue en la página).
2. **Termina en el navegador:** no llama al backend. ninguna (lo que pase al cerrar lo decide el alCerrar de quien abre el modal)

#### Fondo oscuro del modal (sin etiqueta) y tecla Escape

- **Qué botón es:** clic en el fondo (onMouseDown) y atajo de teclado, definido en `frontend/web/src/components/ui/Modal.tsx:124 (fondo) y :86 (Escape)`
- **Qué hace:** Cierra el modal sin usar la X.
- **Cuándo se ve o se bloquea:** El clic en el fondo solo cierra con tipo 'dialogo'; en 'alerta' (confirmaciones destructivas) no. Escape cierra en ambos tipos.

**Recorrido de los datos**

1. **En la pantalla:** Mousedown directamente sobre el fondo → alCerrar. Escape → alCerrar, solo en el modal de más arriba si hay varios abiertos. Tab y Shift+Tab quedan atrapados dentro del panel.
2. **Termina en el navegador:** no llama al backend.

### Estado de carga de catálogos (componente común dentro de los formularios de suscripción)

- **Ruta de la web:** global dentro de las rutas privadas: se dibuja en NuevaSuscripcionForm y EditarSuscripcionForm
- **Archivo:** frontend/web/src/context/CatalogosContext.tsx

**Archivos que arman esta pantalla:** `context/CatalogosContext.tsx`

**De dónde salen los datos**

| Dato o llamada | De dónde sale | Función que lo trae | Dónde se usa |
|---|---|---|---|
| GET `/api/catalogos/suscripciones/` | servicio `subscriptions` | `getCatalogosSuscripciones()` · shared/src/api/catalogos.ts:19 | `context/CatalogosContext.tsx:27` |

**Variables**

| Variable | Qué es | Valor inicial | Dónde se define | Quién la cambia |
|---|---|---|---|---|
| `datos` | estado (useState) | null | `context/CatalogosContext.tsx:19` | `setDatos` en líneas 28 |
| `cargando` | estado (useState) | true | `context/CatalogosContext.tsx:20` | `setCargando` en líneas 25, 32 |
| `error` | estado (useState) | null | `context/CatalogosContext.tsx:21` | `setError` en líneas 26, 30 |
| `peticion` | referencia (useRef) | 0 | `context/CatalogosContext.tsx:22` | `.current` asignado en líneas 38 |
| `{ cargando, error, recargar }` | viene del hook o contexto `useCatalogos` | lo entrega `useCatalogos` | `context/CatalogosContext.tsx:53` | la cambia `useCatalogos` por dentro |

**Controles**

#### «Actualizar opciones» / «Reintentar opciones» (cuando hubo error)

- **Qué botón es:** botón (Boton sutil, chico), definido en `frontend/web/src/context/CatalogosContext.tsx:58 (usado en frontend/web/src/components/subscriptions/NuevaSuscripcionForm.tsx:275 y EditarSuscripcionForm.tsx:101)`
- **Qué hace:** Vuelve a pedir los catálogos de los formularios de suscripción.
- **Cuándo se ve o se bloquea:** Visible siempre que se dibuja EstadoCargaCatalogos. Deshabilitado mientras cargando. Si no hay opciones aparece además «No hay opciones disponibles. Intenta actualizar las opciones.».

**Recorrido de los datos**

1. **En la pantalla:** Clic → recargar() (:23) → cargando = true («Cargando opciones…») → éxito: datos nuevos en el contexto y los selectores se actualizan; error: «No pudimos cargar las opciones. Intenta de nuevo.» y el botón pasa a «Reintentar opciones». Solo vale la última petición lanzada. La misma carga se hace sola al montar CatalogosLayout (al entrar a la zona privada). InformesPage.tsx:93 dispara el mismo recargar() con un «Reintentar» de ErrorConReintento.
2. **Qué manda y a dónde:** GET {urlBase}/catalogos/suscripciones/?incluir_inactivos=true (= /api/catalogos/suscripciones/, servicio subscriptions) con getCatalogosSuscripciones() de frontend/shared/src/api/catalogos.ts:19
3. **Llamada `GET /api/catalogos/suscripciones/`**
   - **Capa compartida:** `getCatalogosSuscripciones()` en `shared/src/api/catalogos.ts:19`. Sale con `urlBase` + ruta y, si la ruta es privada, con `Authorization: Bearer`.
   - **Gateway** (`gateway/app/proxy.py`): valida el token (firma, vencimiento y que la sesión siga activa); si no sirve responde 401 y no pasa. Quita el token, pone `X-Usuario-Id`, `X-Organizacion-Id`, `X-Rol`, `X-Sesion-Id` y `X-Correlation-ID`, y la reenvía a `subscriptions`.
   - **Servicio `subscriptions`:** `CatalogosSuscripcionesView.get` en `services/subscriptions/app/catalogos_api.py:29`. [Paso a paso](backend.md#ruta-get-api-catalogos-suscripciones).
   - **Base de datos y otros:** lee `moneda` y `categoria_suscripcion`.
   - **Respuesta:** 200 con `monedas`, `categorias`, `frecuencias` y `predeterminados`.
4. **De vuelta en la pantalla:** la respuesta llega a la misma función del paso 1, que actualiza lo que se ve (éxito y error están descritos ahí).

### Error con reintento (componente común)

- **Ruta de la web:** global: lo usan muchas páginas y componentes privados cuando falla una carga
- **Archivo:** frontend/web/src/components/ui/ErrorConReintento.tsx

**Archivos que arman esta pantalla:** `components/ui/ErrorConReintento.tsx`

**De dónde salen los datos**

No llama al backend ni lee la URL o el almacenamiento por su cuenta: trabaja con lo que le pasan por props o por contexto (ver Variables).

**Variables**

| Variable | Qué es | Valor inicial | Dónde se define | Quién la cambia |
|---|---|---|---|---|
| `mensaje, onReintentar` | props (`ErrorConReintentoProps`) | las pasa el componente que lo monta | `components/ui/ErrorConReintento.tsx:5` | las cambia el componente padre |

**Controles**

#### Reintentar (con ícono de recarga)

- **Qué botón es:** botón (Boton secundario, chico), definido en `frontend/web/src/components/ui/ErrorConReintento.tsx:18`
- **Qué hace:** Llama al onReintentar que le pasa cada página para repetir la carga que falló.
- **Cuándo se ve o se bloquea:** Se ve cuando una página lo dibuja tras un fallo. No tiene estado deshabilitado ni de carga propio.

**Recorrido de los datos**

1. **En la pantalla:** Clic → onReintentar() del padre. Arriba se lee el mensaje de error (role=alert) que también pone el padre. Usos en main: ChatAsistente:117, ListaCandidatos:73, PreferenciasAvisos:180, ListaCuentas:67, TileResumen:60, InformeDelPeriodo:31, SeccionPresupuesto:58, AgendaPage:51, AlertasPage:306 y :309, AsistentePage:24, CalendarioPage:56, HistorialAccesosPage:108, Homepage:686, ImportacionesPage:90 y :108, ImportacionPage:44 y :90, InformesPage:83 y :93, RecomendacionesPage:39.
2. **Termina en el navegador:** no llama al backend. depende de quien lo usa (el componente no llama a nada por sí mismo)

## Observaciones

Lo que apareció al revisar esta área: controles que no hacen nada, código sin usar, comportamientos que conviene conocer y lo que no se pudo confirmar solo leyendo.

- Enlace roto: «términos y condiciones» en el registro (frontend/web/src/pages/register.tsx:206) apunta a /terminos, que no existe en App.tsx. Cae al comodín (App.tsx:159) → /dashboard → sin sesión, /login. Quien hace clic pierde lo que llevaba escrito.
- Prefijo de las rutas HTTP, confirmado: el cliente arma `${urlBase}${ruta}` con urlBase = window.ojoDesktop?.apiUrl ?? VITE_API_URL ?? 'http://localhost:8000/api' (frontend/web/src/main.tsx:11), tanto en pedir() (shared/src/api/cliente.ts:154) como en auth.ts (:89). El gateway solo tiene health/ y un reenvío de todo ^api/ (gateway/config/urls.py:16); el mapa de prefijos y RUTAS_PUBLICAS están en gateway/config/settings.py. Son públicas: register, login, refresh, password-reset, password-reset/confirm, email-verification/confirm, google/nonce, google y logout. /api/auth/email-verification/request/ no está en esa lista, así que exige token. No verifiqué el valor real de VITE_API_URL en producción ni abrí el servicio auth para confirmar que cada endpoint existe.
- No existe un contexto de tema en src/context: el modo oscuro es el hook src/hooks/useTema.ts y sus dos botones viven en ConfiguracionPage.tsx:27 y :36. El resto de Ajustes no es de esta área.
- Sin controles propios: RutaPrivada y SoloInvitados (solo redirigen o muestran el spinner «Verificando tu sesión»), Footer (dos líneas de texto), AuthContext, ContadorAlertasContext, ToastContext, Avatar, Insignia, Seccion/Fila y Spinner (los revisé con grep: no tienen button, Link ni onClick). Boton queda deshabilitado con disabled o cargando (Boton.tsx:51).
- No inventarié los campos de texto como controles (correo, nombre, contraseñas), salvo el buscador y la casilla de términos: la búsqueda pedida era de botones, enlaces, envíos, casillas y selectores. En estos archivos no hay type=radio, type=file, role=switch, role=tab, <select> en uso, <summary> ni <a> sueltos.
- El botón «Cerrar sesión» no tiene aria-label: su nombre accesible sale del texto oculto con la clase solo-lectura (BarraSuperior.tsx:134) y del title. El enlace al Perfil tampoco tiene aria-label; en 1100 px o menos su texto queda con display:none y solo se ve el avatar (no confirmé qué nombre accesible le queda).
- Los avisos «Esta función todavía no está disponible.» de Recuperar (RecuperarContrasenaPage.tsx:124), Restablecer (RestablecerContrasenaPage.tsx:173) y Verificar correo (VerificarCorreoPage.tsx:158) no se alcanzan en la app real: App.tsx y VerificarCorreoConectado siempre pasan los manejadores.
- Verificar correo: «Reenviar enlace» e «Ir al panel» se deciden con haySesionParaReenvio(), que solo mira si hay un access token guardado, no si está vigente (shared/src/api/verificacionCorreo.ts:24). Con un token vencido se ofrece «Reenviar enlace» y puede terminar en «Tu sesión expiró…». Leído, no probado.
- Verificar correo: «Inicia sesión para pedir un enlace nuevo» lleva a /login sin state.desde, así que después de entrar se va al panel y no vuelve a /verificar-correo.
- El texto exacto del botón de Google lo pone la librería de Google (text: 'continue_with', locale 'es'); en el código no hay un texto fijo y no lo vi renderizado.
- El comentario de ErrorConReintento.tsx dice «La usan Cuentas conectadas y Calendario», pero hoy lo usan unas 20 pantallas y componentes (lista en el inventario). Comentario desactualizado.
- El comentario de VerificarCorreoConectado.tsx:31 dice que /usuarios/me/ no trae `plan`, pero el contrato generado (shared/src/contratos/auth.generated.ts, UsuarioActual) sí lo incluye. No afecta el comportamiento; el comentario parece viejo.

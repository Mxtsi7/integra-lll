# Botones de la web — Perfil, configuración, alertas y planes

[← Índice de botones de la web](../BOTONES-WEB.md)

55 controles en 5 pantallas y componentes. Cómo leer cada ficha está en el [índice](../BOTONES-WEB.md#cómo-leer-cada-control); lo común a toda la web, en [comunes.md](comunes.md); y el paso a paso de cada ruta dentro del backend, en [backend.md](backend.md).

## Pantallas de esta área

- Perfil
- Ajustes (Configuración)
- Historial de accesos
- Centro de alertas
- Retorno del pago (Plan Premium)

## Controles por pantalla

### Perfil

- **Ruta de la web:** /perfil
- **Archivo:** frontend/web/src/pages/PerfilPage.tsx

**Archivos que arman esta pantalla:** `pages/PerfilPage.tsx`, `components/Perfil/CambiarContrasena.tsx`, `components/Perfil/CambiarCorreo.tsx`, `components/Perfil/EditarNombre.tsx`, `components/Perfil/EliminarCuenta.tsx`, `components/Planes/AccionesPremium.tsx`, `hooks/usePlanPremium.ts`, `utils/mensajes.ts`, `hooks/useContratacionPremium.ts`, `components/Planes/reglasContratacion.ts`, `hooks/usePermisosPlan.ts`, `components/Planes/almacenIntentoContratacion.ts`

**De dónde salen los datos**

| Dato o llamada | De dónde sale | Función que lo trae | Dónde se usa |
|---|---|---|---|
| GET `/api/usuarios/me/` | servicio `auth` | `getUsuarioActual()` · shared/src/api/usuarios.ts:27 | `pages/PerfilPage.tsx:60` |
| POST `/api/auth/change-password/` | servicio `auth` | `cambiarContrasena()` · shared/src/api/usuarios.ts:62 | `components/Perfil/CambiarContrasena.tsx:91` |
| POST `/api/auth/email-verification/request/` | servicio `auth` | `solicitarCambioCorreo()` · shared/src/api/cambioCorreo.ts:22 | `components/Perfil/CambiarCorreo.tsx:19, 40` |
| PATCH `/api/usuarios/me/` | servicio `auth` | `actualizarNombre()` · shared/src/api/usuarios.ts:40 | `components/Perfil/EditarNombre.tsx:94` |
| constante `ELIMINAR_CUENTA_WEB_DISPONIBLE` = true | fija en la capa compartida | shared/src/api/eliminarCuenta.ts:12 | `components/Perfil/EliminarCuenta.tsx:42` |
| DELETE `/api/usuarios/me/` | servicio `auth` | `eliminarCuenta()` · shared/src/api/eliminarCuenta.ts:42 | `components/Perfil/EliminarCuenta.tsx:28, 41` |
| POST `/api/contrataciones/{id}/cancelar/` | servicio `auth` | `cancelarContratacion()` · shared/src/api/planes.ts:48 | `hooks/useContratacionPremium.ts:267` |
| GET `/api/contrataciones/{id}/` | servicio `auth` | `getContratacion()` · shared/src/api/planes.ts:46 | `hooks/useContratacionPremium.ts:130, 233, 254` |
| GET `/api/planes/` | servicio `auth` | `getPlanes()` · shared/src/api/planes.ts:25 | `hooks/useContratacionPremium.ts:80` |
| POST `/api/contrataciones/` | servicio `auth` | `iniciarContratacion()` · shared/src/api/planes.ts:42 | `hooks/useContratacionPremium.ts:200` |
| GET `/api/usuarios/me/permisos/` | servicio `auth` | `getPermisosPlan()` · shared/src/api/planes.ts:24 | `hooks/usePermisosPlan.ts:29` |

**Variables**

| Variable | Qué es | Valor inicial | Dónde se define | Quién la cambia |
|---|---|---|---|---|
| `estado` | estado (useState) | { tipo: 'cargando' } | `pages/PerfilPage.tsx:27` | `setEstado` en líneas 42, 62, 66 |
| `cambiandoContrasena` | estado (useState) | false | `pages/PerfilPage.tsx:100` | `setCambiandoContrasena` en líneas 101, 158 |
| `cambiandoCorreo` | estado (useState) | false | `pages/PerfilPage.tsx:102` | `setCambiandoCorreo` en líneas 103, 148 |
| `{ estado: estadoPlan, reintentar, esPremium, contratacion, esGratuitoConfirmado, avisoActivacion }` | viene del hook o contexto `usePlanPremium` | lo entrega `usePlanPremium` | `pages/PerfilPage.tsx:105` | la cambia `usePlanPremium` por dentro |
| `MENSAJE_NOMBRE_GUARDADO` | constante del archivo | 'Guardamos tu nombre.' | `pages/PerfilPage.tsx:18` | fija en el código |
| `MENSAJE_CONTRASENA_CAMBIADA` | constante del archivo | 'Cambiaste tu contraseña. Inicia sesión con la nueva.' | `pages/PerfilPage.tsx:19` | fija en el código |
| `usuario, onNombreGuardado, onContrasenaCambiada` | props (`ContenidoPerfilProps`) | las pasa el componente que lo monta | `pages/PerfilPage.tsx:93` | las cambia el componente padre |
| `datos` | estado (useState) | VACIO | `components/Perfil/CambiarContrasena.tsx:50` | `setDatos` en líneas 75 |
| `errores` | estado (useState) | {} | `components/Perfil/CambiarContrasena.tsx:51` | `setErrores` en líneas 83, 100 |
| `errorGeneral` | estado (useState) | null | `components/Perfil/CambiarContrasena.tsx:52` | `setErrorGeneral` en líneas 84, 101, 103, 105, 107 |
| `enviando` | estado (useState) | false | `components/Perfil/CambiarContrasena.tsx:53` | `setEnviando` en líneas 88, 111 |
| `enviandoRef` | referencia (useRef) | false | `components/Perfil/CambiarContrasena.tsx:54` | `.current` asignado en líneas 87, 110 |
| `{ capturarSesion }` | viene del hook o contexto `useAuth` | lo entrega `useAuth` | `components/Perfil/CambiarContrasena.tsx:49` | la cambia `useAuth` por dentro |
| `MENSAJE_GENERICO` | constante del archivo | 'No pudimos cambiar la contraseña. Intenta de nuevo.' | `components/Perfil/CambiarContrasena.tsx:19` | fija en el código |
| `VACIO` | constante del archivo | { actual: '', nueva: '', confirmacion: '' } | `components/Perfil/CambiarContrasena.tsx:21` | fija en el código |
| `ORDEN` | constante del archivo | ['actual', 'nueva', 'confirmacion'] | `components/Perfil/CambiarContrasena.tsx:23` | fija en el código |
| `alCerrar, onCambiada` | props (`CambiarContrasenaProps`) | las pasa el componente que lo monta | `components/Perfil/CambiarContrasena.tsx:25` | las cambia el componente padre |
| `correo` | estado (useState) | '' | `components/Perfil/CambiarCorreo.tsx:42` | `setCorreo` en líneas 146 |
| `password` | estado (useState) | '' | `components/Perfil/CambiarCorreo.tsx:43` | `setPassword` en líneas 153 |
| `errores` | estado (useState) | {} | `components/Perfil/CambiarCorreo.tsx:44` | `setErrores` en líneas 73, 95, 97 |
| `errorGeneral` | estado (useState) | null | `components/Perfil/CambiarCorreo.tsx:45` | `setErrorGeneral` en líneas 74, 99, 101, 103, 105, 107 |
| `enviando` | estado (useState) | false | `components/Perfil/CambiarCorreo.tsx:46` | `setEnviando` en líneas 78, 111 |
| `enviadoA` | estado (useState) | null | `components/Perfil/CambiarCorreo.tsx:47` | `setEnviadoA` en líneas 88 |
| `enviandoRef` | referencia (useRef) | false | `components/Perfil/CambiarCorreo.tsx:48` | `.current` asignado en líneas 77, 110 |
| `{ capturarSesion }` | viene del hook o contexto `useAuth` | lo entrega `useAuth` | `components/Perfil/CambiarCorreo.tsx:41` | la cambia `useAuth` por dentro |
| `MENSAJE_GENERICO` | constante del archivo | 'No pudimos pedir el cambio de correo. Intenta de nuevo.' | `components/Perfil/CambiarCorreo.tsx:10` | fija en el código |
| `MENSAJE_LIMITE` | constante del archivo | 'Pediste demasiados enlaces. Espera un minuto antes de intentar de nu… | `components/Perfil/CambiarCorreo.tsx:11` | fija en el código |
| `MENSAJE_SESION` | constante del archivo | 'Tu sesión expiró. Inicia sesión e inténtalo de nuevo.' | `components/Perfil/CambiarCorreo.tsx:12` | fija en el código |
| `correoActual, alCerrar, onSolicitar` | props (`CambiarCorreoProps`) | las pasa el componente que lo monta | `components/Perfil/CambiarCorreo.tsx:14` | las cambia el componente padre |
| `editando` | estado (useState) | false | `components/Perfil/EditarNombre.tsx:36` | `setEditando` en líneas 64, 70, 85, 96 |
| `valor` | estado (useState) | nombre | `components/Perfil/EditarNombre.tsx:37` | `setValor` en líneas 62, 133 |
| `error` | estado (useState) | null | `components/Perfil/EditarNombre.tsx:38` | `setError` en líneas 63, 69, 79, 84, 91, 98, 99, 100, 101 |
| `enviando` | estado (useState) | false | `components/Perfil/EditarNombre.tsx:39` | `setEnviando` en líneas 90, 104 |
| `enviandoRef` | referencia (useRef) | false | `components/Perfil/EditarNombre.tsx:42` | `.current` asignado en líneas 89, 103 |
| `yaEdito` | referencia (useRef) | false | `components/Perfil/EditarNombre.tsx:43` | `.current` asignado en líneas 51 |
| `{ capturarSesion }` | viene del hook o contexto `useAuth` | lo entrega `useAuth` | `components/Perfil/EditarNombre.tsx:35` | la cambia `useAuth` por dentro |
| `MENSAJE_GENERICO` | constante del archivo | 'No pudimos guardar tu nombre. Intenta de nuevo.' | `components/Perfil/EditarNombre.tsx:10` | fija en el código |
| `nombre, onGuardado` | props (`EditarNombreProps`) | las pasa el componente que lo monta | `components/Perfil/EditarNombre.tsx:12` | las cambia el componente padre |
| `abierto` | estado (useState) | false | `components/Perfil/EliminarCuenta.tsx:48` | `setAbierto` en líneas 62, 135 |
| `password` | estado (useState) | '' | `components/Perfil/EliminarCuenta.tsx:49` | `setPassword` en líneas 63, 188 |
| `texto` | estado (useState) | '' | `components/Perfil/EliminarCuenta.tsx:50` | `setTexto` en líneas 64, 200 |
| `requiereOrg` | estado (useState) | false | `components/Perfil/EliminarCuenta.tsx:51` | `setRequiereOrg` en líneas 65, 102 |
| `orgConfirmada` | estado (useState) | false | `components/Perfil/EliminarCuenta.tsx:52` | `setOrgConfirmada` en líneas 66, 209 |
| `enviando` | estado (useState) | false | `components/Perfil/EliminarCuenta.tsx:53` | `setEnviando` en líneas 78, 119 |
| `errorPassword` | estado (useState) | null | `components/Perfil/EliminarCuenta.tsx:54` | `setErrorPassword` en líneas 67, 79, 107, 189 |
| `errorGeneral` | estado (useState) | null | `components/Perfil/EliminarCuenta.tsx:55` | `setErrorGeneral` en líneas 68, 80, 103, 109, 111, 113, 115 |
| `enviandoRef` | referencia (useRef) | false | `components/Perfil/EliminarCuenta.tsx:58` | `.current` asignado en líneas 77, 118 |
| `toast` | viene del hook o contexto `useToast` | lo entrega `useToast` | `components/Perfil/EliminarCuenta.tsx:45` | la cambia `useToast` por dentro |
| `{ cerrarSesionLocal, capturarSesion }` | viene del hook o contexto `useAuth` | lo entrega `useAuth` | `components/Perfil/EliminarCuenta.tsx:46` | la cambia `useAuth` por dentro |
| `PALABRA` | constante del archivo | 'ELIMINAR' as const | `components/Perfil/EliminarCuenta.tsx:19` | fija en el código |
| `MENSAJE_ELIMINADA` | constante del archivo | 'Tu cuenta fue eliminada y cerramos tu sesión.' | `components/Perfil/EliminarCuenta.tsx:21` | fija en el código |
| `MENSAJE_PENDIENTE` | constante del archivo | 'Cerramos tu sesión y estamos eliminando tu organización. Este proces… | `components/Perfil/EliminarCuenta.tsx:22` | fija en el código |
| `className, onEliminar, disponible` | props (`EliminarCuentaProps`) | las pasa el componente que lo monta | `components/Perfil/EliminarCuenta.tsx:25` | las cambia el componente padre |
| `{ usuario }` | viene del hook o contexto `useAuth` | lo entrega `useAuth` | `components/Planes/AccionesPremium.tsx:22` | la cambia `useAuth` por dentro |
| `MENSAJE_SOLO_TITULAR` | constante del archivo | 'Solo la persona titular de la organización puede contratar Premium.' | `components/Planes/AccionesPremium.tsx:7` | fija en el código |
| `contratacion, esGratuitoConfirmado, avisoActivacion` | props (`AccionesPremiumProps`) | las pasa el componente que lo monta | `components/Planes/AccionesPremium.tsx:9` | las cambia el componente padre |
| `{ usuario, actualizarUsuario, capturarSesion }` | viene del hook o contexto `useAuth` | lo entrega `useAuth` | `hooks/usePlanPremium.ts:13` | la cambia `useAuth` por dentro |
| `{ estado, reintentar }` | viene del hook o contexto `usePermisosPlan` | lo entrega `usePermisosPlan` | `hooks/usePlanPremium.ts:14` | la cambia `usePermisosPlan` por dentro |
| `contratacion` | viene del hook o contexto `useContratacionPremium` | lo entrega `useContratacionPremium` | `hooks/usePlanPremium.ts:15` | la cambia `useContratacionPremium` por dentro |
| `MENSAJE_SIN_RED` | constante del archivo | 'No pudimos conectar con el servidor. Revisa tu conexión e inténtalo … | `utils/mensajes.ts:7` | fija en el código |
| `contrato` | estado (useState) | null | `hooks/useContratacionPremium.ts:52` | `setContrato` en líneas 108, 122 |
| `idSinCargar` | estado (useState) | null | `hooks/useContratacionPremium.ts:54` | `setIdSinCargar` en líneas 100 |
| `operacion` | estado (useState) | null | `hooks/useContratacionPremium.ts:55` | `setOperacion` en líneas 160, 172 |
| `mensajeError` | estado (useState) | null | `hooks/useContratacionPremium.ts:56` | `setMensajeError` en líneas 140, 161, 168, 190, 203, 217, 241 |
| `precioDemo` | estado (useState) | null | `hooks/useContratacionPremium.ts:58` | `setPrecioDemo` en líneas 83 |
| `recuperando` | estado (useState) | false | `hooks/useContratacionPremium.ts:65` | `setRecuperando` en líneas 126, 143 |
| `claveActual` | referencia (useRef) | null | `hooks/useContratacionPremium.ts:59` | `.current` asignado en líneas 111, 125, 135 |
| `enCurso` | referencia (useRef) | false | `hooks/useContratacionPremium.ts:60` | `.current` asignado en líneas 159, 171 |
| `montado` | referencia (useRef) | true | `hooks/useContratacionPremium.ts:61` | `.current` asignado en líneas 71, 73 |
| `restauracion` | referencia (useRef) | Promise.resolve() | `hooks/useContratacionPremium.ts:63` | `.current` asignado en líneas 127 |
| `contratoConocido` | referencia (useRef) | null | `hooks/useContratacionPremium.ts:67` | `.current` asignado en líneas 107, 121 |
| `idSinCargarConocido` | referencia (useRef) | null | `hooks/useContratacionPremium.ts:68` | `.current` asignado en líneas 99 |
| `almacen` | derivada (useMemo) | se calcula | `hooks/useContratacionPremium.ts:50` | se recalcula sola cuando cambian sus dependencias |
| `{ usuario, capturarSesion }` | viene del hook o contexto `useAuth` | lo entrega `useAuth` | `hooks/useContratacionPremium.ts:48` | la cambia `useAuth` por dentro |
| `EQUIPOS_LOCALES` | constante del archivo | ['localhost', '127.0.0.1', '[::1]'] | `components/Planes/reglasContratacion.ts:5` | fija en el código |
| `MENSAJE_CHECKOUT_INSEGURO` | constante del archivo | 'No pudimos abrir el pago de forma segura. Inténtalo de nuevo más tar… | `components/Planes/reglasContratacion.ts:38` | fija en el código |
| `MENSAJE_CONTRATACION_PENDIENTE` | constante del archivo | 'Ya tienes una contratación pendiente. Verifica su estado o cancélala… | `components/Planes/reglasContratacion.ts:39` | fija en el código |
| `MENSAJE_PENDIENTE_NO_RECUPERABLE` | constante del archivo | 'Ya tienes una contratación pendiente, pero no pudimos encontrarla en… | `components/Planes/reglasContratacion.ts:40` | fija en el código |
| `MENSAJE_NO_RECUPERO_PENDIENTE` | constante del archivo | 'No pudimos recuperar el estado de tu contratación pendiente. Puedes … | `components/Planes/reglasContratacion.ts:42` | fija en el código |
| `MENSAJE_PLAN_ACTIVANDO` | constante del archivo | 'El pago está confirmado, pero tu plan todavía aparece como gratuito.… | `components/Planes/reglasContratacion.ts:44` | fija en el código |
| `TEXTO_PRECIO_DEMO` | constante del archivo | 'Precio de demostración: no se hace ningún cobro real.' | `components/Planes/reglasContratacion.ts:46` | fija en el código |
| `TEXTOS_CONTRATACION` | constante del archivo | (objeto; ver el código) | `components/Planes/reglasContratacion.ts:49` | fija en el código |
| `sesion` | estado (useState) | capturarSesion | `hooks/usePermisosPlan.ts:21` | no tiene función para cambiarla |
| `intento` | estado (useState) | 0 | `hooks/usePermisosPlan.ts:22` | `setIntento` en líneas 41 |
| `estado` | estado (useState) | { tipo: 'cargando' } | `hooks/usePermisosPlan.ts:23` | `setEstado` en líneas 28, 31, 34 |
| `{ capturarSesion }` | viene del hook o contexto `useAuth` | lo entrega `useAuth` | `hooks/usePermisosPlan.ts:19` | la cambia `useAuth` por dentro |
| `MENSAJE_ERROR_PLAN` | constante del archivo | 'No pudimos comprobar tu plan. Intenta de nuevo.' | `hooks/usePermisosPlan.ts:5` | fija en el código |
| `PREFIJO_CLAVE` | constante del archivo | 'contratacion_pendiente_' | `components/Planes/almacenIntentoContratacion.ts:10` | fija en el código |

**Controles**

#### Reintentar (tarjeta del plan)

- **Qué botón es:** botón, definido en `frontend/web/src/pages/PerfilPage.tsx:129`
- **Qué hace:** Vuelve a pedir el plan al servidor cuando falló la lectura de permisos.
- **Cuándo se ve o se bloquea:** Solo si estadoPlan.tipo === 'error'. Nunca queda deshabilitado. Mientras hay error no se ofrece «Mejorar a Premium» (esGratuitoConfirmado es false).

**Recorrido de los datos**

1. **En la pantalla:** clic → reintentar() de usePermisosPlan (hooks/usePermisosPlan.ts:41) sube `intento` → el efecto pone «Comprobando tu plan…» y llama getPermisosPlan(). Éxito: la tarjeta dice «Plan Premium» o «Plan Gratuito» con su detalle y usePlanPremium (hooks/usePlanPremium.ts:20) copia el plan al usuario del contexto (cabecera). Error: vuelve «No pudimos comprobar tu plan. Intenta de nuevo.» con el botón. Una respuesta de otra sesión se descarta.
2. **Qué manda y a dónde:** GET /api/usuarios/me/permisos/ — getPermisosPlan() (frontend/shared/src/api/planes.ts:24)
3. **Llamada `GET /api/usuarios/me/permisos/`**
   - **Capa compartida:** `getPermisosPlan()` en `shared/src/api/planes.ts:24`. Sale con `urlBase` + ruta y, si la ruta es privada, con `Authorization: Bearer`.
   - **Gateway** (`gateway/app/proxy.py`): valida el token (firma, vencimiento y que la sesión siga activa); si no sirve responde 401 y no pasa. Quita el token, pone `X-Usuario-Id`, `X-Organizacion-Id`, `X-Rol`, `X-Sesion-Id` y `X-Correlation-ID`, y la reenvía a `auth`.
   - **Servicio `auth`:** `PermisosPlanView.get` en `services/auth/app/permisos_plan.py:40`. [Paso a paso](backend.md#ruta-get-api-usuarios-me-permisos).
   - **Base de datos y otros:** lee el modelo `User` y el plan vigente de la organización.
   - **Respuesta:** 200 con `plan` (`free` o `premium`) y `features`, con `Cache-Control: no-store`.
4. **De vuelta en la pantalla:** la respuesta llega a la misma función del paso 1, que actualiza lo que se ve (éxito y error están descritos ahí).

#### Editar (aria-label «Editar nombre»)

- **Qué botón es:** botón, definido en `frontend/web/src/components/Perfil/EditarNombre.tsx:120`
- **Qué hace:** Abre la edición del nombre en la misma fila.
- **Cuándo se ve o se bloquea:** Se ve mientras no se edita. Siempre habilitado.

**Recorrido de los datos**

1. **En la pantalla:** clic → abrir() (:61): carga el nombre actual en el campo, limpia el error y pone editando=true → la fila se reemplaza por el formulario con el campo enfocado (autoFocus).
2. **Termina en el navegador:** no llama al backend.

#### Guardar / Guardando… (formulario «Editar nombre»)

- **Qué botón es:** envío de formulario, definido en `frontend/web/src/components/Perfil/EditarNombre.tsx:143 (form onSubmit en :128)`
- **Qué hace:** Guarda el nombre nuevo de la cuenta.
- **Cuándo se ve o se bloquea:** Solo en modo edición. Mientras envía: spinner, «Guardando…» y deshabilitado. Doble envío descartado por enviandoRef. Si la sesión cambió durante el envío, alGuardarNombre no actualiza ni avisa (el formulario igual se cierra).

**Recorrido de los datos**

1. **En la pantalla:** submit (clic o Enter) → guardar() (:73) → validarNombre local; si falla, error bajo el campo y no llama. Si valor.trim() es igual al nombre actual, cierra sin llamar. Si cambió: capturarSesion() → actualizarNombre(valor) → onGuardado(usuario, sesion) = alGuardarNombre (PerfilPage.tsx:38): actualiza el usuario del contexto (cabecera), la tarjeta y la fila, y muestra toast «Guardamos tu nombre.»; el formulario se cierra y el foco vuelve a «Editar». Error: ErrorDeApi con campos.nombre → ese texto bajo el campo; TypeError (sin red) → MENSAJE_SIN_RED; otro ErrorDeApi → su mensaje o «No pudimos guardar tu nombre. Intenta de nuevo.». El campo queda abierto con lo escrito.
2. **Qué manda y a dónde:** PATCH /api/usuarios/me/ con {nombre} (recortado) — actualizarNombre() (frontend/shared/src/api/usuarios.ts:40)
3. **Llamada `PATCH /api/usuarios/me/`**
   - **Capa compartida:** `actualizarNombre()` en `shared/src/api/usuarios.ts:40`. Sale con `urlBase` + ruta y, si la ruta es privada, con `Authorization: Bearer`.
   - **Gateway** (`gateway/app/proxy.py`): valida el token (firma, vencimiento y que la sesión siga activa); si no sirve responde 401 y no pasa. Quita el token, pone `X-Usuario-Id`, `X-Organizacion-Id`, `X-Rol`, `X-Sesion-Id` y `X-Correlation-ID`, y la reenvía a `auth`.
   - **Servicio `auth`:** `UsuarioActualView.patch` en `services/auth/app/views.py:341`. [Paso a paso](backend.md#ruta-patch-api-usuarios-me).
   - **Base de datos y otros:** actualiza el modelo `User`.
   - **Respuesta:** 200 con el usuario actualizado. 400 si el nombre no es válido.
4. **De vuelta en la pantalla:** la respuesta llega a la misma función del paso 1, que actualiza lo que se ve (éxito y error están descritos ahí).

#### Cancelar (edición de nombre)

- **Qué botón es:** botón, definido en `frontend/web/src/components/Perfil/EditarNombre.tsx:140`
- **Qué hace:** Cierra la edición del nombre sin guardar.
- **Cuándo se ve o se bloquea:** Solo en modo edición. Deshabilitado mientras se envía.

**Recorrido de los datos**

1. **En la pantalla:** clic → cancelar() (:67): con un envío en curso no hace nada; si no, limpia el error y editando=false → vuelve la fila y el foco regresa a «Editar». Escape en el campo hace lo mismo (alTeclear, :108).
2. **Termina en el navegador:** no llama al backend.

#### Editar (aria-label «Cambiar correo electrónico»)

- **Qué botón es:** botón, definido en `frontend/web/src/pages/PerfilPage.tsx:145`
- **Qué hace:** Abre el modal «Cambiar correo».
- **Cuándo se ve o se bloquea:** Visible con el perfil cargado. Siempre habilitado.

**Recorrido de los datos**

1. **En la pantalla:** clic → setCambiandoCorreo(true) → se monta <CambiarCorreo> (PerfilPage.tsx:192) con el correo actual.
2. **Termina en el navegador:** no llama al backend.

#### Enviar enlace / Enviando… (modal «Cambiar correo»)

- **Qué botón es:** envío de formulario, definido en `frontend/web/src/components/Perfil/CambiarCorreo.tsx:168 (form onSubmit en :139)`
- **Qué hace:** Pide el cambio de correo: el backend manda un enlace de confirmación al correo nuevo. El correo actual no cambia todavía.
- **Cuándo se ve o se bloquea:** Visible antes de enviar. Mientras envía: spinner, «Enviando…» y deshabilitado. Doble envío bloqueado por enviandoRef.

**Recorrido de los datos**

1. **En la pantalla:** submit → enviar() (:62) → valida: validarCorreo, que no sea el correo actual («Es el mismo correo que ya usas.») y que haya contraseña («Escribe tu contraseña actual.»); con errores no llama y enfoca el primer campo con error. Si pasa: capturarSesion() → onSolicitar({correo, password}). Éxito: el modal cambia a «Revisa tu correo» («Te enviamos un enlace a <correo>… dura 60 minutos» y «tu correo sigue siendo <actual>»). Error (AuthError): identidad_invalida → «La contraseña no es correcta.» bajo la contraseña; correo_no_disponible → «Ese correo no está disponible. Prueba con otro.» bajo el correo; limite_reenvio o 429 → «Pediste demasiados enlaces. Espera un minuto… (máximo 5 por hora).» arriba de los botones; 401 → «Tu sesión expiró. Inicia sesión e inténtalo de nuevo.»; sin red → MENSAJE_SIN_RED; otro → mensaje del backend o «No pudimos pedir el cambio de correo. Intenta de nuevo.». Si la sesión cambió mientras viajaba (éxito o error), el modal se cierra sin aviso.
2. **Qué manda y a dónde:** POST /api/auth/email-verification/request/ con {email, password} — solicitarCambioCorreo() (frontend/shared/src/api/cambioCorreo.ts:22)
3. **Llamada `POST /api/auth/email-verification/request/`**
   - **Capa compartida:** `solicitarCambioCorreo()` en `shared/src/api/cambioCorreo.ts:22`; `reenviarVerificacion()` en `shared/src/api/verificacionCorreo.ts:12`. Sale con `urlBase` + ruta y, si la ruta es privada, con `Authorization: Bearer`.
   - **Gateway** (`gateway/app/proxy.py`): valida el token (firma, vencimiento y que la sesión siga activa); si no sirve responde 401 y no pasa. Quita el token, pone `X-Usuario-Id`, `X-Organizacion-Id`, `X-Rol`, `X-Sesion-Id` y `X-Correlation-ID`, y la reenvía a `auth`.
   - **Servicio `auth`:** `SolicitudVerificacionView.post` en `services/auth/app/verificacion_correo_api.py:44`. [Paso a paso](backend.md#ruta-post-api-auth-email-verification-request).
   - **Base de datos y otros:** lee el modelo `User`; crea una fila en `solicitud_verificacion_correo`; envía un correo.
   - **Respuesta:** 200 «Se envió el enlace de verificación.». Un error de negocio sale con su código, y 503 si el correo no se pudo enviar.
4. **De vuelta en la pantalla:** la respuesta llega a la misma función del paso 1, que actualiza lo que se ve (éxito y error están descritos ahí).

#### Cancelar (modal «Cambiar correo»)

- **Qué botón es:** botón de modal, definido en `frontend/web/src/components/Perfil/CambiarCorreo.tsx:165`
- **Qué hace:** Cierra el modal sin pedir nada.
- **Cuándo se ve o se bloquea:** Deshabilitado mientras se envía.

**Recorrido de los datos**

1. **En la pantalla:** clic → cerrarSiSePuede() (:53) → si no hay envío en curso llama alCerrar → PerfilPage pone cambiandoCorreo=false y el modal se desmonta; el Modal devuelve el foco al botón que lo abrió.
2. **Termina en el navegador:** no llama al backend.

#### Entendido (modal «Revisa tu correo»)

- **Qué botón es:** botón de modal, definido en `frontend/web/src/components/Perfil/CambiarCorreo.tsx:126`
- **Qué hace:** Cierra el aviso de que se envió el enlace.
- **Cuándo se ve o se bloquea:** Solo después de un envío exitoso (enviadoA con valor).

**Recorrido de los datos**

1. **En la pantalla:** clic → alCerrar() → se desmonta el modal. El correo mostrado en Perfil no cambia.
2. **Termina en el navegador:** no llama al backend.

#### Mostrar contraseña (ojo; aria-label fijo «Mostrar contraseña», title alterna «Mostrar contraseña» / «Ocultar contraseña»)

- **Qué botón es:** botón de alternancia (ícono, aria-pressed), definido en `frontend/web/src/components/ui/Campo.tsx:93`
- **Qué hace:** Muestra u oculta el texto del campo de contraseña.
- **Cuándo se ve o se bloquea:** Uno por cada CampoContrasena: 1 en «Cambiar correo» (CambiarCorreo.tsx:149), 3 en «Cambiar contraseña» (CambiarContrasena.tsx:122, :130, :139) y 1 en «¿Eliminar tu cuenta?» (EliminarCuenta.tsx:181). Solo se deshabilita si el campo está disabled (en Eliminar cuenta, mientras se envía).

**Recorrido de los datos**

1. **En la pantalla:** clic → setVisible(!visible) (:102) → el input cambia entre type=password y type=text y el ícono entre Eye y EyeOff; aria-pressed refleja el estado. El foco se queda en el campo (preventDefault en mousedown). Es type=button: no envía el formulario.
2. **Termina en el navegador:** no llama al backend.

#### Cerrar (X del modal, aria-label «Cerrar»)

- **Qué botón es:** botón de modal (ícono), definido en `frontend/web/src/components/ui/Modal.tsx:148`
- **Qué hace:** Cierra el modal abierto (Cambiar correo, Revisa tu correo, Cambiar contraseña, ¿Eliminar tu cuenta?).
- **Cuándo se ve o se bloquea:** Siempre visible en cualquier modal. Sin estado deshabilitado propio; mientras se envía, el clic no hace nada.

**Recorrido de los datos**

1. **En la pantalla:** clic → cerrar.current() = el alCerrar que recibió el modal. En Cambiar correo, Cambiar contraseña y Eliminar cuenta es la versión protegida: no cierra con un envío en curso. En «Revisa tu correo» es alCerrar directo. Lo mismo hacen Escape (Modal.tsx:86, solo el modal de más arriba) y, en los modales tipo 'dialogo', apretar el mouse sobre el fondo (onMouseDown, Modal.tsx:124). El de Eliminar cuenta es tipo 'alerta': el fondo no lo cierra.
2. **Termina en el navegador:** no llama al backend.

#### Cambiar (aria-label «Cambiar contraseña»)

- **Qué botón es:** botón, definido en `frontend/web/src/pages/PerfilPage.tsx:155`
- **Qué hace:** Abre el modal «Cambiar contraseña».
- **Cuándo se ve o se bloquea:** Visible con el perfil cargado. Siempre habilitado.

**Recorrido de los datos**

1. **En la pantalla:** clic → setCambiandoContrasena(true) → se monta <CambiarContrasena> (PerfilPage.tsx:193).
2. **Termina en el navegador:** no llama al backend.

#### Cambiar contraseña / Cambiando… (modal)

- **Qué botón es:** envío de formulario, definido en `frontend/web/src/components/Perfil/CambiarContrasena.tsx:158 (form onSubmit en :121)`
- **Qué hace:** Cambia la contraseña; el backend invalida todas las sesiones y la web borra la sesión local.
- **Cuándo se ve o se bloquea:** Mientras envía: spinner, «Cambiando…» y deshabilitado; el modal no se puede cerrar hasta tener respuesta.

**Recorrido de los datos**

1. **En la pantalla:** submit → enviar() (:78) → validarCambioContrasena (si hay errores locales no envía y enfoca el primer campo con error) → capturarSesion() → cambiarContrasena(...) → onCambiada(sesion) = alCambiarContrasena (PerfilPage.tsx:50): cerrarSesionLocal(sesion) y, si cerró, toast «Cambiaste tu contraseña. Inicia sesión con la nueva.». Error: ErrorDeApi con campos → erroresCambioContrasenaDesdeServidor reparte los mensajes bajo cada campo y los generales arriba de los botones; sin red → MENSAJE_SIN_RED; otro ErrorDeApi → su mensaje o «No pudimos cambiar la contraseña. Intenta de nuevo.». Si falla, la sesión no se toca.
2. **Qué manda y a dónde:** POST /api/auth/change-password/ con {password_actual, password, password_confirmacion} — cambiarContrasena() (frontend/shared/src/api/usuarios.ts:62)
3. **Llamada `POST /api/auth/change-password/`**
   - **Capa compartida:** `cambiarContrasena()` en `shared/src/api/usuarios.ts:62`. Sale con `urlBase` + ruta y, si la ruta es privada, con `Authorization: Bearer`.
   - **Gateway** (`gateway/app/proxy.py`): valida el token (firma, vencimiento y que la sesión siga activa); si no sirve responde 401 y no pasa. Quita el token, pone `X-Usuario-Id`, `X-Organizacion-Id`, `X-Rol`, `X-Sesion-Id` y `X-Correlation-ID`, y la reenvía a `auth`.
   - **Servicio `auth`:** `CambioClaveView.post` en `services/auth/app/perfil.py:40`. [Paso a paso](backend.md#ruta-post-api-auth-change-password).
   - **Base de datos y otros:** actualiza el modelo `User`; escribe en Redis.
   - **Respuesta:** 200 «Contraseña actualizada. Inicia sesión nuevamente.». 503 si Redis no responde.
4. **De vuelta en la pantalla:** la respuesta llega a la misma función del paso 1, que actualiza lo que se ve (éxito y error están descritos ahí).
5. **A dónde lleva:** /login de forma indirecta: no hay navigate; al borrarse la sesión local redirige <RutaPrivada> (según el comentario de PerfilPage.tsx:46-49)

#### Cancelar (modal «Cambiar contraseña»)

- **Qué botón es:** botón de modal, definido en `frontend/web/src/components/Perfil/CambiarContrasena.tsx:155`
- **Qué hace:** Cierra el modal sin cambiar nada.
- **Cuándo se ve o se bloquea:** Deshabilitado mientras se envía.

**Recorrido de los datos**

1. **En la pantalla:** clic → cerrarSiSePuede() (:63) → alCerrar → PerfilPage pone cambiandoContrasena=false.
2. **Termina en el navegador:** no llama al backend.

#### Cambiar (fila «Moneda principal»)

- **Qué botón es:** botón, definido en `frontend/web/src/pages/PerfilPage.tsx:174`
- **Qué hace:** Nada: deshabilitado fijo, sin onClick.
- **Cuándo se ve o se bloquea:** Siempre visible y siempre disabled.

**Recorrido de los datos**

1. **En la pantalla:** Sin manejador. Solo title «Próximamente».
2. **Termina en el navegador:** no llama al backend.

#### Descargar (fila «Exportar mis datos»)

- **Qué botón es:** botón, definido en `frontend/web/src/pages/PerfilPage.tsx:182`
- **Qué hace:** Nada: deshabilitado fijo, sin onClick.
- **Cuándo se ve o se bloquea:** Siempre visible y siempre disabled.

**Recorrido de los datos**

1. **En la pantalla:** Sin manejador. Solo title «Próximamente».
2. **Termina en el navegador:** no llama al backend.

#### Eliminar (fila «Eliminar cuenta»)

- **Qué botón es:** botón, definido en `frontend/web/src/components/Perfil/EliminarCuenta.tsx:135 (versión deshabilitada en :126)`
- **Qué hace:** Abre el diálogo «¿Eliminar tu cuenta?».
- **Cuándo se ve o se bloquea:** Montado en PerfilPage.tsx:187 (y en Ajustes). Si ELIMINAR_CUENTA_WEB_DISPONIBLE (frontend/shared/src/api/eliminarCuenta.ts:12) fuera false, sale deshabilitado dentro de un span con title «Disponible próximamente»; hoy vale true.

**Recorrido de los datos**

1. **En la pantalla:** clic → setAbierto(true) → se dibuja el Modal tipo alerta por portal en document.body, con los efectos, la contraseña, el campo ELIMINAR y los botones.
2. **Termina en el navegador:** no llama al backend.

#### Retirar el acceso en tu cuenta Microsoft personal

- **Qué botón es:** enlace externo, definido en `frontend/web/src/components/Perfil/EliminarCuenta.tsx:167`
- **Qué hace:** Abre en otra pestaña la página de Microsoft para retirar permisos de una cuenta personal.
- **Cuándo se ve o se bloquea:** Siempre visible dentro del diálogo de eliminar cuenta.

**Recorrido de los datos**

1. **En la pantalla:** clic → pestaña nueva; la web no cambia.
2. **Termina en el navegador:** no llama al backend.
3. **A dónde lleva:** externa: https://account.live.com/consent/Manage (target=_blank, rel noopener noreferrer)

#### Retirar permisos en tu cuenta de trabajo o escuela

- **Qué botón es:** enlace externo, definido en `frontend/web/src/components/Perfil/EliminarCuenta.tsx:173`
- **Qué hace:** Abre en otra pestaña el portal de aplicaciones de Microsoft para cuentas de trabajo o escuela.
- **Cuándo se ve o se bloquea:** Siempre visible dentro del diálogo de eliminar cuenta.

**Recorrido de los datos**

1. **En la pantalla:** clic → pestaña nueva; la web no cambia.
2. **Termina en el navegador:** no llama al backend.
3. **A dónde lleva:** externa: https://myapplications.microsoft.com/ (target=_blank, rel noopener noreferrer)

#### Entiendo que también se eliminará mi organización y todos sus datos.

- **Qué botón es:** casilla, definido en `frontend/web/src/components/Perfil/EliminarCuenta.tsx:206`
- **Qué hace:** Confirma que además se borra la organización (caso último titular).
- **Cuándo se ve o se bloquea:** Solo aparece después de un 409 del backend (requiereOrg). Deshabilitada mientras se envía. Se resetea al cerrar el diálogo.

**Recorrido de los datos**

1. **En la pantalla:** cambio → setOrgConfirmada(checked) (:209) → puedeConfirmar pasa a true si además hay contraseña y el texto es ELIMINAR; el DELETE siguiente lleva confirmacion_organizacion: 'ELIMINAR' (se agrega siempre que requiereOrg sea true).
2. **Termina en el navegador:** no llama al backend. ninguna (hace que el siguiente DELETE lleve confirmacion_organizacion)

#### Eliminar mi cuenta

- **Qué botón es:** envío de formulario, definido en `frontend/web/src/components/Perfil/EliminarCuenta.tsx:226 (form onSubmit en :148)`
- **Qué hace:** Elimina la cuenta de forma permanente y cierra la sesión local.
- **Cuándo se ve o se bloquea:** Deshabilitado hasta que haya contraseña, el texto sea exactamente ELIMINAR y, si se pidió, la casilla esté marcada. Mientras envía: spinner y deshabilitado; los campos también.

**Recorrido de los datos**

1. **En la pantalla:** submit → confirmar() (:74) → si !puedeConfirmar o hay envío en curso no hace nada → capturarSesion() → onEliminar(datos). Éxito: 204 sin cuerpo → {estado:'eliminada'}; cuerpo con estado 'pendiente' (202) → {estado:'pendiente'}; cualquier otro cuerpo se trata como error 502. Luego cerrarSesionLocal(sesion); si cerró: toast «Tu cuenta fue eliminada y cerramos tu sesión.» o «Cerramos tu sesión y estamos eliminando tu organización. Este proceso puede tardar y todavía no termina.», y navega a /login. Error (la sesión no se toca): 409 → aparece la casilla de organización y «Eres la última persona titular de tu organización…»; 403 → «No pudimos confirmar tu identidad. Revisa tu contraseña.» bajo la contraseña; 400 → «Revisa los datos e inténtalo de nuevo.»; 503 → «No pudimos completar la eliminación. Tu cuenta sigue activa…»; sin red → «No pudimos conectar con el servidor…»; otro → «No pudimos eliminar tu cuenta. Inténtalo de nuevo.». Una respuesta de otra sesión se ignora.
2. **Qué manda y a dónde:** DELETE /api/usuarios/me/ con {password, confirmacion:'ELIMINAR', confirmacion_organizacion?} — eliminarCuenta() (frontend/shared/src/api/eliminarCuenta.ts:42)
3. **Llamada `DELETE /api/usuarios/me/`**
   - **Capa compartida:** `eliminarCuenta()` en `shared/src/api/eliminarCuenta.ts:42`. Sale con `urlBase` + ruta y, si la ruta es privada, con `Authorization: Bearer`.
   - **Gateway** (`gateway/app/proxy.py`): valida el token (firma, vencimiento y que la sesión siga activa); si no sirve responde 401 y no pasa. Quita el token, pone `X-Usuario-Id`, `X-Organizacion-Id`, `X-Rol`, `X-Sesion-Id` y `X-Correlation-ID`, y la reenvía a `auth`.
   - **Servicio `auth`:** `EliminarCuentaMixin.delete` en `services/auth/app/eliminacion.py:91`. [Paso a paso](backend.md#ruta-delete-api-usuarios-me).
   - **Base de datos y otros:** borra en el modelo `User`; crea filas en `eliminacion_organizacion` o `eliminacion_usuario` y en `consentimiento_disociado`; borra claves en Redis.
   - **Respuesta:** 204 sin cuerpo; o 202 con `operacion_id` y `estado: pendiente` cuando se elimina la organización completa. 503 si no se pudieron revocar las sesiones.
4. **De vuelta en la pantalla:** la respuesta llega a la misma función del paso 1, que actualiza lo que se ve (éxito y error están descritos ahí).
5. **A dónde lleva:** /login (navigate con replace, :96)

#### Cancelar (diálogo «¿Eliminar tu cuenta?»)

- **Qué botón es:** botón de modal, definido en `frontend/web/src/components/Perfil/EliminarCuenta.tsx:223`
- **Qué hace:** Cierra el diálogo y limpia lo escrito, sin llamar a nada.
- **Cuándo se ve o se bloquea:** Deshabilitado mientras se envía.

**Recorrido de los datos**

1. **En la pantalla:** clic → cerrar() (:60): con envío en curso no hace nada; si no, cierra y resetea contraseña, texto, casilla, requiereOrg y errores.
2. **Termina en el navegador:** no llama al backend.

#### Continuar al pago

- **Qué botón es:** botón, definido en `frontend/web/src/components/Planes/AccionesPremium.tsx:34`
- **Qué hace:** Vuelve a la pantalla de pago de la contratación pendiente, con una dirección vigente.
- **Cuándo se ve o se bloquea:** Se ve si hay pendiente (contrato.estado==='pendiente' o idSinCargar !== null). Spinner si operacion==='continuando'; deshabilitado mientras corre cualquier operación.

**Recorrido de los datos**

1. **En la pantalla:** clic → contratacion.continuarPago() (useContratacionPremium.ts:229) → ejecutar('continuando') con candado; espera la restauración del intento guardado → getContratacion(idPendiente) → aplicar(actual). Si sigue pendiente y la URL pasa esUrlCheckoutValida (https, o http en localhost/127.0.0.1/[::1], sin usuario, contraseña ni fragmento) → redirige al pago. Si ya no está pendiente → alPlanCambiar() relee GET /api/usuarios/me/permisos/. URL insegura → «No pudimos abrir el pago de forma segura. Inténtalo de nuevo más tarde.». Error: mensajeDeErrorDeContratacion (403 solo titular, 409 «Ya tienes una contratación pendiente…», 503 no disponible, sin red, genérico) en <p role=alert>.
2. **Qué manda y a dónde:** GET /api/contrataciones/{id}/ — getContratacion() (frontend/shared/src/api/planes.ts:46)
3. **Llamada `GET /api/contrataciones/{id}/`**
   - **Capa compartida:** `getContratacion()` en `shared/src/api/planes.ts:46`. Sale con `urlBase` + ruta y, si la ruta es privada, con `Authorization: Bearer`.
   - **Gateway** (`gateway/app/proxy.py`): valida el token (firma, vencimiento y que la sesión siga activa); si no sirve responde 401 y no pasa. Quita el token, pone `X-Usuario-Id`, `X-Organizacion-Id`, `X-Rol`, `X-Sesion-Id` y `X-Correlation-ID`, y la reenvía a `auth`.
   - **Servicio `auth`:** `ContratacionDetalleView.get` en `services/auth/app/contrataciones.py:106`. [Paso a paso](backend.md#ruta-get-api-contrataciones-id).
   - **Base de datos y otros:** lee `contratacion`.
   - **Respuesta:** 200 con la contratación y su estado. 404 si no existe o es de otra organización.
4. **De vuelta en la pantalla:** la respuesta llega a la misma función del paso 1, que actualiza lo que se ve (éxito y error están descritos ahí).
5. **A dónde lleva:** externa: window.location.assign(url_checkout) en la misma pestaña (hooks/useContratacionPremium.ts:31); el pago vuelve a /planes/retorno

#### Verificar estado (con contratación pendiente)

- **Qué botón es:** botón, definido en `frontend/web/src/components/Planes/AccionesPremium.tsx:42`
- **Qué hace:** Consulta cómo va la contratación pendiente y vuelve a leer el plan.
- **Cuándo se ve o se bloquea:** Se ve con pendiente. Spinner si 'verificando'; deshabilitado con cualquier operación en curso.

**Recorrido de los datos**

1. **En la pantalla:** clic → contratacion.verificar() (useContratacionPremium.ts:250) → ejecutar('verificando') → getContratacion(idPendiente) y aplicar (si ya no está pendiente se borra el intento guardado en localStorage) → alPlanCambiar() relee permisos. En pantalla cambia el bloque según el estado nuevo (pendiente, aviso de activación, texto de cancelada/fallida o plan Premium). Error: mensaje en role=alert.
2. **Qué manda y a dónde:** GET /api/contrataciones/{id}/ — getContratacion(); luego GET /api/usuarios/me/permisos/ — getPermisosPlan() vía reintentar
3. **Llamada `GET /api/contrataciones/{id}/`**
   - **Capa compartida:** `getContratacion()` en `shared/src/api/planes.ts:46`. Sale con `urlBase` + ruta y, si la ruta es privada, con `Authorization: Bearer`.
   - **Gateway** (`gateway/app/proxy.py`): valida el token (firma, vencimiento y que la sesión siga activa); si no sirve responde 401 y no pasa. Quita el token, pone `X-Usuario-Id`, `X-Organizacion-Id`, `X-Rol`, `X-Sesion-Id` y `X-Correlation-ID`, y la reenvía a `auth`.
   - **Servicio `auth`:** `ContratacionDetalleView.get` en `services/auth/app/contrataciones.py:106`. [Paso a paso](backend.md#ruta-get-api-contrataciones-id).
   - **Base de datos y otros:** lee `contratacion`.
   - **Respuesta:** 200 con la contratación y su estado. 404 si no existe o es de otra organización.
4. **Llamada `GET /api/usuarios/me/permisos/`**
   - **Capa compartida:** `getPermisosPlan()` en `shared/src/api/planes.ts:24`. Sale con `urlBase` + ruta y, si la ruta es privada, con `Authorization: Bearer`.
   - **Gateway** (`gateway/app/proxy.py`): valida el token (firma, vencimiento y que la sesión siga activa); si no sirve responde 401 y no pasa. Quita el token, pone `X-Usuario-Id`, `X-Organizacion-Id`, `X-Rol`, `X-Sesion-Id` y `X-Correlation-ID`, y la reenvía a `auth`.
   - **Servicio `auth`:** `PermisosPlanView.get` en `services/auth/app/permisos_plan.py:40`. [Paso a paso](backend.md#ruta-get-api-usuarios-me-permisos).
   - **Base de datos y otros:** lee el modelo `User` y el plan vigente de la organización.
   - **Respuesta:** 200 con `plan` (`free` o `premium`) y `features`, con `Cache-Control: no-store`.
5. **De vuelta en la pantalla:** la respuesta llega a la misma función del paso 1, que actualiza lo que se ve (éxito y error están descritos ahí).

#### Cancelar contratación

- **Qué botón es:** botón, definido en `frontend/web/src/components/Planes/AccionesPremium.tsx:51`
- **Qué hace:** Cancela la contratación pendiente.
- **Cuándo se ve o se bloquea:** Se ve con pendiente. Sin spinner propio y sin confirmación previa; deshabilitado mientras corre cualquier operación.

**Recorrido de los datos**

1. **En la pantalla:** clic → contratacion.cancelar() (useContratacionPremium.ts:263) → ejecutar('cancelando') → cancelarContratacion(idPendiente) → aplicar(actual) (borra el intento guardado) → alPlanCambiar(). En pantalla desaparecen los tres botones de pendiente, sale «No se hizo ningún cobro. Puedes volver a intentarlo cuando quieras.» y, cuando los permisos vuelven a decir gratuito, reaparece «Mejorar a Premium». Error: mensaje en role=alert.
2. **Qué manda y a dónde:** POST /api/contrataciones/{id}/cancelar/ — cancelarContratacion() (frontend/shared/src/api/planes.ts:48); luego GET /api/usuarios/me/permisos/
3. **Llamada `POST /api/contrataciones/{id}/cancelar/`**
   - **Capa compartida:** `cancelarContratacion()` en `shared/src/api/planes.ts:48`. Sale con `urlBase` + ruta y, si la ruta es privada, con `Authorization: Bearer`.
   - **Gateway** (`gateway/app/proxy.py`): valida el token (firma, vencimiento y que la sesión siga activa); si no sirve responde 401 y no pasa. Quita el token, pone `X-Usuario-Id`, `X-Organizacion-Id`, `X-Rol`, `X-Sesion-Id` y `X-Correlation-ID`, y la reenvía a `auth`.
   - **Servicio `auth`:** `CancelarContratacionView.post` en `services/auth/app/contrataciones.py:118`. [Paso a paso](backend.md#ruta-post-api-contrataciones-id-cancelar).
   - **Base de datos y otros:** actualiza `contratacion`.
   - **Respuesta:** 200 con la contratación cancelada. 400 si la transición no corresponde, 404 si no existe.
4. **Llamada `GET /api/usuarios/me/permisos/`**
   - **Capa compartida:** `getPermisosPlan()` en `shared/src/api/planes.ts:24`. Sale con `urlBase` + ruta y, si la ruta es privada, con `Authorization: Bearer`.
   - **Gateway** (`gateway/app/proxy.py`): valida el token (firma, vencimiento y que la sesión siga activa); si no sirve responde 401 y no pasa. Quita el token, pone `X-Usuario-Id`, `X-Organizacion-Id`, `X-Rol`, `X-Sesion-Id` y `X-Correlation-ID`, y la reenvía a `auth`.
   - **Servicio `auth`:** `PermisosPlanView.get` en `services/auth/app/permisos_plan.py:40`. [Paso a paso](backend.md#ruta-get-api-usuarios-me-permisos).
   - **Base de datos y otros:** lee el modelo `User` y el plan vigente de la organización.
   - **Respuesta:** 200 con `plan` (`free` o `premium`) y `features`, con `Cache-Control: no-store`.
5. **De vuelta en la pantalla:** la respuesta llega a la misma función del paso 1, que actualiza lo que se ve (éxito y error están descritos ahí).

#### Verificar estado (pago aprobado, plan aún gratuito)

- **Qué botón es:** botón, definido en `frontend/web/src/components/Planes/AccionesPremium.tsx:62`
- **Qué hace:** Vuelve a leer el plan cuando el pago ya se confirmó pero el plan todavía no es Premium.
- **Cuándo se ve o se bloquea:** Se ve si no hay pendiente y avisoActivacion (contrato.estado==='exitosa' y el plan no es premium; se mantiene mientras se recargan los permisos). Spinner si 'verificando'; deshabilitado con operación en curso.

**Recorrido de los datos**

1. **En la pantalla:** clic → contratacion.verificar() → sin idPendiente va directo a alPlanCambiar() → usePermisosPlan relee. Si el servidor ya dice premium, desaparece el aviso y la tarjeta muestra «Plan Premium»; si no, sigue «El pago está confirmado, pero tu plan todavía aparece como gratuito…».
2. **Qué manda y a dónde:** GET /api/usuarios/me/permisos/ — getPermisosPlan() (sin idPendiente no se consulta la contratación)
3. **Llamada `GET /api/usuarios/me/permisos/`**
   - **Capa compartida:** `getPermisosPlan()` en `shared/src/api/planes.ts:24`. Sale con `urlBase` + ruta y, si la ruta es privada, con `Authorization: Bearer`.
   - **Gateway** (`gateway/app/proxy.py`): valida el token (firma, vencimiento y que la sesión siga activa); si no sirve responde 401 y no pasa. Quita el token, pone `X-Usuario-Id`, `X-Organizacion-Id`, `X-Rol`, `X-Sesion-Id` y `X-Correlation-ID`, y la reenvía a `auth`.
   - **Servicio `auth`:** `PermisosPlanView.get` en `services/auth/app/permisos_plan.py:40`. [Paso a paso](backend.md#ruta-get-api-usuarios-me-permisos).
   - **Base de datos y otros:** lee el modelo `User` y el plan vigente de la organización.
   - **Respuesta:** 200 con `plan` (`free` o `premium`) y `features`, con `Cache-Control: no-store`.
4. **De vuelta en la pantalla:** la respuesta llega a la misma función del paso 1, que actualiza lo que se ve (éxito y error están descritos ahí).

#### Mejorar a Premium

- **Qué botón es:** botón, definido en `frontend/web/src/components/Planes/AccionesPremium.tsx:80`
- **Qué hace:** Inicia la contratación del plan Premium y manda a la pantalla de pago.
- **Cuándo se ve o se bloquea:** Se ve solo si el servidor confirmó plan gratuito, no hay pendiente, no hay aviso de activación y no se está recuperando un intento guardado (ahí dice «Comprobando si tienes un pago pendiente…»). Deshabilitado si hay operación en curso o si el contexto tiene usuario y su rol no es 'titular' (AccionesPremium.tsx:24: `!usuario || usuario.rol === 'titular'`; sin usuario en el contexto queda habilitado y decide el servidor con 403). Si no es titular sale «Solo la persona titular de la organización puede contratar Premium.». Spinner si 'iniciando'. Debajo sale «Precio de demostración: no se hace ningún cobro real.» si GET /api/planes/ dijo precio_demo.

**Recorrido de los datos**

1. **En la pantalla:** clic → contratacion.contratar() (useContratacionPremium.ts:180) → ejecutar('iniciando') espera la restauración del intento guardado → si ya hay una exitosa conocida, solo relee el plan; si hay una pendiente conocida, muestra «Ya tienes una contratación pendiente. Verifica su estado o cancélala.» → crea (o reutiliza) la clave de idempotencia y la guarda en localStorage ANTES de pedir → iniciarContratacion(clave) → guarda el id, aplicar(nuevo). Si quedó pendiente y la URL es válida → redirige al pago; si no quedó pendiente → relee permisos; URL inválida → «No pudimos abrir el pago de forma segura…». Error: 409 → «Ya tienes una contratación pendiente, pero no pudimos encontrarla en este navegador.»; 403 → solo titular; 503 → no disponible por ahora; sin red; genérico. Todo en role=alert bajo los botones.
2. **Qué manda y a dónde:** POST /api/contrataciones/ con {plan_codigo:'premium', clave_idempotencia} — iniciarContratacion() (frontend/shared/src/api/planes.ts:42)
3. **Llamada `POST /api/contrataciones/`**
   - **Capa compartida:** `iniciarContratacion()` en `shared/src/api/planes.ts:42`. Sale con `urlBase` + ruta y, si la ruta es privada, con `Authorization: Bearer`.
   - **Gateway** (`gateway/app/proxy.py`): valida el token (firma, vencimiento y que la sesión siga activa); si no sirve responde 401 y no pasa. Quita el token, pone `X-Usuario-Id`, `X-Organizacion-Id`, `X-Rol`, `X-Sesion-Id` y `X-Correlation-ID`, y la reenvía a `auth`.
   - **Servicio `auth`:** `ContratacionesView.post` en `services/auth/app/contrataciones.py:78`. [Paso a paso](backend.md#ruta-post-api-contrataciones).
   - **Base de datos y otros:** lee `plan` y `organizacion`; crea una fila en `contratacion`.
   - **Respuesta:** 201 con la contratación (incluye la dirección de pago), o 200 si era una repetición. 403, 409 o 503 según el caso.
4. **De vuelta en la pantalla:** la respuesta llega a la misma función del paso 1, que actualiza lo que se ve (éxito y error están descritos ahí).
5. **A dónde lleva:** externa: window.location.assign(url_checkout) en la misma pestaña; el pago vuelve a /planes/retorno?contratacion_id=…

### Ajustes (Configuración)

- **Ruta de la web:** /configuracion
- **Archivo:** frontend/web/src/pages/ConfiguracionPage.tsx

**Archivos que arman esta pantalla:** `pages/ConfiguracionPage.tsx`, `components/Configuracion/PreferenciasAvisos.tsx`, `components/Configuracion/RecolectoresDeUso.tsx`, `components/Planes/PlanPremium.tsx`, `hooks/useTema.ts`, `components/Perfil/EliminarCuenta.tsx`, `hooks/useAvisoAlSalir.ts`, `utils/mensajes.ts`, `hooks/usePlanPremium.ts`, `components/Planes/AccionesPremium.tsx`, `hooks/useContratacionPremium.ts`, `hooks/usePermisosPlan.ts`, `components/Planes/reglasContratacion.ts`, `components/Planes/almacenIntentoContratacion.ts`

**De dónde salen los datos**

| Dato o llamada | De dónde sale | Función que lo trae | Dónde se usa |
|---|---|---|---|
| GET `/api/preferencias-alertas/` | servicio `notifications` | `getPreferenciasAlertas()` · shared/src/api/preferencias.ts:45 | `components/Configuracion/PreferenciasAvisos.tsx:98` |
| PATCH `/api/preferencias-alertas/` | servicio `notifications` | `guardarPreferenciasAlertas()` · shared/src/api/preferencias.ts:54 | `components/Configuracion/PreferenciasAvisos.tsx:152` |
| `localStorage` clave `CLAVE_TEMA` (getItem) | el navegador de la persona | — | `hooks/useTema.ts:14` |
| `localStorage` clave `CLAVE_TEMA` (setItem) | el navegador de la persona | — | `hooks/useTema.ts:43` |
| constante `ELIMINAR_CUENTA_WEB_DISPONIBLE` = true | fija en la capa compartida | shared/src/api/eliminarCuenta.ts:12 | `components/Perfil/EliminarCuenta.tsx:42` |
| DELETE `/api/usuarios/me/` | servicio `auth` | `eliminarCuenta()` · shared/src/api/eliminarCuenta.ts:42 | `components/Perfil/EliminarCuenta.tsx:28, 41` |
| POST `/api/contrataciones/{id}/cancelar/` | servicio `auth` | `cancelarContratacion()` · shared/src/api/planes.ts:48 | `hooks/useContratacionPremium.ts:267` |
| GET `/api/contrataciones/{id}/` | servicio `auth` | `getContratacion()` · shared/src/api/planes.ts:46 | `hooks/useContratacionPremium.ts:130, 233, 254` |
| GET `/api/planes/` | servicio `auth` | `getPlanes()` · shared/src/api/planes.ts:25 | `hooks/useContratacionPremium.ts:80` |
| POST `/api/contrataciones/` | servicio `auth` | `iniciarContratacion()` · shared/src/api/planes.ts:42 | `hooks/useContratacionPremium.ts:200` |
| GET `/api/usuarios/me/permisos/` | servicio `auth` | `getPermisosPlan()` · shared/src/api/planes.ts:24 | `hooks/usePermisosPlan.ts:29` |

**Variables**

| Variable | Qué es | Valor inicial | Dónde se define | Quién la cambia |
|---|---|---|---|---|
| `[tema, setTema]` | viene del hook o contexto `useTema` | lo entrega `useTema` | `pages/ConfiguracionPage.tsx:14` | la cambia `useTema` por dentro |
| `carga` | estado (useState) | { tipo: 'cargando' } | `components/Configuracion/PreferenciasAvisos.tsx:73` | `setCarga` en líneas 97, 101, 105, 159 |
| `editadas` | estado (useState) | null | `components/Configuracion/PreferenciasAvisos.tsx:74` | `setEditadas` en líneas 102, 132, 137, 160 |
| `intento` | estado (useState) | 0 | `components/Configuracion/PreferenciasAvisos.tsx:75` | `setIntento` en líneas 180 |
| `guardando` | estado (useState) | false | `components/Configuracion/PreferenciasAvisos.tsx:76` | `setGuardando` en líneas 149, 168 |
| `errorGuardado` | estado (useState) | null | `components/Configuracion/PreferenciasAvisos.tsx:77` | `setErrorGuardado` en líneas 133, 138, 150, 165 |
| `sesion` | estado (useState) | capturarSesion | `components/Configuracion/PreferenciasAvisos.tsx:92` | no tiene función para cambiarla |
| `guardandoRef` | referencia (useRef) | false | `components/Configuracion/PreferenciasAvisos.tsx:79` | `.current` asignado en líneas 148, 167 |
| `montado` | referencia (useRef) | true | `components/Configuracion/PreferenciasAvisos.tsx:80` | `.current` asignado en líneas 82, 84 |
| `hayCambiosRef` | referencia (useRef) | false | `components/Configuracion/PreferenciasAvisos.tsx:117` | `.current` asignado en líneas 119, 158, 188 |
| `navegacionActual` | referencia (useRef) | navegacion | `components/Configuracion/PreferenciasAvisos.tsx:126` | `.current` asignado en líneas 128 |
| `toast` | viene del hook o contexto `useToast` | lo entrega `useToast` | `components/Configuracion/PreferenciasAvisos.tsx:72` | la cambia `useToast` por dentro |
| `CANALES` | constante del archivo | (lista; ver el código) | `components/Configuracion/PreferenciasAvisos.tsx:28` | fija en el código |
| `TIPOS` | constante del archivo | > string }[] = [ | `components/Configuracion/PreferenciasAvisos.tsx:35` | fija en el código |
| `MENSAJE_ERROR_CARGA` | constante del archivo | 'No pudimos cargar tus avisos. Intenta de nuevo.' | `components/Configuracion/PreferenciasAvisos.tsx:51` | fija en el código |
| `RECOLECTORES` | constante del archivo | (lista; ver el código) | `components/Configuracion/RecolectoresDeUso.tsx:14` | fija en el código |
| `ESTADO_SIN_EVIDENCIA` | constante del archivo | 'Todavía no recibimos su estado' | `components/Configuracion/RecolectoresDeUso.tsx:38` | fija en el código |
| `{ estado, reintentar, esPremium, contratacion, esGratuitoConfirmado, avisoActivacion }` | viene del hook o contexto `usePlanPremium` | lo entrega `usePlanPremium` | `components/Planes/PlanPremium.tsx:11` | la cambia `usePlanPremium` por dentro |
| `tema` | estado (useState) | leerTemaInicial | `hooks/useTema.ts:38` | `setTema` (se pasa a un hijo o no se llama aquí) |
| `CLAVE_TEMA` | constante del archivo | 'oag-tema' | `hooks/useTema.ts:6` | fija en el código |
| `abierto` | estado (useState) | false | `components/Perfil/EliminarCuenta.tsx:48` | `setAbierto` en líneas 62, 135 |
| `password` | estado (useState) | '' | `components/Perfil/EliminarCuenta.tsx:49` | `setPassword` en líneas 63, 188 |
| `texto` | estado (useState) | '' | `components/Perfil/EliminarCuenta.tsx:50` | `setTexto` en líneas 64, 200 |
| `requiereOrg` | estado (useState) | false | `components/Perfil/EliminarCuenta.tsx:51` | `setRequiereOrg` en líneas 65, 102 |
| `orgConfirmada` | estado (useState) | false | `components/Perfil/EliminarCuenta.tsx:52` | `setOrgConfirmada` en líneas 66, 209 |
| `enviando` | estado (useState) | false | `components/Perfil/EliminarCuenta.tsx:53` | `setEnviando` en líneas 78, 119 |
| `errorPassword` | estado (useState) | null | `components/Perfil/EliminarCuenta.tsx:54` | `setErrorPassword` en líneas 67, 79, 107, 189 |
| `errorGeneral` | estado (useState) | null | `components/Perfil/EliminarCuenta.tsx:55` | `setErrorGeneral` en líneas 68, 80, 103, 109, 111, 113, 115 |
| `enviandoRef` | referencia (useRef) | false | `components/Perfil/EliminarCuenta.tsx:58` | `.current` asignado en líneas 77, 118 |
| `toast` | viene del hook o contexto `useToast` | lo entrega `useToast` | `components/Perfil/EliminarCuenta.tsx:45` | la cambia `useToast` por dentro |
| `{ cerrarSesionLocal, capturarSesion }` | viene del hook o contexto `useAuth` | lo entrega `useAuth` | `components/Perfil/EliminarCuenta.tsx:46` | la cambia `useAuth` por dentro |
| `PALABRA` | constante del archivo | 'ELIMINAR' as const | `components/Perfil/EliminarCuenta.tsx:19` | fija en el código |
| `MENSAJE_ELIMINADA` | constante del archivo | 'Tu cuenta fue eliminada y cerramos tu sesión.' | `components/Perfil/EliminarCuenta.tsx:21` | fija en el código |
| `MENSAJE_PENDIENTE` | constante del archivo | 'Cerramos tu sesión y estamos eliminando tu organización. Este proces… | `components/Perfil/EliminarCuenta.tsx:22` | fija en el código |
| `className, onEliminar, disponible` | props (`EliminarCuentaProps`) | las pasa el componente que lo monta | `components/Perfil/EliminarCuenta.tsx:25` | las cambia el componente padre |
| `MENSAJE_SIN_RED` | constante del archivo | 'No pudimos conectar con el servidor. Revisa tu conexión e inténtalo … | `utils/mensajes.ts:7` | fija en el código |
| `{ usuario, actualizarUsuario, capturarSesion }` | viene del hook o contexto `useAuth` | lo entrega `useAuth` | `hooks/usePlanPremium.ts:13` | la cambia `useAuth` por dentro |
| `{ estado, reintentar }` | viene del hook o contexto `usePermisosPlan` | lo entrega `usePermisosPlan` | `hooks/usePlanPremium.ts:14` | la cambia `usePermisosPlan` por dentro |
| `contratacion` | viene del hook o contexto `useContratacionPremium` | lo entrega `useContratacionPremium` | `hooks/usePlanPremium.ts:15` | la cambia `useContratacionPremium` por dentro |
| `{ usuario }` | viene del hook o contexto `useAuth` | lo entrega `useAuth` | `components/Planes/AccionesPremium.tsx:22` | la cambia `useAuth` por dentro |
| `MENSAJE_SOLO_TITULAR` | constante del archivo | 'Solo la persona titular de la organización puede contratar Premium.' | `components/Planes/AccionesPremium.tsx:7` | fija en el código |
| `contratacion, esGratuitoConfirmado, avisoActivacion` | props (`AccionesPremiumProps`) | las pasa el componente que lo monta | `components/Planes/AccionesPremium.tsx:9` | las cambia el componente padre |
| `contrato` | estado (useState) | null | `hooks/useContratacionPremium.ts:52` | `setContrato` en líneas 108, 122 |
| `idSinCargar` | estado (useState) | null | `hooks/useContratacionPremium.ts:54` | `setIdSinCargar` en líneas 100 |
| `operacion` | estado (useState) | null | `hooks/useContratacionPremium.ts:55` | `setOperacion` en líneas 160, 172 |
| `mensajeError` | estado (useState) | null | `hooks/useContratacionPremium.ts:56` | `setMensajeError` en líneas 140, 161, 168, 190, 203, 217, 241 |
| `precioDemo` | estado (useState) | null | `hooks/useContratacionPremium.ts:58` | `setPrecioDemo` en líneas 83 |
| `recuperando` | estado (useState) | false | `hooks/useContratacionPremium.ts:65` | `setRecuperando` en líneas 126, 143 |
| `claveActual` | referencia (useRef) | null | `hooks/useContratacionPremium.ts:59` | `.current` asignado en líneas 111, 125, 135 |
| `enCurso` | referencia (useRef) | false | `hooks/useContratacionPremium.ts:60` | `.current` asignado en líneas 159, 171 |
| `montado` | referencia (useRef) | true | `hooks/useContratacionPremium.ts:61` | `.current` asignado en líneas 71, 73 |
| `restauracion` | referencia (useRef) | Promise.resolve() | `hooks/useContratacionPremium.ts:63` | `.current` asignado en líneas 127 |
| `contratoConocido` | referencia (useRef) | null | `hooks/useContratacionPremium.ts:67` | `.current` asignado en líneas 107, 121 |
| `idSinCargarConocido` | referencia (useRef) | null | `hooks/useContratacionPremium.ts:68` | `.current` asignado en líneas 99 |
| `almacen` | derivada (useMemo) | se calcula | `hooks/useContratacionPremium.ts:50` | se recalcula sola cuando cambian sus dependencias |
| `{ usuario, capturarSesion }` | viene del hook o contexto `useAuth` | lo entrega `useAuth` | `hooks/useContratacionPremium.ts:48` | la cambia `useAuth` por dentro |
| `sesion` | estado (useState) | capturarSesion | `hooks/usePermisosPlan.ts:21` | no tiene función para cambiarla |
| `intento` | estado (useState) | 0 | `hooks/usePermisosPlan.ts:22` | `setIntento` en líneas 41 |
| `estado` | estado (useState) | { tipo: 'cargando' } | `hooks/usePermisosPlan.ts:23` | `setEstado` en líneas 28, 31, 34 |
| `{ capturarSesion }` | viene del hook o contexto `useAuth` | lo entrega `useAuth` | `hooks/usePermisosPlan.ts:19` | la cambia `useAuth` por dentro |
| `MENSAJE_ERROR_PLAN` | constante del archivo | 'No pudimos comprobar tu plan. Intenta de nuevo.' | `hooks/usePermisosPlan.ts:5` | fija en el código |
| `EQUIPOS_LOCALES` | constante del archivo | ['localhost', '127.0.0.1', '[::1]'] | `components/Planes/reglasContratacion.ts:5` | fija en el código |
| `MENSAJE_CHECKOUT_INSEGURO` | constante del archivo | 'No pudimos abrir el pago de forma segura. Inténtalo de nuevo más tar… | `components/Planes/reglasContratacion.ts:38` | fija en el código |
| `MENSAJE_CONTRATACION_PENDIENTE` | constante del archivo | 'Ya tienes una contratación pendiente. Verifica su estado o cancélala… | `components/Planes/reglasContratacion.ts:39` | fija en el código |
| `MENSAJE_PENDIENTE_NO_RECUPERABLE` | constante del archivo | 'Ya tienes una contratación pendiente, pero no pudimos encontrarla en… | `components/Planes/reglasContratacion.ts:40` | fija en el código |
| `MENSAJE_NO_RECUPERO_PENDIENTE` | constante del archivo | 'No pudimos recuperar el estado de tu contratación pendiente. Puedes … | `components/Planes/reglasContratacion.ts:42` | fija en el código |
| `MENSAJE_PLAN_ACTIVANDO` | constante del archivo | 'El pago está confirmado, pero tu plan todavía aparece como gratuito.… | `components/Planes/reglasContratacion.ts:44` | fija en el código |
| `TEXTO_PRECIO_DEMO` | constante del archivo | 'Precio de demostración: no se hace ningún cobro real.' | `components/Planes/reglasContratacion.ts:46` | fija en el código |
| `TEXTOS_CONTRATACION` | constante del archivo | (objeto; ver el código) | `components/Planes/reglasContratacion.ts:49` | fija en el código |
| `PREFIJO_CLAVE` | constante del archivo | 'contratacion_pendiente_' | `components/Planes/almacenIntentoContratacion.ts:10` | fija en el código |

**Controles**

#### Reintentar (carga de avisos)

- **Qué botón es:** botón, definido en `frontend/web/src/components/ui/ErrorConReintento.tsx:18 (usado en components/Configuracion/PreferenciasAvisos.tsx:180)`
- **Qué hace:** Vuelve a cargar las preferencias de avisos.
- **Cuándo se ve o se bloquea:** Solo si la carga falló.

**Recorrido de los datos**

1. **En la pantalla:** clic → setIntento(+1) → el efecto (PreferenciasAvisos.tsx:95) pone «Cargando tus avisos…» y llama getPreferenciasAlertas(). Éxito: aparecen los interruptores. Error: vuelve «No pudimos cargar tus avisos. Intenta de nuevo.» (o el de sin red) con el botón.
2. **Qué manda y a dónde:** GET /api/preferencias-alertas/ — getPreferenciasAlertas() (frontend/shared/src/api/preferencias.ts:45)
3. **Llamada `GET /api/preferencias-alertas/`**
   - **Capa compartida:** `getPreferenciasAlertas()` en `shared/src/api/preferencias.ts:45`. Sale con `urlBase` + ruta y, si la ruta es privada, con `Authorization: Bearer`.
   - **Gateway** (`gateway/app/proxy.py`): valida el token (firma, vencimiento y que la sesión siga activa); si no sirve responde 401 y no pasa. Quita el token, pone `X-Usuario-Id`, `X-Organizacion-Id`, `X-Rol`, `X-Sesion-Id` y `X-Correlation-ID`, y la reenvía a `notifications`.
   - **Servicio `notifications`:** `PreferenciasNotificacionView.get` en `services/notifications/notifications/views.py:233`. [Paso a paso](backend.md#ruta-get-api-preferencias-alertas).
   - **Base de datos y otros:** lee o crea una fila en `preferencia_notificacion`; consulta `usuario_eliminado`.
   - **Respuesta:** 200 con las preferencias propias.
4. **De vuelta en la pantalla:** la respuesta llega a la misma función del paso 1, que actualiza lo que se ve (éxito y error están descritos ahí).

#### Por correo / Notificaciones push / Dentro de la app (interruptores «Por dónde»; aria-label = la etiqueta)

- **Qué botón es:** interruptor (button role=switch), definido en `frontend/web/src/components/Configuracion/PreferenciasAvisos.tsx:274 (instanciados en :200)`
- **Qué hace:** Enciende o apaga un canal en el borrador local (por_email, por_push, en_la_app). No guarda solo.
- **Cuándo se ve o se bloquea:** Visibles con las preferencias cargadas. Deshabilitados mientras se guarda.

**Recorrido de los datos**

1. **En la pantalla:** clic → onChange(!activo) → cambiar(clave, valor) (:131) actualiza `editadas` y limpia el error de guardado → el pie pasa a «Tienes cambios sin guardar.» y se habilitan «Descartar» y «Guardar cambios». Con los tres apagados sale «Con todos los canales apagados no te llega ningún aviso.». Un canal que no está en canales_disponibles muestra «Todavía no lo enviamos. Si lo activas, queda guardado para cuando esté listo.».
2. **Termina en el navegador:** no llama al backend. ninguna (viaja al apretar «Guardar cambios»)

#### Antes de cada cobro / Cuando termina una prueba gratis / Alza de tarifa / Posible doble cobro / Presupuesto excedido (interruptores «De qué»)

- **Qué botón es:** interruptor (button role=switch), definido en `frontend/web/src/components/Configuracion/PreferenciasAvisos.tsx:274 (instanciados en :221)`
- **Qué hace:** Enciende o apaga un tipo de aviso en el borrador local (avisar_proximo_cobro, avisar_fin_prueba, avisar_alza_tarifa, avisar_doble_cobro, avisar_presupuesto_excedido).
- **Cuándo se ve o se bloquea:** Visibles con las preferencias cargadas. Deshabilitados mientras se guarda.

**Recorrido de los datos**

1. **En la pantalla:** clic → cambiar(clave, valor) → cambia el borrador; el pie indica cambios sin guardar.
2. **Termina en el navegador:** no llama al backend. ninguna (viaja al apretar «Guardar cambios»)

#### Descartar

- **Qué botón es:** botón, definido en `frontend/web/src/components/Configuracion/PreferenciasAvisos.tsx:245`
- **Qué hace:** Devuelve los interruptores a lo último guardado.
- **Cuándo se ve o se bloquea:** Deshabilitado si no hay cambios o si se está guardando.

**Recorrido de los datos**

1. **En la pantalla:** clic → descartar() (:136) → editadas = preferenciasEditables(guardadas), limpia el error → el pie vuelve a «Guardado · <fecha>».
2. **Termina en el navegador:** no llama al backend.

#### Guardar cambios

- **Qué botón es:** botón, definido en `frontend/web/src/components/Configuracion/PreferenciasAvisos.tsx:248`
- **Qué hace:** Guarda en el servidor solo las preferencias que cambiaron.
- **Cuándo se ve o se bloquea:** Deshabilitado si no hay cambios. Mientras guarda: spinner y deshabilitado (doble clic bloqueado por guardandoRef).

**Recorrido de los datos**

1. **En la pantalla:** clic → guardar() (:141) → comprueba que la sesión siga siendo la del montaje → cambiosDePreferencias(guardadas, editadas) → guardarPreferenciasAlertas(enviar). Éxito: lo que devuelve el servidor reemplaza lo guardado y el borrador, toast «Guardamos tus avisos.», el pie muestra «Guardado · <fecha>» y, si el bloqueo de navegación estaba activo, proceed(). Error: los interruptores conservan lo editado y sale <p role=alert>: sin red → MENSAJE_SIN_RED; 400 con mensaje → «No se guardó: <mensaje>»; otro → «No pudimos guardar tus cambios. Siguen aquí: intenta de nuevo.».
2. **Qué manda y a dónde:** PATCH /api/preferencias-alertas/ con solo las claves cambiadas — guardarPreferenciasAlertas() (frontend/shared/src/api/preferencias.ts:54)
3. **Llamada `PATCH /api/preferencias-alertas/`**
   - **Capa compartida:** `guardarPreferenciasAlertas()` en `shared/src/api/preferencias.ts:54`. Sale con `urlBase` + ruta y, si la ruta es privada, con `Authorization: Bearer`.
   - **Gateway** (`gateway/app/proxy.py`): valida el token (firma, vencimiento y que la sesión siga activa); si no sirve responde 401 y no pasa. Quita el token, pone `X-Usuario-Id`, `X-Organizacion-Id`, `X-Rol`, `X-Sesion-Id` y `X-Correlation-ID`, y la reenvía a `notifications`.
   - **Servicio `notifications`:** `PreferenciasNotificacionView.patch` en `services/notifications/notifications/views.py:237`. [Paso a paso](backend.md#ruta-patch-api-preferencias-alertas).
   - **Base de datos y otros:** actualiza `preferencia_notificacion`.
   - **Respuesta:** 200 con las preferencias actualizadas. 400 con los errores.
4. **De vuelta en la pantalla:** la respuesta llega a la misma función del paso 1, que actualiza lo que se ve (éxito y error están descritos ahí).
5. **A dónde lleva:** no navega por sí mismo; si había una navegación retenida por cambios sin guardar, la deja seguir tras guardar

#### Seguir editando (aviso «Tienes cambios sin guardar. Si sales ahora, se pierden.»)

- **Qué botón es:** botón, definido en `frontend/web/src/components/subscriptions/AvisoCambiosSinGuardar.tsx:37 (usado en PreferenciasAvisos.tsx:185)`
- **Qué hace:** Anula la navegación retenida y deja a la persona en Ajustes con sus cambios.
- **Cuándo se ve o se bloquea:** Solo cuando se intentó ir a otra ruta (otro pathname) con cambios sin guardar (navegacion.state === 'blocked').

**Recorrido de los datos**

1. **En la pantalla:** clic → onSeguirEditando → navegacion.reset() (useBlocker) → el aviso desaparece y el foco vuelve a donde estaba.
2. **Termina en el navegador:** no llama al backend.
3. **A dónde lleva:** no navega (anula la navegación pendiente)

#### Descartar cambios (aviso de cambios sin guardar)

- **Qué botón es:** botón, definido en `frontend/web/src/components/subscriptions/AvisoCambiosSinGuardar.tsx:48 (usado en PreferenciasAvisos.tsx:187)`
- **Qué hace:** Bota los cambios de avisos y sigue con la navegación retenida.
- **Cuándo se ve o se bloquea:** Solo con navegación bloqueada por cambios sin guardar.

**Recorrido de los datos**

1. **En la pantalla:** clic → onDescartar → hayCambiosRef=false, descartar(), navegacion.proceed() → se cambia de página.
2. **Termina en el navegador:** no llama al backend.
3. **A dónde lleva:** la ruta a la que la persona intentaba ir

#### Oscuro

- **Qué botón es:** botón de alternancia (aria-pressed), definido en `frontend/web/src/pages/ConfiguracionPage.tsx:27`
- **Qué hace:** Pone el tema oscuro en toda la app y lo guarda en el navegador.
- **Cuándo se ve o se bloquea:** Siempre visible y habilitado. Sin localStorage el tema se aplica pero no se recuerda.

**Recorrido de los datos**

1. **En la pantalla:** clic → setTema('oscuro') → efecto de useTema (hooks/useTema.ts:40): aplicarTema pone data-tema en <html> y actualiza el meta theme-color; guarda en localStorage. El botón queda marcado activo.
2. **Termina en el navegador:** no llama al backend. ninguna (localStorage 'oag-tema')

#### Claro

- **Qué botón es:** botón de alternancia (aria-pressed), definido en `frontend/web/src/pages/ConfiguracionPage.tsx:36`
- **Qué hace:** Pone el tema claro en toda la app y lo guarda en el navegador.
- **Cuándo se ve o se bloquea:** Siempre visible y habilitado.

**Recorrido de los datos**

1. **En la pantalla:** clic → setTema('claro') → mismo efecto de useTema.
2. **Termina en el navegador:** no llama al backend. ninguna (localStorage 'oag-tema')

#### Ver cuentas conectadas

- **Qué botón es:** enlace (BotonEnlace → Link), definido en `frontend/web/src/pages/ConfiguracionPage.tsx:61`
- **Qué hace:** Lleva a la página de cuentas de correo conectadas.
- **Cuándo se ve o se bloquea:** Siempre visible.

**Recorrido de los datos**

1. **En la pantalla:** clic → Link a /cuentas. Con cambios de avisos sin guardar, useBlocker retiene la navegación y aparece el aviso de cambios sin guardar.
2. **Termina en el navegador:** no llama al backend.
3. **A dónde lleva:** /cuentas

#### Descargar (fila «Exportar mis datos»)

- **Qué botón es:** botón, definido en `frontend/web/src/pages/ConfiguracionPage.tsx:71`
- **Qué hace:** Nada: deshabilitado fijo, sin onClick (TODO en :69 esperando el endpoint).
- **Cuándo se ve o se bloquea:** Siempre visible y siempre disabled.

**Recorrido de los datos**

1. **En la pantalla:** Sin manejador. Title «Próximamente».
2. **Termina en el navegador:** no llama al backend.

#### Ver (fila «Historial de accesos»)

- **Qué botón es:** enlace (BotonEnlace → Link), definido en `frontend/web/src/pages/ConfiguracionPage.tsx:76`
- **Qué hace:** Lleva al historial de inicios de sesión.
- **Cuándo se ve o se bloquea:** Siempre visible.

**Recorrido de los datos**

1. **En la pantalla:** clic → Link a /configuracion/historial-accesos (sujeto al mismo bloqueo por cambios sin guardar).
2. **Termina en el navegador:** no llama al backend.
3. **A dónde lleva:** /configuracion/historial-accesos

#### Eliminar (fila «Eliminar cuenta») y todo su diálogo

- **Qué botón es:** botón + modal, definido en `frontend/web/src/pages/ConfiguracionPage.tsx:81 → components/Perfil/EliminarCuenta.tsx:135`
- **Qué hace:** Es el mismo componente EliminarCuenta de Perfil: abre «¿Eliminar tu cuenta?» con contraseña, campo ELIMINAR, casilla de organización, dos enlaces a Microsoft, «Cancelar», «Eliminar mi cuenta», el ojo de contraseña y la X.
- **Cuándo se ve o se bloquea:** Las mismas que en Perfil; bandera ELIMINAR_CUENTA_WEB_DISPONIBLE = true.

**Recorrido de los datos**

1. **En la pantalla:** Idéntico al descrito en Perfil (EliminarCuenta.tsx:74 confirmar()).
2. **Qué manda y a dónde:** DELETE /api/usuarios/me/ — eliminarCuenta() (frontend/shared/src/api/eliminarCuenta.ts:42)
3. **Llamada `DELETE /api/usuarios/me/`**
   - **Capa compartida:** `eliminarCuenta()` en `shared/src/api/eliminarCuenta.ts:42`. Sale con `urlBase` + ruta y, si la ruta es privada, con `Authorization: Bearer`.
   - **Gateway** (`gateway/app/proxy.py`): valida el token (firma, vencimiento y que la sesión siga activa); si no sirve responde 401 y no pasa. Quita el token, pone `X-Usuario-Id`, `X-Organizacion-Id`, `X-Rol`, `X-Sesion-Id` y `X-Correlation-ID`, y la reenvía a `auth`.
   - **Servicio `auth`:** `EliminarCuentaMixin.delete` en `services/auth/app/eliminacion.py:91`. [Paso a paso](backend.md#ruta-delete-api-usuarios-me).
   - **Base de datos y otros:** borra en el modelo `User`; crea filas en `eliminacion_organizacion` o `eliminacion_usuario` y en `consentimiento_disociado`; borra claves en Redis.
   - **Respuesta:** 204 sin cuerpo; o 202 con `operacion_id` y `estado: pendiente` cuando se elimina la organización completa. 503 si no se pudieron revocar las sesiones.
4. **De vuelta en la pantalla:** la respuesta llega a la misma función del paso 1, que actualiza lo que se ve (éxito y error están descritos ahí).
5. **A dónde lleva:** /login al confirmar con éxito

#### Reintentar (fila «Plan»)

- **Qué botón es:** botón, definido en `frontend/web/src/components/Planes/PlanPremium.tsx:19`
- **Qué hace:** Vuelve a pedir el plan cuando falló la lectura.
- **Cuándo se ve o se bloquea:** Solo si estado.tipo === 'error'.

**Recorrido de los datos**

1. **En la pantalla:** clic → reintentar() de usePermisosPlan → «Comprobando tu plan…» → éxito: fila «Plan Premium» (Tienes las funciones Premium.) o «Plan Gratuito» (Alertas de cobro y de prueba gratis incluidas.); error: vuelve «No pudimos comprobar tu plan. Intenta de nuevo.».
2. **Qué manda y a dónde:** GET /api/usuarios/me/permisos/ — getPermisosPlan() (frontend/shared/src/api/planes.ts:24)
3. **Llamada `GET /api/usuarios/me/permisos/`**
   - **Capa compartida:** `getPermisosPlan()` en `shared/src/api/planes.ts:24`. Sale con `urlBase` + ruta y, si la ruta es privada, con `Authorization: Bearer`.
   - **Gateway** (`gateway/app/proxy.py`): valida el token (firma, vencimiento y que la sesión siga activa); si no sirve responde 401 y no pasa. Quita el token, pone `X-Usuario-Id`, `X-Organizacion-Id`, `X-Rol`, `X-Sesion-Id` y `X-Correlation-ID`, y la reenvía a `auth`.
   - **Servicio `auth`:** `PermisosPlanView.get` en `services/auth/app/permisos_plan.py:40`. [Paso a paso](backend.md#ruta-get-api-usuarios-me-permisos).
   - **Base de datos y otros:** lee el modelo `User` y el plan vigente de la organización.
   - **Respuesta:** 200 con `plan` (`free` o `premium`) y `features`, con `Cache-Control: no-store`.
4. **De vuelta en la pantalla:** la respuesta llega a la misma función del paso 1, que actualiza lo que se ve (éxito y error están descritos ahí).

#### Mejorar a Premium / Continuar al pago / Verificar estado (x2) / Cancelar contratación

- **Qué botón es:** botones (AccionesPremium), definido en `frontend/web/src/components/Planes/PlanPremium.tsx:32 → components/Planes/AccionesPremium.tsx:80, :34, :42, :62, :51`
- **Qué hace:** Los mismos cinco botones de contratación que en Perfil, montados en la sección «Plan» de Ajustes.
- **Cuándo se ve o se bloquea:** Las mismas que en Perfil. Cada pantalla crea su propia instancia del hook, pero comparten el intento guardado en localStorage (clave contratacion_pendiente_<usuario.id>:<organizacion_id>).

**Recorrido de los datos**

1. **En la pantalla:** Idéntico al descrito en Perfil (hooks/useContratacionPremium.ts: contratar :180, continuarPago :229, verificar :250, cancelar :263).
2. **Qué manda y a dónde:** POST /api/contrataciones/ · GET /api/contrataciones/{id}/ · POST /api/contrataciones/{id}/cancelar/ · GET /api/usuarios/me/permisos/ (frontend/shared/src/api/planes.ts:42, :46, :48, :24)
3. **Llamada `POST /api/contrataciones/`**
   - **Capa compartida:** `iniciarContratacion()` en `shared/src/api/planes.ts:42`. Sale con `urlBase` + ruta y, si la ruta es privada, con `Authorization: Bearer`.
   - **Gateway** (`gateway/app/proxy.py`): valida el token (firma, vencimiento y que la sesión siga activa); si no sirve responde 401 y no pasa. Quita el token, pone `X-Usuario-Id`, `X-Organizacion-Id`, `X-Rol`, `X-Sesion-Id` y `X-Correlation-ID`, y la reenvía a `auth`.
   - **Servicio `auth`:** `ContratacionesView.post` en `services/auth/app/contrataciones.py:78`. [Paso a paso](backend.md#ruta-post-api-contrataciones).
   - **Base de datos y otros:** lee `plan` y `organizacion`; crea una fila en `contratacion`.
   - **Respuesta:** 201 con la contratación (incluye la dirección de pago), o 200 si era una repetición. 403, 409 o 503 según el caso.
4. **Llamada `GET /api/contrataciones/{id}/`**
   - **Capa compartida:** `getContratacion()` en `shared/src/api/planes.ts:46`. Sale con `urlBase` + ruta y, si la ruta es privada, con `Authorization: Bearer`.
   - **Gateway** (`gateway/app/proxy.py`): valida el token (firma, vencimiento y que la sesión siga activa); si no sirve responde 401 y no pasa. Quita el token, pone `X-Usuario-Id`, `X-Organizacion-Id`, `X-Rol`, `X-Sesion-Id` y `X-Correlation-ID`, y la reenvía a `auth`.
   - **Servicio `auth`:** `ContratacionDetalleView.get` en `services/auth/app/contrataciones.py:106`. [Paso a paso](backend.md#ruta-get-api-contrataciones-id).
   - **Base de datos y otros:** lee `contratacion`.
   - **Respuesta:** 200 con la contratación y su estado. 404 si no existe o es de otra organización.
5. **Llamada `POST /api/contrataciones/{id}/cancelar/`**
   - **Capa compartida:** `cancelarContratacion()` en `shared/src/api/planes.ts:48`. Sale con `urlBase` + ruta y, si la ruta es privada, con `Authorization: Bearer`.
   - **Gateway** (`gateway/app/proxy.py`): valida el token (firma, vencimiento y que la sesión siga activa); si no sirve responde 401 y no pasa. Quita el token, pone `X-Usuario-Id`, `X-Organizacion-Id`, `X-Rol`, `X-Sesion-Id` y `X-Correlation-ID`, y la reenvía a `auth`.
   - **Servicio `auth`:** `CancelarContratacionView.post` en `services/auth/app/contrataciones.py:118`. [Paso a paso](backend.md#ruta-post-api-contrataciones-id-cancelar).
   - **Base de datos y otros:** actualiza `contratacion`.
   - **Respuesta:** 200 con la contratación cancelada. 400 si la transición no corresponde, 404 si no existe.
6. **Llamada `GET /api/usuarios/me/permisos/`**
   - **Capa compartida:** `getPermisosPlan()` en `shared/src/api/planes.ts:24`. Sale con `urlBase` + ruta y, si la ruta es privada, con `Authorization: Bearer`.
   - **Gateway** (`gateway/app/proxy.py`): valida el token (firma, vencimiento y que la sesión siga activa); si no sirve responde 401 y no pasa. Quita el token, pone `X-Usuario-Id`, `X-Organizacion-Id`, `X-Rol`, `X-Sesion-Id` y `X-Correlation-ID`, y la reenvía a `auth`.
   - **Servicio `auth`:** `PermisosPlanView.get` en `services/auth/app/permisos_plan.py:40`. [Paso a paso](backend.md#ruta-get-api-usuarios-me-permisos).
   - **Base de datos y otros:** lee el modelo `User` y el plan vigente de la organización.
   - **Respuesta:** 200 con `plan` (`free` o `premium`) y `features`, con `Cache-Control: no-store`.
7. **De vuelta en la pantalla:** la respuesta llega a la misma función del paso 1, que actualiza lo que se ve (éxito y error están descritos ahí).
8. **A dónde lleva:** externa al checkout en «Mejorar a Premium» y «Continuar al pago»; el resto no navega

### Historial de accesos

- **Ruta de la web:** /configuracion/historial-accesos
- **Archivo:** frontend/web/src/pages/HistorialAccesosPage.tsx

**Archivos que arman esta pantalla:** `pages/HistorialAccesosPage.tsx`

**De dónde salen los datos**

| Dato o llamada | De dónde sale | Función que lo trae | Dónde se usa |
|---|---|---|---|
| GET `/api/usuarios/me/historial-accesos/` | servicio `auth` | `obtenerHistorialAccesos()` · shared/src/api/historialAccesos.ts:39 | `pages/HistorialAccesosPage.tsx:37` |

**Variables**

| Variable | Qué es | Valor inicial | Dónde se define | Quién la cambia |
|---|---|---|---|---|
| `estado` | estado (useState) | 'cargando' | `pages/HistorialAccesosPage.tsx:41` | `setEstado` en líneas 57, 65, 69 |
| `accesos` | estado (useState) | [] | `pages/HistorialAccesosPage.tsx:42` | `setAccesos` en líneas 63, 86 |
| `siguienteOffset` | estado (useState) | null | `pages/HistorialAccesosPage.tsx:43` | `setSiguienteOffset` en líneas 64, 87 |
| `cargandoMas` | estado (useState) | false | `pages/HistorialAccesosPage.tsx:44` | `setCargandoMas` en líneas 58, 79, 96 |
| `errorMas` | estado (useState) | false | `pages/HistorialAccesosPage.tsx:45` | `setErrorMas` en líneas 59, 80, 91 |
| `intento` | estado (useState) | 0 | `pages/HistorialAccesosPage.tsx:46` | `setIntento` en líneas 110 |
| `generacion` | referencia (useRef) | 0 | `pages/HistorialAccesosPage.tsx:48` | `.current` asignado en líneas 72 |
| `pidiendoMas` | referencia (useRef) | false | `pages/HistorialAccesosPage.tsx:49` | `.current` asignado en líneas 56, 78, 95 |
| `{ capturarSesion }` | viene del hook o contexto `useAuth` | lo entrega `useAuth` | `pages/HistorialAccesosPage.tsx:40` | la cambia `useAuth` por dentro |
| `MAXIMO_ACCESOS` | constante del archivo | 100 | `pages/HistorialAccesosPage.tsx:22` | fija en el código |
| `ETIQUETA_METODO` | constante del archivo | (objeto; ver el código) | `pages/HistorialAccesosPage.tsx:24` | fija en el código |
| `cargarPagina` | props (`HistorialAccesosPageProps`) | las pasa el componente que lo monta | `pages/HistorialAccesosPage.tsx:16` | las cambia el componente padre |

**Controles**

#### Reintentar

- **Qué botón es:** botón, definido en `frontend/web/src/components/ui/ErrorConReintento.tsx:18 (usado en pages/HistorialAccesosPage.tsx:108)`
- **Qué hace:** Vuelve a cargar la primera página del historial.
- **Cuándo se ve o se bloquea:** Solo si la carga inicial falló.

**Recorrido de los datos**

1. **En la pantalla:** clic → setIntento(+1) → el efecto (:51) pone «Cargando accesos…» y llama cargarPagina(0). Éxito: lista de fecha + método («Con contraseña» / «Con Google») o «Todavía no hay accesos registrados.». Error (incluida una respuesta con forma inesperada, que shared convierte en ErrorDeApi 502): vuelve «No pudimos cargar tu historial de accesos.».
2. **Qué manda y a dónde:** GET /api/usuarios/me/historial-accesos/?limit=20&offset=0 — obtenerHistorialAccesos() (frontend/shared/src/api/historialAccesos.ts:39)
3. **Llamada `GET /api/usuarios/me/historial-accesos/`**
   - **Capa compartida:** `obtenerHistorialAccesos()` en `shared/src/api/historialAccesos.ts:39`. Sale con `urlBase` + ruta y, si la ruta es privada, con `Authorization: Bearer`.
   - **Gateway** (`gateway/app/proxy.py`): valida el token (firma, vencimiento y que la sesión siga activa); si no sirve responde 401 y no pasa. Quita el token, pone `X-Usuario-Id`, `X-Organizacion-Id`, `X-Rol`, `X-Sesion-Id` y `X-Correlation-ID`, y la reenvía a `auth`.
   - **Servicio `auth`:** `HistorialAccesosView.get` en `services/auth/app/historial_accesos.py:76`. [Paso a paso](backend.md#ruta-get-api-usuarios-me-historial-accesos).
   - **Base de datos y otros:** lee `sesion`.
   - **Respuesta:** 200 con `resultados` (fecha de inicio y método) y `siguiente_offset` (o `null` si no hay más). 400 si la paginación es inválida.
4. **De vuelta en la pantalla:** la respuesta llega a la misma función del paso 1, que actualiza lo que se ve (éxito y error están descritos ahí).

#### Cargar más

- **Qué botón es:** botón (paginación acumulativa), definido en `frontend/web/src/pages/HistorialAccesosPage.tsx:127`
- **Qué hace:** Trae la página siguiente de accesos y la agrega al final de la lista.
- **Cuándo se ve o se bloquea:** Se ve solo si siguienteOffset !== null y hay menos de 100 accesos en pantalla. Mientras carga: spinner y deshabilitado (además protegido por pidiendoMas). Al llegar a 100 desaparece y sale «Mostrando los 100 accesos más recientes.».

**Recorrido de los datos**

1. **En la pantalla:** clic → cargarMas() (:76) → cargarPagina(siguienteOffset). Éxito: se agregan las filas y se actualiza siguienteOffset. Error: sale «No pudimos cargar más accesos. Inténtalo de nuevo.» (role=alert) y el botón sigue disponible. Respuestas de otra sesión o de una carga ya reemplazada se descartan.
2. **Qué manda y a dónde:** GET /api/usuarios/me/historial-accesos/?limit=20&offset={siguienteOffset} — obtenerHistorialAccesos()
3. **Llamada `GET /api/usuarios/me/historial-accesos/`**
   - **Capa compartida:** `obtenerHistorialAccesos()` en `shared/src/api/historialAccesos.ts:39`. Sale con `urlBase` + ruta y, si la ruta es privada, con `Authorization: Bearer`.
   - **Gateway** (`gateway/app/proxy.py`): valida el token (firma, vencimiento y que la sesión siga activa); si no sirve responde 401 y no pasa. Quita el token, pone `X-Usuario-Id`, `X-Organizacion-Id`, `X-Rol`, `X-Sesion-Id` y `X-Correlation-ID`, y la reenvía a `auth`.
   - **Servicio `auth`:** `HistorialAccesosView.get` en `services/auth/app/historial_accesos.py:76`. [Paso a paso](backend.md#ruta-get-api-usuarios-me-historial-accesos).
   - **Base de datos y otros:** lee `sesion`.
   - **Respuesta:** 200 con `resultados` (fecha de inicio y método) y `siguiente_offset` (o `null` si no hay más). 400 si la paginación es inválida.
4. **De vuelta en la pantalla:** la respuesta llega a la misma función del paso 1, que actualiza lo que se ve (éxito y error están descritos ahí).

### Centro de alertas

- **Ruta de la web:** /alertas
- **Archivo:** frontend/web/src/pages/AlertasPage.tsx

**Archivos que arman esta pantalla:** `pages/AlertasPage.tsx`, `components/alertas/FiltrosAlertas.tsx`, `components/alertas/ItemAlerta.tsx`, `components/alertas/PaginacionAlertas.tsx`, `components/subscriptions/EmptyState.tsx`, `utils/mensajes.ts`

**De dónde salen los datos**

| Dato o llamada | De dónde sale | Función que lo trae | Dónde se usa |
|---|---|---|---|
| parámetro `?lectura=` de la URL | la barra de direcciones (React Router) | — | `pages/AlertasPage.tsx:67` |
| parámetro `?pagina=` de la URL | la barra de direcciones (React Router) | — | `pages/AlertasPage.tsx:67` |
| GET `/api/alertas/` | servicio `notifications` | `getAlertas()` · shared/src/api/alertas.ts:55 | `pages/AlertasPage.tsx:137` |
| POST `/api/alertas/{id}/leer/` | servicio `notifications` | `marcarAlertaLeida()` · shared/src/api/alertas.ts:70 | `pages/AlertasPage.tsx:198` |
| POST `/api/alertas/leer-todas/` | servicio `notifications` | `marcarTodasLasAlertasLeidas()` · shared/src/api/alertas.ts:75 | `pages/AlertasPage.tsx:235` |
| constante `TAMANO_PAGINA_ALERTAS` = 10 | fija en la capa compartida | shared/src/api/alertas.ts:42 | `pages/AlertasPage.tsx:288` |

**Variables**

| Variable | Qué es | Valor inicial | Dónde se define | Quién la cambia |
|---|---|---|---|---|
| `sesion` | estado (useState) | capturarSesion | `pages/AlertasPage.tsx:76` | no tiene función para cambiarla |
| `carga` | estado (useState) | { tipo: 'cargando' } | `pages/AlertasPage.tsx:86` | `setCarga` en líneas 131, 141, 164, 179, 242 |
| `errorRecarga` | estado (useState) | null | `pages/AlertasPage.tsx:88` | `setErrorRecarga` en líneas 132, 149, 162 |
| `recarga` | estado (useState) | 0 | `pages/AlertasPage.tsx:89` | `setRecarga` en líneas 90 |
| `marcando` | estado (useState) | () => new Set() | `pages/AlertasPage.tsx:191` | `setMarcando` en líneas 196, 218 |
| `marcandoTodas` | estado (useState) | false | `pages/AlertasPage.tsx:228` | `setMarcandoTodas` en líneas 233, 256 |
| `montada` | referencia (useRef) | true | `pages/AlertasPage.tsx:77` | `.current` asignado en líneas 79, 81 |
| `claveMostrada` | referencia (useRef) | null | `pages/AlertasPage.tsx:94` | `.current` asignado en líneas 130, 140 |
| `vista` | referencia (useRef) | { filtro, pagina } | `pages/AlertasPage.tsx:97` | `.current` asignado en líneas 99 |
| `enCurso` | referencia (useRef) | new Set<string>() | `pages/AlertasPage.tsx:190` | no se asigna aquí (la llena React o un hijo) |
| `leyendoTodas` | referencia (useRef) | false | `pages/AlertasPage.tsx:227` | `.current` asignado en líneas 232, 255 |
| `parametros` | parámetros de la URL (useSearchParams) | claves leídas aquí: `?lectura=`, `?pagina=` | `pages/AlertasPage.tsx:67` | `setParametros` en líneas 104 |
| `{ pendientes, actualizar: actualizarContador, descontar }` | viene del hook o contexto `useContadorAlertas` | lo entrega `useContadorAlertas` | `pages/AlertasPage.tsx:70` | la cambia `useContadorAlertas` por dentro |
| `toast` | viene del hook o contexto `useToast` | lo entrega `useToast` | `pages/AlertasPage.tsx:71` | la cambia `useToast` por dentro |
| `{ capturarSesion }` | viene del hook o contexto `useAuth` | lo entrega `useAuth` | `pages/AlertasPage.tsx:75` | la cambia `useAuth` por dentro |
| `MENSAJE_ERROR_CARGA` | constante del archivo | 'No pudimos cargar tus alertas. Intenta de nuevo.' | `pages/AlertasPage.tsx:24` | fija en el código |
| `MENSAJE_ERROR_RECARGA` | constante del archivo | 'No pudimos actualizar tus alertas: puede que la lista no esté al día… | `pages/AlertasPage.tsx:25` | fija en el código |
| `MENSAJE_ERROR_LEER` | constante del archivo | 'No pudimos marcar la alerta como leída. Intenta de nuevo.' | `pages/AlertasPage.tsx:26` | fija en el código |
| `MENSAJE_ERROR_LEER_TODAS` | constante del archivo | 'No pudimos marcar tus alertas como leídas. Intenta de nuevo.' | `pages/AlertasPage.tsx:27` | fija en el código |
| `VACIO` | constante del archivo | (objeto; ver el código) | `pages/AlertasPage.tsx:43` | fija en el código |
| `FILTROS_ALERTAS` | constante del archivo | (lista; ver el código) | `components/alertas/FiltrosAlertas.tsx:6` | fija en el código |
| `valor, alCambiar, pendientes` | props (`FiltrosAlertasProps`) | las pasa el componente que lo monta | `components/alertas/FiltrosAlertas.tsx:17` | las cambia el componente padre |
| `ICONO_POR_TIPO` | constante del archivo | (objeto; ver el código) | `components/alertas/ItemAlerta.tsx:9` | fija en el código |
| `LECTURA` | constante del archivo | (objeto; ver el código) | `components/alertas/ItemAlerta.tsx:22` | fija en el código |
| `alerta, marcando, alMarcarLeida` | props (`ItemAlertaProps`) | las pasa el componente que lo monta | `components/alertas/ItemAlerta.tsx:28` | las cambia el componente padre |
| `pagina, totalPaginas, hayAnterior, haySiguiente, alCambiar` | props (`PaginacionAlertasProps`) | las pasa el componente que lo monta | `components/alertas/PaginacionAlertas.tsx:5` | las cambia el componente padre |
| `title, description, actionLabel, onAction, icon, actionIcon, className` | props (`EmptyStateProps`) | las pasa el componente que lo monta | `components/subscriptions/EmptyState.tsx:7` | las cambia el componente padre |
| `MENSAJE_SIN_RED` | constante del archivo | 'No pudimos conectar con el servidor. Revisa tu conexión e inténtalo … | `utils/mensajes.ts:7` | fija en el código |

**Controles**

#### Marcar todas como leídas

- **Qué botón es:** botón, definido en `frontend/web/src/pages/AlertasPage.tsx:273`
- **Qué hace:** Marca como leídas todas las alertas sin leer de la organización.
- **Cuándo se ve o se bloquea:** Se ve en la cabecera solo si el contador de pendientes es > 0 o hay alguna alerta sin leer a la vista. Mientras corre: spinner y deshabilitado (además protegido por leyendoTodas).

**Recorrido de los datos**

1. **En la pantalla:** clic → marcarTodas() (:230) → marcarTodasLasAlertasLeidas() → descontar(leidas): baja el número de la campana al instante y vuelve a pedir el contador (context/ContadorAlertasContext.tsx:48) → toast «Marcamos N alertas como leídas.» (o «Marcamos 1 alerta como leída.») → las filas a la vista pasan a «Leída»; con el filtro «Sin leer» salen de la lista → recargar() vuelve a pedir la página. Error: toast de error «No pudimos marcar tus alertas como leídas. Intenta de nuevo.» o el de sin red; la lista no cambia.
2. **Qué manda y a dónde:** POST /api/alertas/leer-todas/ — marcarTodasLasAlertasLeidas() (frontend/shared/src/api/alertas.ts:75); después GET /api/alertas/contador/ — getContadorAlertas() (:62) y GET /api/alertas/?page=N&page_size=10[&lectura=…] — getAlertas() (:55)
3. **Llamada `POST /api/alertas/leer-todas/`**
   - **Capa compartida:** `marcarTodasLasAlertasLeidas()` en `shared/src/api/alertas.ts:75`. Sale con `urlBase` + ruta y, si la ruta es privada, con `Authorization: Bearer`.
   - **Gateway** (`gateway/app/proxy.py`): valida el token (firma, vencimiento y que la sesión siga activa); si no sirve responde 401 y no pasa. Quita el token, pone `X-Usuario-Id`, `X-Organizacion-Id`, `X-Rol`, `X-Sesion-Id` y `X-Correlation-ID`, y la reenvía a `notifications`.
   - **Servicio `notifications`:** `AlertaViewSet.leer_todas` en `services/notifications/notifications/views.py:166`. [Paso a paso](backend.md#ruta-post-api-alertas-leer-todas).
   - **Base de datos y otros:** actualiza `alerta`.
   - **Respuesta:** 200 con `leidas`: cuántas cambiaron.
4. **Llamada `GET /api/alertas/contador/`**
   - **Capa compartida:** `getContadorAlertas()` en `shared/src/api/alertas.ts:62`. Sale con `urlBase` + ruta y, si la ruta es privada, con `Authorization: Bearer`.
   - **Gateway** (`gateway/app/proxy.py`): valida el token (firma, vencimiento y que la sesión siga activa); si no sirve responde 401 y no pasa. Quita el token, pone `X-Usuario-Id`, `X-Organizacion-Id`, `X-Rol`, `X-Sesion-Id` y `X-Correlation-ID`, y la reenvía a `notifications`.
   - **Servicio `notifications`:** `AlertaViewSet.contador` en `services/notifications/notifications/views.py:140`. [Paso a paso](backend.md#ruta-get-api-alertas-contador).
   - **Base de datos y otros:** lee `alerta`.
   - **Respuesta:** 200 con `pendientes` y `total`; es lo que muestra la campana.
5. **Llamada `GET /api/alertas/`**
   - **Capa compartida:** `getAlertas()` en `shared/src/api/alertas.ts:55`. Sale con `urlBase` + ruta y, si la ruta es privada, con `Authorization: Bearer`.
   - **Gateway** (`gateway/app/proxy.py`): valida el token (firma, vencimiento y que la sesión siga activa); si no sirve responde 401 y no pasa. Quita el token, pone `X-Usuario-Id`, `X-Organizacion-Id`, `X-Rol`, `X-Sesion-Id` y `X-Correlation-ID`, y la reenvía a `notifications`.
   - **Servicio `notifications`:** `AlertaViewSet.get_queryset` en `services/notifications/notifications/views.py:80`. [Paso a paso](backend.md#ruta-get-api-alertas).
   - **Base de datos y otros:** lee `alerta`.
   - **Respuesta:** 200 con la página de alertas. 400 si un filtro no es válido.
6. **De vuelta en la pantalla:** la respuesta llega a la misma función del paso 1, que actualiza lo que se ve (éxito y error están descritos ahí).

#### Configurar avisos

- **Qué botón es:** enlace (BotonEnlace → Link), definido en `frontend/web/src/pages/AlertasPage.tsx:282`
- **Qué hace:** Lleva a Ajustes, donde están las preferencias de avisos.
- **Cuándo se ve o se bloquea:** Siempre visible en la cabecera.

**Recorrido de los datos**

1. **En la pantalla:** clic → Link a /configuracion.
2. **Termina en el navegador:** no llama al backend.
3. **A dónde lleva:** /configuracion

#### Todas / Sin leer (con número) / Leídas

- **Qué botón es:** chips de filtro (button aria-pressed), definido en `frontend/web/src/components/alertas/FiltrosAlertas.tsx:29 (usado en AlertasPage.tsx:298)`
- **Qué hace:** Filtra la lista por estado de lectura; el filtro lo aplica el servidor.
- **Cuándo se ve o se bloquea:** Siempre visibles y habilitados. El chip «Sin leer» muestra el número de pendientes cuando ya se conoce (pendientes !== null).

**Recorrido de los datos**

1. **En la pantalla:** clic → alCambiar(valor) → cambiarVista({filtro}) (AlertasPage.tsx:102) reescribe los parámetros de la URL → si cambió el filtro o la página, el efecto (:125) muestra «Cargando tus alertas…», actualiza el contador y llama getAlertas. Éxito: lista del filtro o su estado vacío. Error: ErrorConReintento con «No pudimos cargar tus alertas. Intenta de nuevo.». Apretar el chip ya activo estando en la página 1 no cambia la clave filtro|página y no dispara petición.
2. **Qué manda y a dónde:** GET /api/alertas/?page=1&page_size=10[&lectura=pendiente|leida] — getAlertas() (frontend/shared/src/api/alertas.ts:55); además GET /api/alertas/contador/ — getContadorAlertas()
3. **Llamada `GET /api/alertas/`**
   - **Capa compartida:** `getAlertas()` en `shared/src/api/alertas.ts:55`. Sale con `urlBase` + ruta y, si la ruta es privada, con `Authorization: Bearer`.
   - **Gateway** (`gateway/app/proxy.py`): valida el token (firma, vencimiento y que la sesión siga activa); si no sirve responde 401 y no pasa. Quita el token, pone `X-Usuario-Id`, `X-Organizacion-Id`, `X-Rol`, `X-Sesion-Id` y `X-Correlation-ID`, y la reenvía a `notifications`.
   - **Servicio `notifications`:** `AlertaViewSet.get_queryset` en `services/notifications/notifications/views.py:80`. [Paso a paso](backend.md#ruta-get-api-alertas).
   - **Base de datos y otros:** lee `alerta`.
   - **Respuesta:** 200 con la página de alertas. 400 si un filtro no es válido.
4. **Llamada `GET /api/alertas/contador/`**
   - **Capa compartida:** `getContadorAlertas()` en `shared/src/api/alertas.ts:62`. Sale con `urlBase` + ruta y, si la ruta es privada, con `Authorization: Bearer`.
   - **Gateway** (`gateway/app/proxy.py`): valida el token (firma, vencimiento y que la sesión siga activa); si no sirve responde 401 y no pasa. Quita el token, pone `X-Usuario-Id`, `X-Organizacion-Id`, `X-Rol`, `X-Sesion-Id` y `X-Correlation-ID`, y la reenvía a `notifications`.
   - **Servicio `notifications`:** `AlertaViewSet.contador` en `services/notifications/notifications/views.py:140`. [Paso a paso](backend.md#ruta-get-api-alertas-contador).
   - **Base de datos y otros:** lee `alerta`.
   - **Respuesta:** 200 con `pendientes` y `total`; es lo que muestra la campana.
5. **De vuelta en la pantalla:** la respuesta llega a la misma función del paso 1, que actualiza lo que se ve (éxito y error están descritos ahí).
6. **A dónde lleva:** misma página, cambia la query con replace: /alertas, /alertas?lectura=pendiente o /alertas?lectura=leida (siempre borra `pagina`: vuelve a la página 1)

#### Reintentar (carga de alertas)

- **Qué botón es:** botón, definido en `frontend/web/src/components/ui/ErrorConReintento.tsx:18 (usado en AlertasPage.tsx:306 y :309)`
- **Qué hace:** Vuelve a pedir la página de alertas actual.
- **Cuándo se ve o se bloquea:** Solo con error de carga (mostrada.tipo === 'error') o de recarga (errorRecarga).

**Recorrido de los datos**

1. **En la pantalla:** clic → recargar() (:90) sube `recarga` → el efecto vuelve a llamar getAlertas. Dos variantes: (a) falló la carga de la vista (:306): vuelve «Cargando tus alertas…», se repregunta el contador y se pide la lista; (b) falló una recarga silenciosa con la lista a la vista (:309): el aviso «No pudimos actualizar tus alertas: puede que la lista no esté al día. Intenta de nuevo.» sale arriba de la lista, que se conserva, y el reintento es otra recarga silenciosa. Éxito: desaparece el error.
2. **Qué manda y a dónde:** GET /api/alertas/?page=N&page_size=10[&lectura=…] — getAlertas(); en la variante (a) también GET /api/alertas/contador/
3. **Llamada `GET /api/alertas/`**
   - **Capa compartida:** `getAlertas()` en `shared/src/api/alertas.ts:55`. Sale con `urlBase` + ruta y, si la ruta es privada, con `Authorization: Bearer`.
   - **Gateway** (`gateway/app/proxy.py`): valida el token (firma, vencimiento y que la sesión siga activa); si no sirve responde 401 y no pasa. Quita el token, pone `X-Usuario-Id`, `X-Organizacion-Id`, `X-Rol`, `X-Sesion-Id` y `X-Correlation-ID`, y la reenvía a `notifications`.
   - **Servicio `notifications`:** `AlertaViewSet.get_queryset` en `services/notifications/notifications/views.py:80`. [Paso a paso](backend.md#ruta-get-api-alertas).
   - **Base de datos y otros:** lee `alerta`.
   - **Respuesta:** 200 con la página de alertas. 400 si un filtro no es válido.
4. **Llamada `GET /api/alertas/contador/`**
   - **Capa compartida:** `getContadorAlertas()` en `shared/src/api/alertas.ts:62`. Sale con `urlBase` + ruta y, si la ruta es privada, con `Authorization: Bearer`.
   - **Gateway** (`gateway/app/proxy.py`): valida el token (firma, vencimiento y que la sesión siga activa); si no sirve responde 401 y no pasa. Quita el token, pone `X-Usuario-Id`, `X-Organizacion-Id`, `X-Rol`, `X-Sesion-Id` y `X-Correlation-ID`, y la reenvía a `notifications`.
   - **Servicio `notifications`:** `AlertaViewSet.contador` en `services/notifications/notifications/views.py:140`. [Paso a paso](backend.md#ruta-get-api-alertas-contador).
   - **Base de datos y otros:** lee `alerta`.
   - **Respuesta:** 200 con `pendientes` y `total`; es lo que muestra la campana.
5. **De vuelta en la pantalla:** la respuesta llega a la misma función del paso 1, que actualiza lo que se ve (éxito y error están descritos ahí).

#### Ver todas (estado vacío)

- **Qué botón es:** botón, definido en `frontend/web/src/components/subscriptions/EmptyState.tsx:42 (usado en AlertasPage.tsx:311)`
- **Qué hace:** Quita el filtro y muestra todas las alertas.
- **Cuándo se ve o se bloquea:** Solo en el estado vacío de «Sin leer» («Estás al día») y «Leídas» («No tienes alertas leídas»). Con «Todas» el estado vacío no tiene botón.

**Recorrido de los datos**

1. **En la pantalla:** clic → cambiarVista({filtro:'todas'}) → borra `lectura` y `pagina` de la URL → se recarga la lista.
2. **Qué manda y a dónde:** GET /api/alertas/?page=1&page_size=10 — getAlertas(); además GET /api/alertas/contador/
3. **Llamada `GET /api/alertas/`**
   - **Capa compartida:** `getAlertas()` en `shared/src/api/alertas.ts:55`. Sale con `urlBase` + ruta y, si la ruta es privada, con `Authorization: Bearer`.
   - **Gateway** (`gateway/app/proxy.py`): valida el token (firma, vencimiento y que la sesión siga activa); si no sirve responde 401 y no pasa. Quita el token, pone `X-Usuario-Id`, `X-Organizacion-Id`, `X-Rol`, `X-Sesion-Id` y `X-Correlation-ID`, y la reenvía a `notifications`.
   - **Servicio `notifications`:** `AlertaViewSet.get_queryset` en `services/notifications/notifications/views.py:80`. [Paso a paso](backend.md#ruta-get-api-alertas).
   - **Base de datos y otros:** lee `alerta`.
   - **Respuesta:** 200 con la página de alertas. 400 si un filtro no es válido.
4. **Llamada `GET /api/alertas/contador/`**
   - **Capa compartida:** `getContadorAlertas()` en `shared/src/api/alertas.ts:62`. Sale con `urlBase` + ruta y, si la ruta es privada, con `Authorization: Bearer`.
   - **Gateway** (`gateway/app/proxy.py`): valida el token (firma, vencimiento y que la sesión siga activa); si no sirve responde 401 y no pasa. Quita el token, pone `X-Usuario-Id`, `X-Organizacion-Id`, `X-Rol`, `X-Sesion-Id` y `X-Correlation-ID`, y la reenvía a `notifications`.
   - **Servicio `notifications`:** `AlertaViewSet.contador` en `services/notifications/notifications/views.py:140`. [Paso a paso](backend.md#ruta-get-api-alertas-contador).
   - **Base de datos y otros:** lee `alerta`.
   - **Respuesta:** 200 con `pendientes` y `total`; es lo que muestra la campana.
5. **De vuelta en la pantalla:** la respuesta llega a la misma función del paso 1, que actualiza lo que se ve (éxito y error están descritos ahí).
6. **A dónde lleva:** misma página: /alertas sin `lectura` ni `pagina` (replace)

#### Marcar como leída (aria-label «Marcar como leída: <título>»)

- **Qué botón es:** botón, definido en `frontend/web/src/components/alertas/ItemAlerta.tsx:67`
- **Qué hace:** Marca una alerta como leída.
- **Cuándo se ve o se bloquea:** Solo en alertas sin leer (alerta.pendiente). Mientras se marca: spinner y deshabilitado.

**Recorrido de los datos**

1. **En la pantalla:** clic → alMarcarLeida(alerta) = marcarLeida() (AlertasPage.tsx:193) → reserva por id (un doble clic manda un solo POST) → marcarAlertaLeida(id). Éxito: si esta llamada la sacó de pendientes, descontar(1) (baja la campana y repregunta el contador); si no, solo se repregunta el contador → aplicarCambio: la fila pasa a «Leída» o sale de la lista si el filtro es «Sin leer», y se recarga la página (si quedó vacía y no es la primera, la recarga da 404 y pasa a la anterior). Error 404: toast «Esa alerta ya no existe.», se quita la fila y se actualiza el contador. Otro error: toast «No pudimos marcar la alerta como leída. Intenta de nuevo.» o sin red.
2. **Qué manda y a dónde:** POST /api/alertas/{id}/leer/ — marcarAlertaLeida() (frontend/shared/src/api/alertas.ts:70); después GET /api/alertas/contador/ y GET /api/alertas/… para recargar la página
3. **Llamada `POST /api/alertas/{id}/leer/`**
   - **Capa compartida:** `marcarAlertaLeida()` en `shared/src/api/alertas.ts:70`. Sale con `urlBase` + ruta y, si la ruta es privada, con `Authorization: Bearer`.
   - **Gateway** (`gateway/app/proxy.py`): valida el token (firma, vencimiento y que la sesión siga activa); si no sirve responde 401 y no pasa. Quita el token, pone `X-Usuario-Id`, `X-Organizacion-Id`, `X-Rol`, `X-Sesion-Id` y `X-Correlation-ID`, y la reenvía a `notifications`.
   - **Servicio `notifications`:** `AlertaViewSet.leer` en `services/notifications/notifications/views.py:153`. [Paso a paso](backend.md#ruta-post-api-alertas-id-leer).
   - **Base de datos y otros:** actualiza `alerta`.
   - **Respuesta:** 200 con la alerta ya leída. 404 si no existe o es de otra organización.
4. **Llamada `GET /api/alertas/contador/`**
   - **Capa compartida:** `getContadorAlertas()` en `shared/src/api/alertas.ts:62`. Sale con `urlBase` + ruta y, si la ruta es privada, con `Authorization: Bearer`.
   - **Gateway** (`gateway/app/proxy.py`): valida el token (firma, vencimiento y que la sesión siga activa); si no sirve responde 401 y no pasa. Quita el token, pone `X-Usuario-Id`, `X-Organizacion-Id`, `X-Rol`, `X-Sesion-Id` y `X-Correlation-ID`, y la reenvía a `notifications`.
   - **Servicio `notifications`:** `AlertaViewSet.contador` en `services/notifications/notifications/views.py:140`. [Paso a paso](backend.md#ruta-get-api-alertas-contador).
   - **Base de datos y otros:** lee `alerta`.
   - **Respuesta:** 200 con `pendientes` y `total`; es lo que muestra la campana.
5. **Llamada `GET /api/alertas/`**
   - **Capa compartida:** `getAlertas()` en `shared/src/api/alertas.ts:55`. Sale con `urlBase` + ruta y, si la ruta es privada, con `Authorization: Bearer`.
   - **Gateway** (`gateway/app/proxy.py`): valida el token (firma, vencimiento y que la sesión siga activa); si no sirve responde 401 y no pasa. Quita el token, pone `X-Usuario-Id`, `X-Organizacion-Id`, `X-Rol`, `X-Sesion-Id` y `X-Correlation-ID`, y la reenvía a `notifications`.
   - **Servicio `notifications`:** `AlertaViewSet.get_queryset` en `services/notifications/notifications/views.py:80`. [Paso a paso](backend.md#ruta-get-api-alertas).
   - **Base de datos y otros:** lee `alerta`.
   - **Respuesta:** 200 con la página de alertas. 400 si un filtro no es válido.
6. **De vuelta en la pantalla:** la respuesta llega a la misma función del paso 1, que actualiza lo que se ve (éxito y error están descritos ahí).

#### Ver suscripción (aria-label «Ver suscripción: <título>»)

- **Qué botón es:** enlace (Link), definido en `frontend/web/src/components/alertas/ItemAlerta.tsx:79`
- **Qué hace:** Lleva al detalle de la suscripción a la que se refiere la alerta.
- **Cuándo se ve o se bloquea:** Solo si la alerta trae suscripcion_id.

**Recorrido de los datos**

1. **En la pantalla:** clic → Link a /suscripciones/<id codificado>. No marca la alerta como leída.
2. **Termina en el navegador:** no llama al backend.
3. **A dónde lleva:** /suscripciones/{suscripcion_id}

#### Anterior

- **Qué botón es:** paginación (botón), definido en `frontend/web/src/components/alertas/PaginacionAlertas.tsx:22`
- **Qué hace:** Va a la página anterior de alertas.
- **Cuándo se ve o se bloquea:** La paginación solo se ve si el servidor dice que hay página anterior o siguiente. «Anterior» deshabilitado si previous es null.

**Recorrido de los datos**

1. **En la pantalla:** clic → alCambiar(pagina-1) → cambiarVista({pagina}) → «Cargando tus alertas…» → lista de esa página. Si la página pedida ya no existe (404) y era >1, la vista se corrige sola: a la anterior si era una recarga silenciosa, a la primera si no.
2. **Qué manda y a dónde:** GET /api/alertas/?page=N-1&page_size=10[&lectura=…] — getAlertas(); además GET /api/alertas/contador/
3. **Llamada `GET /api/alertas/`**
   - **Capa compartida:** `getAlertas()` en `shared/src/api/alertas.ts:55`. Sale con `urlBase` + ruta y, si la ruta es privada, con `Authorization: Bearer`.
   - **Gateway** (`gateway/app/proxy.py`): valida el token (firma, vencimiento y que la sesión siga activa); si no sirve responde 401 y no pasa. Quita el token, pone `X-Usuario-Id`, `X-Organizacion-Id`, `X-Rol`, `X-Sesion-Id` y `X-Correlation-ID`, y la reenvía a `notifications`.
   - **Servicio `notifications`:** `AlertaViewSet.get_queryset` en `services/notifications/notifications/views.py:80`. [Paso a paso](backend.md#ruta-get-api-alertas).
   - **Base de datos y otros:** lee `alerta`.
   - **Respuesta:** 200 con la página de alertas. 400 si un filtro no es válido.
4. **Llamada `GET /api/alertas/contador/`**
   - **Capa compartida:** `getContadorAlertas()` en `shared/src/api/alertas.ts:62`. Sale con `urlBase` + ruta y, si la ruta es privada, con `Authorization: Bearer`.
   - **Gateway** (`gateway/app/proxy.py`): valida el token (firma, vencimiento y que la sesión siga activa); si no sirve responde 401 y no pasa. Quita el token, pone `X-Usuario-Id`, `X-Organizacion-Id`, `X-Rol`, `X-Sesion-Id` y `X-Correlation-ID`, y la reenvía a `notifications`.
   - **Servicio `notifications`:** `AlertaViewSet.contador` en `services/notifications/notifications/views.py:140`. [Paso a paso](backend.md#ruta-get-api-alertas-contador).
   - **Base de datos y otros:** lee `alerta`.
   - **Respuesta:** 200 con `pendientes` y `total`; es lo que muestra la campana.
5. **De vuelta en la pantalla:** la respuesta llega a la misma función del paso 1, que actualiza lo que se ve (éxito y error están descritos ahí).
6. **A dónde lleva:** misma página: ?pagina=N-1 (en la página 1 se quita el parámetro), con replace

#### Siguiente

- **Qué botón es:** paginación (botón), definido en `frontend/web/src/components/alertas/PaginacionAlertas.tsx:34`
- **Qué hace:** Va a la página siguiente de alertas.
- **Cuándo se ve o se bloquea:** Deshabilitado si next es null.

**Recorrido de los datos**

1. **En la pantalla:** clic → alCambiar(pagina+1) → cambiarVista({pagina}) → recarga de la lista.
2. **Qué manda y a dónde:** GET /api/alertas/?page=N+1&page_size=10[&lectura=…] — getAlertas(); además GET /api/alertas/contador/
3. **Llamada `GET /api/alertas/`**
   - **Capa compartida:** `getAlertas()` en `shared/src/api/alertas.ts:55`. Sale con `urlBase` + ruta y, si la ruta es privada, con `Authorization: Bearer`.
   - **Gateway** (`gateway/app/proxy.py`): valida el token (firma, vencimiento y que la sesión siga activa); si no sirve responde 401 y no pasa. Quita el token, pone `X-Usuario-Id`, `X-Organizacion-Id`, `X-Rol`, `X-Sesion-Id` y `X-Correlation-ID`, y la reenvía a `notifications`.
   - **Servicio `notifications`:** `AlertaViewSet.get_queryset` en `services/notifications/notifications/views.py:80`. [Paso a paso](backend.md#ruta-get-api-alertas).
   - **Base de datos y otros:** lee `alerta`.
   - **Respuesta:** 200 con la página de alertas. 400 si un filtro no es válido.
4. **Llamada `GET /api/alertas/contador/`**
   - **Capa compartida:** `getContadorAlertas()` en `shared/src/api/alertas.ts:62`. Sale con `urlBase` + ruta y, si la ruta es privada, con `Authorization: Bearer`.
   - **Gateway** (`gateway/app/proxy.py`): valida el token (firma, vencimiento y que la sesión siga activa); si no sirve responde 401 y no pasa. Quita el token, pone `X-Usuario-Id`, `X-Organizacion-Id`, `X-Rol`, `X-Sesion-Id` y `X-Correlation-ID`, y la reenvía a `notifications`.
   - **Servicio `notifications`:** `AlertaViewSet.contador` en `services/notifications/notifications/views.py:140`. [Paso a paso](backend.md#ruta-get-api-alertas-contador).
   - **Base de datos y otros:** lee `alerta`.
   - **Respuesta:** 200 con `pendientes` y `total`; es lo que muestra la campana.
5. **De vuelta en la pantalla:** la respuesta llega a la misma función del paso 1, que actualiza lo que se ve (éxito y error están descritos ahí).
6. **A dónde lleva:** misma página: ?pagina=N+1 (replace)

### Retorno del pago (Plan Premium)

- **Ruta de la web:** /planes/retorno
- **Archivo:** frontend/web/src/pages/PlanesRetornoPage.tsx

**Archivos que arman esta pantalla:** `pages/PlanesRetornoPage.tsx`, `components/Planes/reglasContratacion.ts`, `components/Spinner.tsx`, `utils/mensajes.ts`

**De dónde salen los datos**

| Dato o llamada | De dónde sale | Función que lo trae | Dónde se usa |
|---|---|---|---|
| parámetro `?contratacion_id=` de la URL | la barra de direcciones (React Router) | — | `pages/PlanesRetornoPage.tsx:23` |
| GET `/api/contrataciones/{id}/` | servicio `auth` | `getContratacion()` · shared/src/api/planes.ts:46 | `pages/PlanesRetornoPage.tsx:44` |
| GET `/api/usuarios/me/permisos/` | servicio `auth` | `getPermisosPlan()` · shared/src/api/planes.ts:24 | `pages/PlanesRetornoPage.tsx:44` |

**Variables**

| Variable | Qué es | Valor inicial | Dónde se define | Quién la cambia |
|---|---|---|---|---|
| `idContratacion` | estado (useState) | () => searchParams.get('contratacion_id') ?? '' | `pages/PlanesRetornoPage.tsx:27` | no tiene función para cambiarla |
| `sesion` | estado (useState) | capturarSesion | `pages/PlanesRetornoPage.tsx:28` | no tiene función para cambiarla |
| `estado` | estado (useState) | { tipo: 'cargando' } | `pages/PlanesRetornoPage.tsx:29` | `setEstado` en líneas 38, 43, 46, 51 |
| `intento` | estado (useState) | 0 | `pages/PlanesRetornoPage.tsx:30` | `setIntento` en líneas 74, 80 |
| `searchParams` | parámetros de la URL (useSearchParams) | claves leídas aquí: `?contratacion_id=` | `pages/PlanesRetornoPage.tsx:23` | solo se lee |
| `{ capturarSesion }` | viene del hook o contexto `useAuth` | lo entrega `useAuth` | `pages/PlanesRetornoPage.tsx:25` | la cambia `useAuth` por dentro |
| `EQUIPOS_LOCALES` | constante del archivo | ['localhost', '127.0.0.1', '[::1]'] | `components/Planes/reglasContratacion.ts:5` | fija en el código |
| `MENSAJE_CHECKOUT_INSEGURO` | constante del archivo | 'No pudimos abrir el pago de forma segura. Inténtalo de nuevo más tar… | `components/Planes/reglasContratacion.ts:38` | fija en el código |
| `MENSAJE_CONTRATACION_PENDIENTE` | constante del archivo | 'Ya tienes una contratación pendiente. Verifica su estado o cancélala… | `components/Planes/reglasContratacion.ts:39` | fija en el código |
| `MENSAJE_PENDIENTE_NO_RECUPERABLE` | constante del archivo | 'Ya tienes una contratación pendiente, pero no pudimos encontrarla en… | `components/Planes/reglasContratacion.ts:40` | fija en el código |
| `MENSAJE_NO_RECUPERO_PENDIENTE` | constante del archivo | 'No pudimos recuperar el estado de tu contratación pendiente. Puedes … | `components/Planes/reglasContratacion.ts:42` | fija en el código |
| `MENSAJE_PLAN_ACTIVANDO` | constante del archivo | 'El pago está confirmado, pero tu plan todavía aparece como gratuito.… | `components/Planes/reglasContratacion.ts:44` | fija en el código |
| `TEXTO_PRECIO_DEMO` | constante del archivo | 'Precio de demostración: no se hace ningún cobro real.' | `components/Planes/reglasContratacion.ts:46` | fija en el código |
| `TEXTOS_CONTRATACION` | constante del archivo | (objeto; ver el código) | `components/Planes/reglasContratacion.ts:49` | fija en el código |
| `size, etiqueta, decorativo` | props (`Props`) | las pasa el componente que lo monta | `components/Spinner.tsx:3` | las cambia el componente padre |
| `MENSAJE_SIN_RED` | constante del archivo | 'No pudimos conectar con el servidor. Revisa tu conexión e inténtalo … | `utils/mensajes.ts:7` | fija en el código |

**Controles**

#### Verificar estado (error de consulta)

- **Qué botón es:** botón, definido en `frontend/web/src/pages/PlanesRetornoPage.tsx:74`
- **Qué hace:** Vuelve a consultar la contratación y el plan cuando la consulta falló.
- **Cuándo se ve o se bloquea:** Solo si estado.tipo === 'error'.

**Recorrido de los datos**

1. **En la pantalla:** clic → setIntento(+1) → el efecto (:36) muestra el spinner «Comprobando tu contratación» y lanza Promise.all. Éxito: se dibuja ResultadoContratacion. Error 404 (de cualquiera de las dos llamadas): «No encontramos esa contratación en tu organización.» (sin botón). Otro error: vuelve «No pudimos consultar tu contratación. Intenta de nuevo.» con este botón.
2. **Qué manda y a dónde:** GET /api/contrataciones/{id}/ — getContratacion() y GET /api/usuarios/me/permisos/ — getPermisosPlan(), en paralelo (frontend/shared/src/api/planes.ts:46 y :24)
3. **Llamada `GET /api/contrataciones/{id}/`**
   - **Capa compartida:** `getContratacion()` en `shared/src/api/planes.ts:46`. Sale con `urlBase` + ruta y, si la ruta es privada, con `Authorization: Bearer`.
   - **Gateway** (`gateway/app/proxy.py`): valida el token (firma, vencimiento y que la sesión siga activa); si no sirve responde 401 y no pasa. Quita el token, pone `X-Usuario-Id`, `X-Organizacion-Id`, `X-Rol`, `X-Sesion-Id` y `X-Correlation-ID`, y la reenvía a `auth`.
   - **Servicio `auth`:** `ContratacionDetalleView.get` en `services/auth/app/contrataciones.py:106`. [Paso a paso](backend.md#ruta-get-api-contrataciones-id).
   - **Base de datos y otros:** lee `contratacion`.
   - **Respuesta:** 200 con la contratación y su estado. 404 si no existe o es de otra organización.
4. **Llamada `GET /api/usuarios/me/permisos/`**
   - **Capa compartida:** `getPermisosPlan()` en `shared/src/api/planes.ts:24`. Sale con `urlBase` + ruta y, si la ruta es privada, con `Authorization: Bearer`.
   - **Gateway** (`gateway/app/proxy.py`): valida el token (firma, vencimiento y que la sesión siga activa); si no sirve responde 401 y no pasa. Quita el token, pone `X-Usuario-Id`, `X-Organizacion-Id`, `X-Rol`, `X-Sesion-Id` y `X-Correlation-ID`, y la reenvía a `auth`.
   - **Servicio `auth`:** `PermisosPlanView.get` en `services/auth/app/permisos_plan.py:40`. [Paso a paso](backend.md#ruta-get-api-usuarios-me-permisos).
   - **Base de datos y otros:** lee el modelo `User` y el plan vigente de la organización.
   - **Respuesta:** 200 con `plan` (`free` o `premium`) y `features`, con `Cache-Control: no-store`.
5. **De vuelta en la pantalla:** la respuesta llega a la misma función del paso 1, que actualiza lo que se ve (éxito y error están descritos ahí).

#### Verificar estado (resultado de la contratación)

- **Qué botón es:** botón, definido en `frontend/web/src/pages/PlanesRetornoPage.tsx:112`
- **Qué hace:** Vuelve a consultar la contratación y el plan para ver si el pago ya se confirmó o si Premium ya está activo.
- **Cuándo se ve o se bloquea:** Se ve si la contratación está 'pendiente' (aunque el plan ya sea premium) o está 'exitosa' y el plan aún no es premium. Con 'exitosa' + premium, 'cancelada' o 'fallida' no se muestra.

**Recorrido de los datos**

1. **En la pantalla:** clic → onVerificar → setIntento(+1) → misma recarga. En pantalla: título y detalle según contrato.estado (pendiente, exitosa, cancelada, fallida); si el plan ya es premium sale «Tu plan Premium está activo.».
2. **Qué manda y a dónde:** GET /api/contrataciones/{id}/ y GET /api/usuarios/me/permisos/
3. **Llamada `GET /api/contrataciones/{id}/`**
   - **Capa compartida:** `getContratacion()` en `shared/src/api/planes.ts:46`. Sale con `urlBase` + ruta y, si la ruta es privada, con `Authorization: Bearer`.
   - **Gateway** (`gateway/app/proxy.py`): valida el token (firma, vencimiento y que la sesión siga activa); si no sirve responde 401 y no pasa. Quita el token, pone `X-Usuario-Id`, `X-Organizacion-Id`, `X-Rol`, `X-Sesion-Id` y `X-Correlation-ID`, y la reenvía a `auth`.
   - **Servicio `auth`:** `ContratacionDetalleView.get` en `services/auth/app/contrataciones.py:106`. [Paso a paso](backend.md#ruta-get-api-contrataciones-id).
   - **Base de datos y otros:** lee `contratacion`.
   - **Respuesta:** 200 con la contratación y su estado. 404 si no existe o es de otra organización.
4. **Llamada `GET /api/usuarios/me/permisos/`**
   - **Capa compartida:** `getPermisosPlan()` en `shared/src/api/planes.ts:24`. Sale con `urlBase` + ruta y, si la ruta es privada, con `Authorization: Bearer`.
   - **Gateway** (`gateway/app/proxy.py`): valida el token (firma, vencimiento y que la sesión siga activa); si no sirve responde 401 y no pasa. Quita el token, pone `X-Usuario-Id`, `X-Organizacion-Id`, `X-Rol`, `X-Sesion-Id` y `X-Correlation-ID`, y la reenvía a `auth`.
   - **Servicio `auth`:** `PermisosPlanView.get` en `services/auth/app/permisos_plan.py:40`. [Paso a paso](backend.md#ruta-get-api-usuarios-me-permisos).
   - **Base de datos y otros:** lee el modelo `User` y el plan vigente de la organización.
   - **Respuesta:** 200 con `plan` (`free` o `premium`) y `features`, con `Cache-Control: no-store`.
5. **De vuelta en la pantalla:** la respuesta llega a la misma función del paso 1, que actualiza lo que se ve (éxito y error están descritos ahí).

#### Volver a Ajustes

- **Qué botón es:** enlace (BotonEnlace → Link), definido en `frontend/web/src/pages/PlanesRetornoPage.tsx:83`
- **Qué hace:** Lleva a Ajustes.
- **Cuándo se ve o se bloquea:** Siempre visible, en todos los estados de la página.

**Recorrido de los datos**

1. **En la pantalla:** clic → Link a /configuracion.
2. **Termina en el navegador:** no llama al backend.
3. **A dónde lleva:** /configuracion

## Observaciones

Lo que apareció al revisar esta área: controles que no hacen nada, código sin usar, comportamientos que conviene conocer y lo que no se pudo confirmar solo leyendo.

- Prefijo real: el cliente arma `${urlBase}${path}` (frontend/shared/src/api/cliente.ts:154); urlBase = window.ojoDesktop.apiUrl ?? VITE_API_URL ?? http://localhost:8000/api (frontend/web/src/main.tsx:11). En k8s la web se compila con VITE_API_URL=/api (k8s/desplegar.sh:116) y en docker-compose con http://localhost:8000/api (docker-compose.yml:371). En todos los casos las rutas quedan bajo /api/…; el valor de window.ojoDesktop.apiUrl (escritorio) no lo revisé.
- Gateway (gateway/config/settings.py RUTAS): /api/usuarios/, /api/auth/, /api/planes/ y /api/contrataciones/ → auth; /api/alertas/ y /api/preferencias-alertas/ → notifications. Ninguna ruta de esta área está en RUTAS_PUBLICAS. Las rutas existen en services/auth/config/urls.py:42-48, :58-59, :73-74 y en services/notifications/notifications/urls.py + views.py:139-166. El backend acepta POST y PATCH en /alertas/{id}/leer/ y /alertas/leer-todas/; la web usa POST.
- Todas las llamadas pasan por pedir(), que ante un 401 intenta renovar la sesión y repetir (cliente.ts:172 en adelante). No tracé ese flujo: es común a toda la app.
- Que cambiar la contraseña lleve a /login lo afirma el comentario de PerfilPage.tsx:46-49 (<RutaPrivada> redirige al quedar sin sesión); no leí RutaPrivada para confirmarlo.
- Botones que no hacen nada (deshabilitados fijos, sin onClick, title «Próximamente»): «Cambiar» de Moneda principal (PerfilPage.tsx:174), «Descargar» en Perfil (PerfilPage.tsx:182) y «Descargar» en Ajustes (ConfiguracionPage.tsx:71, TODO en :69).
- ELIMINAR_CUENTA_WEB_DISPONIBLE (frontend/shared/src/api/eliminarCuenta.ts:12) es una constante en true; no se configura en tiempo de ejecución.
- Comentario desactualizado en App.tsx:154 («S3-AN-06: sin endpoint todavía; sin cargarAccesos…»): la página usa por defecto obtenerHistorialAccesos, el endpoint existe (services/auth/config/urls.py:74) y la prop se llama cargarPagina.
- RecolectoresDeUso (components/Configuracion/RecolectoresDeUso.tsx) se dibuja en Ajustes sin ningún control accionable: solo texto y el estado fijo «Todavía no recibimos su estado».
- dias_anticipacion viaja en el PATCH si cambia, pero la web no tiene control para editarlo: solo se muestra en el detalle de «Antes de cada cobro» (PreferenciasAvisos.tsx:39 y :224).
- «Cancelar contratación» (AccionesPremium.tsx:51) no tiene spinner propio ni diálogo de confirmación.
- «Marcar todas como leídas»: si el servidor responde leidas=0, el toast dice «Marcamos 0 alertas como leídas.» (AlertasPage.tsx:238); no hay caso especial.
- PlanesRetornoPage limpia la URL al entrar (:33) después de guardar contratacion_id en estado. Si se recarga ya sin el parámetro muestra «No encontramos la contratación en este enlace. Revisa tu plan en Ajustes.» y solo queda «Volver a Ajustes». Tampoco borra el intento guardado en localStorage: eso pasa cuando Perfil o Ajustes recuperan la contratación (useContratacionPremium.ts:119-149).
- Cargas automáticas sin control asociado: Perfil llama GET /api/usuarios/me/ al montar (PerfilPage.tsx:60) y, si falla, muestra «No pudimos cargar tu perfil. Intenta de nuevo en unos segundos.» SIN botón de reintento; Perfil y Ajustes llaman GET /api/usuarios/me/permisos/ y GET /api/planes/; Ajustes llama GET /api/preferencias-alertas/; Alertas llama GET /api/alertas/ y GET /api/alertas/contador/ (este último también al volver a la pestaña, ContadorAlertasContext.tsx:59).
- Acciones que no son controles visibles: Escape cancela la edición del nombre (EditarNombre.tsx:108) y cierra el modal de más arriba (Modal.tsx:86); apretar el mouse sobre el fondo cierra los modales de Cambiar correo y Cambiar contraseña, no el de Eliminar cuenta. Con cambios de avisos sin guardar, cerrar o recargar la pestaña dispara el aviso nativo del navegador (hooks/useAvisoAlSalir.ts:13, beforeunload).
- No inventarié como controles los campos de texto (Nombre, Correo nuevo, contraseñas, «Escribe ELIMINAR para confirmar»): el pedido lista botones, enlaces, casillas, interruptores y envíos. Tampoco los controles de AppLayout (menú, cabecera, campana, cerrar sesión): son globales y están fuera de los archivos de partida.

# Botones de la web — Datos y variables comunes

[← Índice de botones de la web](../BOTONES-WEB.md)

Lo que no es de una pantalla en particular. Las tablas de cada pantalla remiten acá cuando dicen «viene del hook o contexto».

### Dirección del backend

| Variable | De dónde sale | Dónde |
|---|---|---|
| `urlBase` | `window.ojoDesktop?.apiUrl` (escritorio), si no `VITE_API_URL`, si no `http://localhost:8000/api`. Toda llamada es `urlBase` + ruta | `web/src/main.tsx:11` |
| `VITE_API_URL` | Variable de entorno de Vite, fija al compilar. En Kubernetes se compila con `/api`; en docker-compose con `http://localhost:8000/api` | `k8s/desplegar.sh:116`, `docker-compose.yml:371` |

### Cabeceras que el cliente agrega a cada llamada

| Cabecera | Valor | Dónde |
|---|---|---|
| `Content-Type` | `application/json` cuando la llamada lleva cuerpo JSON | `shared/src/api/cliente.ts:151` |
| `Authorization` | `Bearer` + el token de acceso guardado | `shared/src/api/cliente.ts:153` |

### Lo que se guarda en el navegador (`localStorage`)

| Clave | Qué guarda | Dónde |
|---|---|---|
| `access_token` | Token de acceso (JWT) de la sesión | `shared/src/auth.ts:199` |
| `refresh_token` | Token para renovar la sesión | `shared/src/auth.ts:200` |
| `desfase_reloj_ms` | Desfase de reloj (por el nombre de la clave; no se trazó su uso) | `shared/src/auth.ts:201` |
| `oag-tema` | Tema elegido (claro u oscuro) | `web/src/hooks/useTema.ts:6` |
| `contratacion_pendiente_` + alcance | Intento de contratación Premium en curso | `web/src/components/Planes/almacenIntentoContratacion.ts:10` |

### Constantes y banderas de la capa compartida

| Constante | Valor | Dónde |
|---|---|---|
| `ELIMINAR_CUENTA_DISPONIBLE` | `true` | `shared/src/api/eliminarCuenta.ts:19` |
| `ELIMINAR_CUENTA_WEB_DISPONIBLE` | `true` | `shared/src/api/eliminarCuenta.ts:12` |
| `LIMITE_ACCESOS` | `20` | `shared/src/api/historialAccesos.ts:21` |
| `LIMITE_PREGUNTA_ASISTENTE` | `500` | `shared/src/api/asistente.ts:4` |
| `ORDEN_PREDETERMINADO` | `'fecha_proximo_cobro'` | `shared/src/api/suscripciones.ts:70` |
| `RECOMENDACIONES_DISPONIBLES` | `true` | `shared/src/api/recomendaciones.ts:8` |
| `TAMANO_PAGINA_ALERTAS` | `10` | `shared/src/api/alertas.ts:42` |
| `TAMANO_PAGINA_CANDIDATOS` | `10` | `shared/src/api/candidatos.ts:58` |
| `USAR_DATOS_DE_EJEMPLO` | `false` | `shared/src/api/suscripciones.ts:10` |
| `USAR_USUARIO_DE_EJEMPLO` | `false` | `shared/src/api/usuarios.ts:5` |

### Contextos globales

#### `AuthContext.tsx`

| Dato o llamada | De dónde sale | Función que lo trae | Dónde se usa |
|---|---|---|---|
| GET `/api/usuarios/me/` | servicio `auth` | `getUsuarioActual()` · shared/src/api/usuarios.ts:27 | `context/AuthContext.tsx:165` |
| POST `/api/auth/logout/` | servicio `auth` · pública | `revocarSesion()` · shared/src/auth.ts:570 | `context/AuthContext.tsx:312` |

| Variable | Qué es | Valor inicial | Dónde se define | Quién la cambia |
|---|---|---|---|---|
| `estado` | estado (useState) | estadoInicial | `context/AuthContext.tsx:114` | `setEstado` en líneas 125 |
| `sesion` | estado (useState) | 0 | `context/AuthContext.tsx:145` | `setSesion` en líneas 148 |
| `estadoRef` | referencia (useRef) | estado | `context/AuthContext.tsx:122` | `.current` asignado en líneas 118, 124 |
| `ultimaPeticion` | referencia (useRef) | 0 | `context/AuthContext.tsx:133` | `.current` asignado en líneas 206 |
| `tokenConocido` | referencia (useRef) | null | `context/AuthContext.tsx:137` | `.current` asignado en líneas 153, 208, 253 |
| `sesionVigente` | referencia (useRef) | 0 | `context/AuthContext.tsx:142` | `.current` asignado en líneas 147 |
| `toast` | viene del hook o contexto `useToast` | lo entrega `useToast` | `context/AuthContext.tsx:113` | la cambia `useToast` por dentro |
| `MENSAJE_SESION_EXPIRADA` | constante del archivo | "Tu sesión expiró. Inicia sesión de nuevo." | `context/AuthContext.tsx:86` | fija en el código |
| `ESPERAS_REINTENTO_MS` | constante del archivo | [2_000, 4_000, 8_000, 16_000, 30_000] | `context/AuthContext.tsx:91` | fija en el código |

#### `CatalogosContext.tsx`

| Dato o llamada | De dónde sale | Función que lo trae | Dónde se usa |
|---|---|---|---|
| GET `/api/catalogos/suscripciones/` | servicio `subscriptions` | `getCatalogosSuscripciones()` · shared/src/api/catalogos.ts:19 | `context/CatalogosContext.tsx:27` |

| Variable | Qué es | Valor inicial | Dónde se define | Quién la cambia |
|---|---|---|---|---|
| `datos` | estado (useState) | null | `context/CatalogosContext.tsx:19` | `setDatos` en líneas 28 |
| `cargando` | estado (useState) | true | `context/CatalogosContext.tsx:20` | `setCargando` en líneas 25, 32 |
| `error` | estado (useState) | null | `context/CatalogosContext.tsx:21` | `setError` en líneas 26, 30 |
| `peticion` | referencia (useRef) | 0 | `context/CatalogosContext.tsx:22` | `.current` asignado en líneas 38 |
| `{ cargando, error, recargar }` | viene del hook o contexto `useCatalogos` | lo entrega `useCatalogos` | `context/CatalogosContext.tsx:53` | la cambia `useCatalogos` por dentro |

#### `ContadorAlertasContext.tsx`

| Dato o llamada | De dónde sale | Función que lo trae | Dónde se usa |
|---|---|---|---|
| GET `/api/alertas/contador/` | servicio `notifications` | `getContadorAlertas()` · shared/src/api/alertas.ts:62 | `context/ContadorAlertasContext.tsx:38` |

| Variable | Qué es | Valor inicial | Dónde se define | Quién la cambia |
|---|---|---|---|---|
| `pendientes` | estado (useState) | null | `context/ContadorAlertasContext.tsx:31` | `setPendientes` en líneas 40, 50 |
| `peticion` | referencia (useRef) | 0 | `context/ContadorAlertasContext.tsx:34` | `.current` asignado en líneas 65 |
| `valor` | derivada (useMemo) | se calcula | `context/ContadorAlertasContext.tsx:69` | se recalcula sola cuando cambian sus dependencias |

#### `ToastContext.tsx`

| Variable | Qué es | Valor inicial | Dónde se define | Quién la cambia |
|---|---|---|---|---|
| `toasts` | estado (useState) | [] | `context/ToastContext.tsx:28` | `setToasts` en líneas 40, 46 |
| `siguienteId` | referencia (useRef) | 1 | `context/ToastContext.tsx:29` | `.current` asignado en líneas 45 |
| `temporizadores` | referencia (useRef) | new Map<number, ReturnType<typeof setTimeout>>() | `context/ToastContext.tsx:32` | no se asigna aquí (la llena React o un hijo) |
| `DURACION_MS` | constante del archivo | 5000 | `context/ToastContext.tsx:13` | fija en el código |
| `MAXIMO_VISIBLES` | constante del archivo | 4 | `context/ToastContext.tsx:17` | fija en el código |

### A qué servicio va cada ruta (gateway)

Según `RUTAS` en `gateway/config/settings.py`. Gana el prefijo más largo.

| Prefijo | Servicio |
|---|---|
| `/api/alertas/` | `notifications` |
| `/api/analitica/` | `analytics` |
| `/api/asistente/` | `analytics` |
| `/api/auth/` | `auth` |
| `/api/candidatos/` | `connectors` |
| `/api/catalogos/paises/` | `auth` |
| `/api/catalogos/suscripciones/` | `subscriptions` |
| `/api/conectores/` | `connectors` |
| `/api/contrataciones/` | `auth` |
| `/api/export/cobros/` | `subscriptions` |
| `/api/hallazgos/` | `subscriptions` |
| `/api/importaciones/` | `connectors` |
| `/api/organizacion/` | `auth` |
| `/api/pagos/` | `auth` |
| `/api/planes/` | `auth` |
| `/api/preferencias-alertas/` | `notifications` |
| `/api/recomendaciones/` | `analytics` |
| `/api/suscripciones/` | `subscriptions` |
| `/api/usos/` | `subscriptions` |
| `/api/usuarios/` | `auth` |

Rutas públicas (no exigen token): `/api/auth/email-verification/confirm/`, `/api/auth/google/`, `/api/auth/google/nonce/`, `/api/auth/login/`, `/api/auth/logout/`, `/api/auth/password-reset/`, `/api/auth/password-reset/confirm/`, `/api/auth/refresh/`, `/api/auth/register/`, `/api/pagos/mock/`, `/api/pagos/webhook/`.

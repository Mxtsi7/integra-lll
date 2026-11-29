# Botones de la web

Inventario de todos los controles accionables del cliente web (`frontend/web`): botones, enlaces, envíos de formulario, interruptores, casillas, selectores, pestañas, paginación y subida de archivos. Para cada uno: **qué hace**, **las rutas** (la de la web a la que lleva y la del backend que llama) y **el flujo** paso a paso. Y para cada pantalla: **de dónde salen los datos** y **las variables**.

- **Código revisado:** `main` en `ba71b66` (28-11-2026). La revisión completa se hizo sobre `5dacb0e` (27-11) y se puso al día con lo único que cambió después en la web: las órdenes de cobro de los candidatos (#242).
- **Alcance:** 248 fichas en 34 pantallas y componentes comunes, en 5 áreas. Un componente común que se usa en varias pantallas (cerrar un modal, «Reintentar», el ojo de la contraseña) tiene una ficha por cada uso, porque el flujo cambia.
- **Fuera de alcance:** la app móvil (`frontend/movil`), el escritorio (`frontend/desktop`, que reutiliza estas mismas pantallas) y la extensión (`frontend/extension`).
- **Cómo se armó:** leyendo el código, no navegando la aplicación. Detalle en [Cómo se verificó](#cómo-se-verificó).

## Archivos

El inventario está separado en un archivo por área, dentro de `frontend/botones-web/`.

| Archivo | Qué trae | Controles |
|---|---|---|
| [botones-web/1-acceso-sesion-y-armazon.md](botones-web/1-acceso-sesion-y-armazon.md) | Acceso, sesión y armazón común | 48 |
| [botones-web/2-suscripciones.md](botones-web/2-suscripciones.md) | Suscripciones | 57 |
| [botones-web/3-panel-calendario-informes.md](botones-web/3-panel-calendario-informes.md) | Panel, calendario, agenda, informes, recomendaciones y asistente | 52 |
| [botones-web/4-perfil-configuracion-alertas-planes.md](botones-web/4-perfil-configuracion-alertas-planes.md) | Perfil, configuración, alertas y planes | 55 |
| [botones-web/5-cuentas-importaciones.md](botones-web/5-cuentas-importaciones.md) | Cuentas conectadas, importaciones y candidatos | 36 |
| [botones-web/comunes.md](botones-web/comunes.md) | Datos y variables comunes: dirección del backend, cabeceras, lo que se guarda en el navegador, constantes, contextos y a qué servicio va cada ruta | — |
| [botones-web/backend.md](botones-web/backend.md) | Recorrido de cada ruta dentro del backend (gateway, vista, tablas y respuesta) y qué controles disparan cada ruta | — |

## Dónde está

| Qué | Dónde |
|---|---|
| Rutas de la web | `frontend/web/src/App.tsx` |
| Páginas | `frontend/web/src/pages/` |
| Componentes | `frontend/web/src/components/` |
| Llamadas al backend | `frontend/shared/src/api/` y `frontend/shared/src/auth.ts` |
| Rutas del gateway | `gateway/` |

## Cómo leer cada control

- **Qué botón es:** el tipo de control y el archivo y línea donde está definido.
- **Qué hace:** el efecto para quien lo toca.
- **Cuándo se ve o se bloquea.**
- **Recorrido de los datos**, numerado, de principio a fin:
  1. **En la pantalla:** qué función corre al tocar el botón, de dónde toma los datos y qué cambia en pantalla en éxito y en error.
  2. **Qué manda y a dónde:** el cuerpo y la ruta de cada llamada.
  3. **Cada llamada**, por donde va pasando: la función de la capa compartida, el gateway, la vista del servicio que la atiende, las tablas que lee o escribe y la respuesta que devuelve.
  4. **De vuelta en la pantalla** y, si corresponde, **a dónde lleva**.

Un botón que no llama al backend termina en el paso 2, en el navegador.

Antes de los controles, cada pantalla trae dos tablas:

- **De dónde salen los datos:** cada llamada al backend (método, ruta y servicio), la función de `shared` que la hace y el archivo y línea donde se usa; más los parámetros de la URL, el almacenamiento del navegador y las constantes compartidas que lee.
- **Variables:** cada estado (`useState`, `useReducer`), referencia (`useRef`), valor derivado (`useMemo`), parámetro de ruta o de URL, valor que entrega un hook o contexto, constante del archivo y las props de cada componente; con su valor inicial, dónde se define y en qué líneas se cambia.

Estas dos tablas se sacan del código con un script: los nombres y las líneas son los del código, pero no explican para qué sirve cada variable. Eso está en el flujo de cada control.

## Mapa de pantallas

| Área | Pantalla o componente | Ruta de la web | Controles |
|---|---|---|---|
| [Acceso, sesión y armazón común](botones-web/1-acceso-sesion-y-armazon.md) | Iniciar sesión (Login) | /login | 8 |
| [Acceso, sesión y armazón común](botones-web/1-acceso-sesion-y-armazon.md) | Registro | /registro | 7 |
| [Acceso, sesión y armazón común](botones-web/1-acceso-sesion-y-armazon.md) | Recuperar contraseña | /recuperar-contrasena | 3 |
| [Acceso, sesión y armazón común](botones-web/1-acceso-sesion-y-armazon.md) | Restablecer contraseña | /restablecer-contrasena?token=… | 5 |
| [Acceso, sesión y armazón común](botones-web/1-acceso-sesion-y-armazon.md) | Verificar correo | /verificar-correo?token=… | 5 |
| [Acceso, sesión y armazón común](botones-web/1-acceso-sesion-y-armazon.md) | Marco de las pantallas de acceso (PantallaAcceso) | global en las pantallas sin AppLayout: /login, /registro, /recuperar-contrasena, /restablecer-contrasena, /verificar-correo | 1 |
| [Acceso, sesión y armazón común](botones-web/1-acceso-sesion-y-armazon.md) | Barra superior (armazón de las páginas privadas) | global en las páginas privadas que usan AppLayout | 5 |
| [Acceso, sesión y armazón común](botones-web/1-acceso-sesion-y-armazon.md) | Barra lateral (menú principal) | global en las páginas privadas que usan AppLayout | 9 |
| [Acceso, sesión y armazón común](botones-web/1-acceso-sesion-y-armazon.md) | Notificaciones (toasts) | global | 1 |
| [Acceso, sesión y armazón común](botones-web/1-acceso-sesion-y-armazon.md) | Modal (componente común) | global: cualquier página que abra un Modal | 2 |
| [Acceso, sesión y armazón común](botones-web/1-acceso-sesion-y-armazon.md) | Estado de carga de catálogos (componente común dentro de los formularios de suscripción) | global dentro de las rutas privadas: se dibuja en NuevaSuscripcionForm y EditarSuscripcionForm | 1 |
| [Acceso, sesión y armazón común](botones-web/1-acceso-sesion-y-armazon.md) | Error con reintento (componente común) | global: lo usan muchas páginas y componentes privados cuando falla una carga | 1 |
| [Suscripciones](botones-web/2-suscripciones.md) | Inicio (lista de suscripciones) | /home | 18 |
| [Suscripciones](botones-web/2-suscripciones.md) | Modal «Nueva suscripción» | /home | 12 |
| [Suscripciones](botones-web/2-suscripciones.md) | Modal «Editar suscripción» | /home | 9 |
| [Suscripciones](botones-web/2-suscripciones.md) | Aviso «Tienes cambios sin guardar. Si sales ahora, se pierden.» (dentro de los modales de crear y editar) | /home | 2 |
| [Suscripciones](botones-web/2-suscripciones.md) | Modal «¿Eliminar suscripción?» | /home | 3 |
| [Suscripciones](botones-web/2-suscripciones.md) | Modal «¿Cancelar {nombre}?» (desde el interruptor de la tarjeta) | /home | 3 |
| [Suscripciones](botones-web/2-suscripciones.md) | Detalle de suscripción | /suscripciones/:id | 10 |
| [Panel, calendario, agenda, informes, recomendaciones y asistente](botones-web/3-panel-calendario-informes.md) | Panel | /dashboard | 19 |
| [Panel, calendario, agenda, informes, recomendaciones y asistente](botones-web/3-panel-calendario-informes.md) | Calendario (vista Mes) | /calendario | 8 |
| [Panel, calendario, agenda, informes, recomendaciones y asistente](botones-web/3-panel-calendario-informes.md) | Calendario (vista Agenda) | /calendario/agenda | 7 |
| [Panel, calendario, agenda, informes, recomendaciones y asistente](botones-web/3-panel-calendario-informes.md) | Informes | /informes | 8 |
| [Panel, calendario, agenda, informes, recomendaciones y asistente](botones-web/3-panel-calendario-informes.md) | Consejos y Recomendaciones | /recomendaciones | 5 |
| [Panel, calendario, agenda, informes, recomendaciones y asistente](botones-web/3-panel-calendario-informes.md) | Asistente financiero | /asistente | 5 |
| [Perfil, configuración, alertas y planes](botones-web/4-perfil-configuracion-alertas-planes.md) | Perfil | /perfil | 26 |
| [Perfil, configuración, alertas y planes](botones-web/4-perfil-configuracion-alertas-planes.md) | Ajustes (Configuración) | /configuracion | 15 |
| [Perfil, configuración, alertas y planes](botones-web/4-perfil-configuracion-alertas-planes.md) | Historial de accesos | /configuracion/historial-accesos | 2 |
| [Perfil, configuración, alertas y planes](botones-web/4-perfil-configuracion-alertas-planes.md) | Centro de alertas | /alertas | 9 |
| [Perfil, configuración, alertas y planes](botones-web/4-perfil-configuracion-alertas-planes.md) | Retorno del pago (Plan Premium) | /planes/retorno | 3 |
| [Cuentas conectadas, importaciones y candidatos](botones-web/5-cuentas-importaciones.md) | Cuentas conectadas | /cuentas | 9 |
| [Cuentas conectadas, importaciones y candidatos](botones-web/5-cuentas-importaciones.md) | Retorno de OAuth (conexión de correo) | /oauth/retorno | 3 |
| [Cuentas conectadas, importaciones y candidatos](botones-web/5-cuentas-importaciones.md) | Importaciones (listado y subida de CSV) | /importaciones | 8 |
| [Cuentas conectadas, importaciones y candidatos](botones-web/5-cuentas-importaciones.md) | Detalle de una importación y revisión de cobros encontrados (candidatos) | /importaciones/:id | 16 |

## Cómo se verificó

1. Se dividió la web en cinco áreas y se inventarió cada una leyendo las páginas, sus componentes hijos, los hooks y las funciones de `frontend/shared/src/api`.
2. Una segunda pasada independiente por área buscó de nuevo todos los `<button`, `Boton`, `Link`, `NavLink`, `<a`, `onClick`, `onSubmit`, casillas, radios, selectores, pestañas y entradas de archivo, y contrastó cada etiqueta, línea, ruta de navegación y ruta HTTP contra el código.
3. Las correcciones y los agregados de esa segunda pasada ya están incorporados en este documento. No cambió ningún método ni ruta HTTP; sí se sumaron controles que faltaban y se precisaron condiciones y textos.

**Límites:** nada de esto se probó en el navegador ni contra el backend desplegado. Los textos de los botones son los del código; los que dibuja un tercero (el botón de Google) pueden verse distinto. Los números de línea corresponden a `ba71b66` y se corren con cualquier cambio posterior.

## Pendiente

- Recorrer la web desplegada con este documento al lado y marcar lo que no coincida.
- Actualizarlo cuando una PR agregue, quite o cambie un botón.

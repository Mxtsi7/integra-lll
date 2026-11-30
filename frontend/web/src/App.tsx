import { Navigate, Route, Routes } from 'react-router-dom';
import {
  restablecerContrasena,
  solicitarRecuperacion,
  RECOMENDACIONES_DISPONIBLES,
  getCuentasConectadas,
  iniciarAutorizacionCorreo,
  desconectarCuenta,
  type ProveedorCorreo,
} from '@ojoalgasto/shared';
import { DashboardPage } from './pages/DashboardPage';
import { PerfilPage } from './pages/PerfilPage';
import { ConfiguracionPage } from './pages/ConfiguracionPage';
import { SuscripcionDetallePage } from './pages/SuscripcionDetallePage';
import { ProximamentePage } from './pages/ProximamentePage';
import { CuentasConectadasPage } from './pages/CuentasConectadasPage';
import { PlanesRetornoPage } from './pages/PlanesRetornoPage';
import { RetornoOAuthPage } from './pages/RetornoOAuthPage';
import { ImportacionPage } from './pages/ImportacionPage';
import { ImportacionesPage } from './pages/ImportacionesPage';
import { CalendarioPage } from './pages/CalendarioPage';
import { AgendaPage } from './pages/AgendaPage';
import { AlertasPage } from './pages/AlertasPage';
import { AsistentePage } from './pages/AsistentePage';
import { ConectarCorreo } from './components/Cuentas/ConectarCorreo';
import { RUTA_AGENDA, RUTA_CALENDARIO } from './components/calendario/rutas';
import { ToastProvider } from './context/ToastContext';
import { CatalogosLayout } from './context/CatalogosContext';
import { ContadorAlertasProvider } from './context/ContadorAlertasContext';
import { AuthProvider } from './context/AuthContext';
import { RutaPrivada, SoloInvitados } from './components/RutaPrivada';
import { RecuperarContrasenaPage } from './pages/RecuperarContrasenaPage';
import { RestablecerContrasenaPage } from './pages/RestablecerContrasenaPage';
import { RecomendacionesPage } from './pages/RecomendacionesPage';
import { InformesPage } from './pages/InformesPage';
import { HistorialAccesosPage } from './pages/HistorialAccesosPage';
import Login from './pages/Login';
import Register from './pages/register';
import Homepage from './pages/Homepage';
import { VerificarCorreoConectado } from './components/VerificarCorreoConectado';

// CH-06: conecta la pantalla de AN-14 con POST /api/auth/password-reset/.
// La respuesta del backend es neutra (no dice si el correo existe), así que
// la pantalla no la necesita: solo importa si la solicitud falló.
async function pedirEnlaceRecuperacion(email: string): Promise<void> {
  await solicitarRecuperacion(email);
}

// CH-07: conecta la pantalla de AN-14 con POST /api/auth/password-reset/confirm/.
// La pantalla entrega (password, token); la API recibe (token, password).
function cambiarContrasena(password: string, token: string): Promise<void> {
  return restablecerContrasena(token, password);
}

// AN-15 / AN-17: inicia la autorización OAuth indicando la ruta de retorno web (AN-16).
async function iniciarFlujoCorreo(proveedor: ProveedorCorreo): Promise<string> {
  const retorno = `${window.location.origin}/oauth/retorno`;
  const autorizacion = await iniciarAutorizacionCorreo(proveedor, retorno);
  return autorizacion.url_autorizacion;
}

export function App() {
  return (
    // Cualquier página puede usar useToast() porque el provider envuelve las rutas.
    // AuthProvider va DENTRO de ToastProvider porque avisa por toast cuando
    // la sesión expira.
    <ToastProvider>
      <AuthProvider>
        <Routes>
          <Route path="/" element={<Navigate to="/dashboard" replace />} />


          {/* Con sesión activa, /login y /registro mandan al panel. */}
          <Route element={<SoloInvitados />}>
            <Route path="/login" element={<Login />} />
            <Route path="/registro" element={<Register />} />
          </Route>

          {/* Rutas de recuperación AN-14. Quedan públicas (fuera de ambas
              guardas): el enlace de restablecer llega por correo y tiene que
              funcionar aunque haya una sesión abierta en este navegador. */}
          <Route
            path="/recuperar-contrasena"
            element={<RecuperarContrasenaPage onSolicitarRecuperacion={pedirEnlaceRecuperacion} />}
          />
          <Route
            path="/restablecer-contrasena"
            element={<RestablecerContrasenaPage onSubmitNewPassword={cambiarContrasena} />}
          />
          <Route
            path="/verificar-correo"
            element={
              <VerificarCorreoConectado />
            }
          />

          {/* Sin sesión válida, todo esto redirige a /login. */}
          <Route element={<RutaPrivada />}>
            {/* CH-31: el número de la campana es uno para todas las páginas
                privadas, y se vuelve a montar con la sesión. */}
            <Route element={<ContadorAlertasProvider><CatalogosLayout /></ContadorAlertasProvider>}>
              <Route path="/dashboard" element={<DashboardPage />} />
              {/* Antes era "/Home" pero el menú enlaza "/home"; React Router
                  no distingue mayúsculas por defecto, se deja igual al enlace. */}
              <Route path="/home" element={<Homepage />} />
              <Route path="/perfil" element={<PerfilPage />} />
              <Route path="/configuracion" element={<ConfiguracionPage />} />
              <Route path="/suscripciones/:id" element={<SuscripcionDetallePage />} />

              {/* Secciones del menú. Las que todavía no tienen backend muestran
                  ProximamentePage; antes caían al comodín y devolvían al Panel
                  en silencio. */}
              <Route path={RUTA_CALENDARIO} element={<CalendarioPage />} />
              <Route path={RUTA_AGENDA} element={<AgendaPage />} />
              {/* AN-20: con RECOMENDACIONES_DISPONIBLES = false se muestra
                  Próximamente y no se llama al backend. VI-17 ya está en main
                  (CH-26), así que hoy es true. */}
              <Route
                path="/recomendaciones"
                element={
                  RECOMENDACIONES_DISPONIBLES ? (
                    <RecomendacionesPage />
                  ) : (
                    <ProximamentePage seccion="recomendaciones" />
                  )
                }
              />
              {/* CH-23 / AN-17: listado real, desconexión y reautorización de cuentas. */}
              <Route
                path="/cuentas"
                element={
                  <CuentasConectadasPage
                    cargarCuentas={getCuentasConectadas}
                    accionConectar={(yaConectados, listadoListo) => (
                      <ConectarCorreo
                        onIniciar={iniciarFlujoCorreo}
                        yaConectados={yaConectados}
                        disponible={listadoListo}
                      />
                    )}
                    onDesconectar={desconectarCuenta}
                    onReautorizar={iniciarFlujoCorreo}
                  />
                }
              />
              {/* AN-16: retorno del proveedor OAuth (Gmail / Outlook) con sesión activa. */}
              <Route path="/oauth/retorno" element={<RetornoOAuthPage />} />
              <Route path="/planes/retorno" element={<PlanesRetornoPage />} />
              {/* CH-27: el progreso de una importación (FE-08). FE-07 lleva
                  acá después de subir un archivo. */}
              <Route path="/importaciones" element={<ImportacionesPage />} />
              <Route path="/importaciones/:id" element={<ImportacionPage />} />
              {/* SE-01 y CH-31: el Centro de alertas (FE-19, FE-20). La
                  campana lleva acá. */}
              <Route path="/alertas" element={<AlertasPage />} />
              {/* S3-CH-14 y S3-CH-15: el chat con el asistente financiero (VI-22). */}
              <Route path="/asistente" element={<AsistentePage />} />
              {/* S3-CH-25: el gasto por mes y la descarga de cobros (VI-06 y VI-25). */}
              <Route path="/informes" element={<InformesPage />} />
              {/* S3-AN-06: sin endpoint todavía; sin cargarAccesos la página lo dice. */}
              <Route path="/configuracion/historial-accesos" element={<HistorialAccesosPage />} />
            </Route>
          </Route>

          <Route path="*" element={<Navigate to="/dashboard" replace />} />
        </Routes>
      </AuthProvider>
    </ToastProvider>
  );
}

import {
  esUrlAutorizacionValida,
  type CuentaConectada,
  type ProveedorCorreo,
} from '@ojoalgasto/shared';
import { Link2, Plug } from 'lucide-react';
import { useEffect, useRef, useState, type ReactNode } from 'react';
import { ListaCuentas, type EstadoListaCuentas } from '../components/Cuentas/ListaCuentas';
import styles from '../components/Cuentas/Cuentas.module.css';
import { AppLayout } from '../components/layout/AppLayout';
import { Boton, BotonEnlace } from '../components/ui/Boton';
import { Modal } from '../components/ui/Modal';
import { Seccion } from '../components/ui/Seccion';
import { useAuth } from '../context/AuthContext';
import { useToast } from '../context/ToastContext';
import { MENSAJE_SIN_RED } from '../utils/mensajes';

const PROVEEDORES_DE_CORREO: ProveedorCorreo[] = ['gmail', 'outlook'];
const MENSAJE_ERROR = 'No pudimos cargar tus cuentas conectadas. Intenta de nuevo.';

export interface CuentasConectadasPageProps {
  cargarCuentas?: () => Promise<CuentaConectada[]>;
  /**
   * El bloque para conectar. Si es una función, recibe los proveedores que ya
   * tienen una cuenta vinculada, para no ofrecer conectar otra del mismo, y si
   * el listado ya cargó: mientras carga o si falló no se sabe qué cuentas hay,
   * y el bloque no debe dejar conectar nada.
   */
  accionConectar?: ReactNode | ((yaConectados: ProveedorCorreo[], listadoListo: boolean) => ReactNode);
  onDesconectar?: (id: string) => Promise<CuentaConectada>;
  onReautorizar?: (proveedor: ProveedorCorreo) => Promise<string>;
  redirigir?: (url: string) => void;
}

export function CuentasConectadasPage({
  cargarCuentas,
  accionConectar,
  onDesconectar,
  onReautorizar,
  redirigir = (url) => window.location.assign(url),
}: CuentasConectadasPageProps) {
  const toast = useToast();
  const { sesion, capturarSesion } = useAuth();
  const [estado, setEstado] = useState<EstadoListaCuentas>(
    cargarCuentas ? { tipo: 'cargando' } : { tipo: 'no_disponible' },
  );
  const [intento, setIntento] = useState(0);

  // Estado del modal de desconexión (AN-17)
  const [cuentaADesconectar, setCuentaADesconectar] = useState<CuentaConectada | null>(null);
  const [desconectando, setDesconectando] = useState(false);
  const [errorDesconexion, setErrorDesconexion] = useState('');

  // Estado de reautorización
  const [reautorizandoId, setReautorizandoId] = useState<string | null>(null);

  // Evita que una respuesta tardía de GET pise una cuenta recién revocada por DELETE.
  const revocadasRef = useRef(new Map<string, CuentaConectada>());

  // Control independiente de montaje y generación por tipo de operación.
  const montadoRef = useRef(true);
  const generacionDesconexionRef = useRef(0);
  const generacionReautorizacionRef = useRef(0);

  useEffect(() => {
    montadoRef.current = true;
    return () => {
      montadoRef.current = false;
      generacionDesconexionRef.current += 1;
      generacionReautorizacionRef.current += 1;
    };
  }, []);

  // Si cambia la sesión (logout / login de otra cuenta), invalida operaciones pendientes.
  useEffect(() => {
    generacionDesconexionRef.current += 1;
    generacionReautorizacionRef.current += 1;
    revocadasRef.current.clear();
    setReautorizandoId(null);
    setCuentaADesconectar(null);
    setDesconectando(false);
    setErrorDesconexion('');
  }, [sesion]);

  useEffect(() => {
    if (!cargarCuentas) {
      setEstado({ tipo: 'no_disponible' });
      return;
    }
    let vigente = true;
    setEstado({ tipo: 'cargando' });
    cargarCuentas()
      .then((cuentas: unknown) => {
        if (!vigente || !montadoRef.current) return;
        if (!Array.isArray(cuentas)) {
          setEstado({ tipo: 'error', mensaje: MENSAJE_ERROR });
          return;
        }
        const consolidadas = (cuentas as CuentaConectada[]).map(
          (item) => revocadasRef.current.get(item.id) ?? item,
        );
        setEstado({ tipo: 'listo', cuentas: consolidadas });
      })
      .catch((err: unknown) => {
        if (vigente && montadoRef.current) {
          setEstado({ tipo: 'error', mensaje: err instanceof TypeError ? MENSAJE_SIN_RED : MENSAJE_ERROR });
        }
      });
    return () => {
      vigente = false;
    };
  }, [cargarCuentas, intento, sesion]);

  function abrirModalDesconexion(cuenta: CuentaConectada) {
    setErrorDesconexion('');
    setCuentaADesconectar(cuenta);
  }

  function cerrarModalDesconexion() {
    if (desconectando) return;
    setCuentaADesconectar(null);
    setErrorDesconexion('');
  }

  async function confirmarDesconexion() {
    if (!cuentaADesconectar || !onDesconectar || desconectando) return;
    const sesionAlIniciar = capturarSesion();
    const generacion = ++generacionDesconexionRef.current;

    setDesconectando(true);
    setErrorDesconexion('');
    try {
      const actualizada = await onDesconectar(cuentaADesconectar.id);
      if (
        !montadoRef.current ||
        generacionDesconexionRef.current !== generacion ||
        capturarSesion() !== sesionAlIniciar
      ) {
        return;
      }
      revocadasRef.current.set(actualizada.id, actualizada);
      setEstado((previo) => {
        if (previo.tipo !== 'listo') return previo;
        return {
          tipo: 'listo',
          cuentas: previo.cuentas.map((c) => (c.id === actualizada.id ? actualizada : c)),
        };
      });
      setCuentaADesconectar(null);
      toast.exito('Cuenta desconectada correctamente.');
    } catch (err: unknown) {
      if (
        !montadoRef.current ||
        generacionDesconexionRef.current !== generacion ||
        capturarSesion() !== sesionAlIniciar
      ) {
        return;
      }
      setErrorDesconexion(
        err instanceof TypeError
          ? MENSAJE_SIN_RED
          : 'No pudimos desconectar la cuenta. Inténtalo de nuevo.',
      );
    } finally {
      if (montadoRef.current && generacionDesconexionRef.current === generacion) {
        setDesconectando(false);
      }
    }
  }

  async function manejarReautorizar(cuenta: CuentaConectada) {
    if (!onReautorizar || reautorizandoId !== null) return;
    if (cuenta.proveedor !== 'gmail' && cuenta.proveedor !== 'outlook') return;

    const sesionAlIniciar = capturarSesion();
    const generacion = ++generacionReautorizacionRef.current;

    setReautorizandoId(cuenta.id);
    try {
      const url = await onReautorizar(cuenta.proveedor);
      if (
        !montadoRef.current ||
        generacionReautorizacionRef.current !== generacion ||
        capturarSesion() !== sesionAlIniciar ||
        revocadasRef.current.has(cuenta.id)
      ) {
        return;
      }
      if (!esUrlAutorizacionValida(cuenta.proveedor, url)) {
        toast.error('No pudimos iniciar la reautorización de forma segura.');
        return;
      }
      redirigir(url);
    } catch {
      if (
        !montadoRef.current ||
        generacionReautorizacionRef.current !== generacion ||
        capturarSesion() !== sesionAlIniciar
      ) {
        return;
      }
      toast.error('No pudimos iniciar la reautorización. Intenta de nuevo.');
    } finally {
      if (montadoRef.current && generacionReautorizacionRef.current === generacion) {
        setReautorizandoId(null);
      }
    }
  }

  // Una cuenta desconectada ya no ocupa su proveedor: se puede conectar otra.
  // Mientras el listado carga o si falló no se sabe qué cuentas hay, así que
  // el bloque de conectar espera (revisión de #253): con el GET lento o caído
  // se podía iniciar OAuth para un proveedor que ya tenía cuenta.
  const listadoListo = estado.tipo !== 'cargando' && estado.tipo !== 'error';
  const yaConectados: ProveedorCorreo[] =
    estado.tipo === 'listo'
      ? PROVEEDORES_DE_CORREO.filter((proveedor) =>
          estado.cuentas.some((c) => c.proveedor === proveedor && c.estado !== 'desconectada'),
        )
      : [];

  return (
    <AppLayout
      headerTitulo="Cuentas conectadas"
      headerSubtitulo="Conecta tu correo y los cobros nuevos se registran solos."
    >
      <div className={styles.grid}>
        <Seccion
          titulo="Conectar una cuenta"
          descripcion="Solo leemos los mensajes de cobros y suscripciones."
          icono={<Plug size={19} aria-hidden="true" />}
          tinte="turquesa"
        >
          {(typeof accionConectar === 'function' ? accionConectar(yaConectados, listadoListo) : accionConectar) ?? (
            <p className={styles.mensaje}>La conexión con Gmail y Outlook todavía no está disponible.</p>
          )}
        </Seccion>

        <Seccion
          titulo="Tus cuentas"
          icono={<Link2 size={19} aria-hidden="true" />}
          tinte="azul"
          accion={
            <BotonEnlace to="/importaciones" variante="sutil" tamano="s">
              Ver importaciones
            </BotonEnlace>
          }
        >
          <ListaCuentas
            estado={estado}
            onReintentar={() => {
              revocadasRef.current.clear();
              setIntento((anterior) => anterior + 1);
            }}
            onPedirDesconexion={onDesconectar ? abrirModalDesconexion : undefined}
            onReautorizar={
              onReautorizar
                ? (proveedor) => {
                    if (estado.tipo !== 'listo') return;
                    const objetivo = estado.cuentas.find(
                      (c) => c.proveedor === proveedor && c.necesita_reautorizacion,
                    );
                    if (objetivo) void manejarReautorizar(objetivo);
                  }
                : undefined
            }
            reautorizandoId={reautorizandoId}
          />
        </Seccion>
      </div>

      {cuentaADesconectar && (
        <Modal
          tipo="alerta"
          titulo="Desconectar cuenta"
          descripcion={`¿Seguro que quieres desconectar ${cuentaADesconectar.cuenta_externa}?`}
          alCerrar={cerrarModalDesconexion}
        >
          <p className={styles.cuentaExterna}>
            Dejaremos de leer mensajes nuevos de este correo. Las suscripciones que ya se importaron se
            conservarán en tu historial.
          </p>

          {errorDesconexion && (
            <p role="alert" className={styles.cuentaAviso}>
              {errorDesconexion}
            </p>
          )}

          <div className={styles.modalPie}>
            <Boton
              variante="sutil"
              disabled={desconectando}
              onClick={cerrarModalDesconexion}
            >
              Cancelar
            </Boton>
            <Boton
              variante="peligro"
              cargando={desconectando}
              disabled={desconectando}
              onClick={() => void confirmarDesconexion()}
            >
              Confirmar desconexión
            </Boton>
          </div>
        </Modal>
      )}
    </AppLayout>
  );
}

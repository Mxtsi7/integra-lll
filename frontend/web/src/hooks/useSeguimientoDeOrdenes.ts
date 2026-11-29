import type { CandidatoDetectado } from '@ojoalgasto/shared';
import { useCallback, useEffect, useRef, useState } from 'react';

/**
 * Cuánto se espera antes de cada consulta mientras una orden no tiene respuesta. Suman menos que el
 * plazo, para que la última consulta alcance a responder.
 */
export const ESPERAS_DEL_SEGUIMIENTO_MS: readonly number[] = [5000, 5000, 10000, 10000, 15000, 15000, 30000, 30000, 30000, 20000];

/** Cuánto se espera la respuesta de cada consulta antes de cancelarla y darla por perdida. */
export const LIMITE_DE_CADA_CONSULTA_MS = 10_000;

/**
 * Lo máximo que se pregunta sin ver avances, sumando esperas y consultas: después se deja de hacerlo,
 * porque una orden puede quedar esperando mucho si Suscripciones o la cola de mensajes no están
 * disponibles. El rato de más con la pestaña oculta, cuando no se pregunta, no cuenta.
 */
export const PLAZO_DEL_SEGUIMIENTO_MS = 180_000;

/** Una orden confirmada que todavía no es ni `aplicada` ni `fallida`. */
function esperaRespuesta(candidato: CandidatoDetectado): boolean {
  return candidato.estado === 'confirmado' && (candidato.aplicacion === 'por_enviar' || candidato.aplicacion === 'enviada');
}

/**
 * RF-14: pregunta por la lista mientras alguno de los cobros que se ven espera la respuesta de
 * Suscripciones, para mostrar si se aplicó o falló sin recargar la página.
 *
 * - No pregunta si no hay órdenes en espera, ni con la pestaña oculta, ni mientras `enPausa`.
 * - Cada avance (otra orden en espera, o un paso más) vuelve a empezar por las esperas cortas.
 * - Una consulta que no responde se cancela al vencer su límite y se pasa a la siguiente.
 * - Agotadas las esperas o el plazo deja de preguntar: `estaDetenido` y `reanudar`.
 * - Al pausar, reanudar o salir se cancela la consulta en curso.
 *
 * @param candidatos los cobros que se ven ahora, o null mientras no hay lista.
 * @param refrescar vuelve a leerlos sin vaciar la lista y devuelve false si ya no hay que seguir
 *   preguntando. Tiene que terminar apenas se cancele su señal, y cambiar solo si cambia lo que se pide.
 */
export function useSeguimientoDeOrdenes(
  candidatos: readonly CandidatoDetectado[] | null,
  refrescar: (senal: AbortSignal) => Promise<boolean>,
  enPausa: boolean,
) {
  // Qué se está esperando. Es un texto para que una lista nueva con lo mismo no reinicie las esperas.
  const ordenesEnEspera = (candidatos ?? [])
    .filter(esperaRespuesta)
    .map((candidato) => `${candidato.id}:${candidato.aplicacion}`)
    .join('|');
  const [detenidoPara, setDetenidoPara] = useState<string | null>(null);
  const [reanudaciones, setReanudaciones] = useState(0);
  const preguntarYa = useRef(false);

  useEffect(() => {
    if (ordenesEnEspera === '' || enPausa) return;
    let activo = true;
    let temporizador: ReturnType<typeof setTimeout> | undefined;
    // true si tocaba preguntar con la pestaña oculta: se pregunta al volver.
    let quedoPendiente = false;
    let consultasHechas = 0;
    // Lo que ya se gastó del plazo.
    let tiempoUsado = 0;
    let consultaEnCurso: AbortController | undefined;

    const programar = () => {
      const espera = ESPERAS_DEL_SEGUIMIENTO_MS[consultasHechas];
      if (espera === undefined || tiempoUsado + espera >= PLAZO_DEL_SEGUIMIENTO_MS) {
        setDetenidoPara(ordenesEnEspera);
        return;
      }
      tiempoUsado += espera;
      temporizador = setTimeout(() => {
        if (document.visibilityState === 'hidden') {
          quedoPendiente = true;
          return;
        }
        void consultar();
      }, espera);
    };

    const consultar = async () => {
      consultasHechas += 1;
      const controlador = new AbortController();
      consultaEnCurso = controlador;
      const limite = Math.min(LIMITE_DE_CADA_CONSULTA_MS, PLAZO_DEL_SEGUIMIENTO_MS - tiempoUsado);
      const vencimiento = setTimeout(() => controlador.abort(), limite);
      const inicio = Date.now();
      const haySiguiente = await refrescar(controlador.signal);
      clearTimeout(vencimiento);
      tiempoUsado += Date.now() - inicio;
      if (activo && haySiguiente) programar();
    };

    const alCambiarVisibilidad = () => {
      if (document.visibilityState !== 'visible' || !quedoPendiente) return;
      quedoPendiente = false;
      void consultar();
    };
    document.addEventListener('visibilitychange', alCambiarVisibilidad);

    setDetenidoPara(null);
    if (preguntarYa.current) {
      preguntarYa.current = false;
      void consultar();
    } else {
      programar();
    }

    return () => {
      activo = false;
      if (temporizador !== undefined) clearTimeout(temporizador);
      consultaEnCurso?.abort();
      document.removeEventListener('visibilitychange', alCambiarVisibilidad);
    };
  }, [ordenesEnEspera, enPausa, reanudaciones, refrescar]);

  /** Pregunta enseguida y empieza las esperas de nuevo. */
  const reanudar = useCallback(() => {
    preguntarYa.current = true;
    setReanudaciones((anteriores) => anteriores + 1);
  }, []);

  return { estaDetenido: ordenesEnEspera !== '' && detenidoPara === ordenesEnEspera, reanudar };
}

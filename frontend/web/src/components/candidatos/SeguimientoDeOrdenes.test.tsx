// @vitest-environment jsdom
import '@testing-library/jest-dom/vitest';
import { act, cleanup, fireEvent, render, screen } from '@testing-library/react';
import type { ReactNode } from 'react';
import { afterEach, beforeEach, describe, expect, it, vi } from 'vitest';
import type { CandidatoDetectado } from '@ojoalgasto/shared';
import { pedir } from '../../../../shared/src/api/cliente';
import { guardarTokens } from '../../../../shared/src/auth';
import { AuthProvider } from '../../context/AuthContext';
import { ToastProvider } from '../../context/ToastContext';
import {
  ESPERAS_DEL_SEGUIMIENTO_MS,
  LIMITE_DE_CADA_CONSULTA_MS,
  PLAZO_DEL_SEGUIMIENTO_MS,
} from '../../hooks/useSeguimientoDeOrdenes';
import { candidatoDePrueba, paginaDeCandidatosDePrueba } from '../../test/candidatosDePrueba';
import { crearTokenDePrueba } from '../../test/tokensDePrueba';
import { RevisionDeCandidatos } from './RevisionDeCandidatos';

// Solo se simula la red (pedir). La revisión, sus hooks y el AuthProvider son los reales.
vi.mock('../../../../shared/src/api/cliente', async (importOriginal) => {
  const real = await importOriginal<typeof import('../../../../shared/src/api/cliente')>();
  return { ...real, pedir: vi.fn() };
});

const TOKEN_DE_A = crearTokenDePrueba({ user_id: 7, organizacion_id: 'org-a', sid: 'sesion-a', jti: 'a-1' });
const TOKEN_DE_B = crearTokenDePrueba({ user_id: 8, organizacion_id: 'org-b', sid: 'sesion-b', jti: 'b-1' });
const PERSONA_A = { id: '7', nombre: 'Ana', correo: 'ana@ejemplo.com', rol: 'titular', organizacion_id: 'org-a', plan: 'premium' };

const PROPUESTO = candidatoDePrueba({ id: 'c-2', servicio: 'Netflix' });
function spotify(aplicacion: CandidatoDetectado['aplicacion']): CandidatoDetectado {
  return candidatoDePrueba({ id: 'c-1', servicio: 'Spotify', estado: 'confirmado', estado_legible: 'Confirmado', aplicacion });
}
const pagina = (...results: CandidatoDetectado[]) => paginaDeCandidatosDePrueba({ count: results.length, results });

const TEXTO_ENVIADA = /orden enviada, esperando respuesta de Suscripciones/;
const AVISO_SIN_RESPUESTA = /Suscripciones todavía no responde/;
const TIEMPO_TOTAL_MS = ESPERAS_DEL_SEGUIMIENTO_MS.reduce((suma, espera) => suma + espera, 0);

/** Las respuestas de la lista, en orden. La última se repite. */
let respuestas: Array<() => Promise<unknown>>;
const responder = (...datos: unknown[]) => {
  respuestas = datos.map((dato) => () => Promise.resolve(dato));
};
const llamadasALaLista = () => vi.mocked(pedir).mock.calls.filter(([ruta]) => String(ruta).startsWith('/candidatos/?'));
const consultas = () => llamadasALaLista().length;
/** La señal con la que salió la consulta número `numero` (la 1 es la primera carga). */
const senalDeLaConsulta = (numero: number) => llamadasALaLista()[numero - 1][1]?.signal;
/** Una consulta que se queda esperando para siempre, aunque la cancelen. */
const queNuncaResponde = () => new Promise<never>(() => {});

function diferida<T>() {
  let resolver!: (valor: T) => void;
  const promesa = new Promise<T>((alResolver) => {
    resolver = alResolver;
  });
  return { promesa, resolver };
}

function Proveedores({ children }: { children: ReactNode }) {
  return (
    <ToastProvider>
      <AuthProvider>{children}</AuthProvider>
    </ToastProvider>
  );
}

const avanzar = (milisegundos: number) =>
  act(async () => {
    await vi.advanceTimersByTimeAsync(milisegundos);
  });

async function montar() {
  const montaje = render(<RevisionDeCandidatos importacion="imp-1" />, { wrapper: Proveedores });
  await avanzar(0);
  return montaje;
}

let visibilidad: DocumentVisibilityState;
async function cambiarVisibilidad(nueva: DocumentVisibilityState) {
  visibilidad = nueva;
  await act(async () => {
    document.dispatchEvent(new Event('visibilitychange'));
    await vi.advanceTimersByTimeAsync(0);
  });
}

beforeEach(() => {
  vi.useFakeTimers();
  localStorage.clear();
  visibilidad = 'visible';
  Object.defineProperty(document, 'visibilityState', { configurable: true, get: () => visibilidad });
  guardarTokens({ access_token: TOKEN_DE_A, refresh_token: 'refresh-a' });
  vi.mocked(pedir).mockReset().mockImplementation((ruta: string) => {
    if (ruta.startsWith('/candidatos/?')) {
      const siguiente = respuestas.length > 1 ? respuestas.shift()! : respuestas[0];
      return siguiente() as Promise<never>;
    }
    if (ruta.endsWith('/confirmar/')) return Promise.resolve(spotify('por_enviar')) as Promise<never>;
    return Promise.resolve(PERSONA_A) as Promise<never>;
  });
});

afterEach(() => {
  cleanup();
  vi.useRealTimers();
});

describe('resultado final de cada confirmación (RF-14, CU-13)', () => {
  it.each([
    ['aplicada', /aplicada en Suscripciones/],
    ['fallida', /Suscripciones no pudo aplicar la orden/],
  ] as const)('una orden enviada pasa a %s sin tocar nada, y entonces se deja de preguntar', async (resultado, texto) => {
    responder(pagina(spotify('enviada')), pagina(spotify(resultado)));
    await montar();
    expect(screen.getByText(TEXTO_ENVIADA)).toBeInTheDocument();

    await avanzar(ESPERAS_DEL_SEGUIMIENTO_MS[0]);

    expect(screen.getByText(texto)).toBeInTheDocument();
    expect(consultas()).toBe(2);
    await avanzar(TIEMPO_TOTAL_MS);
    expect(consultas()).toBe(2);
    expect(screen.queryByText(AVISO_SIN_RESPUESTA)).not.toBeInTheDocument();
  });

  it('después de confirmar, la lista muestra cada paso hasta el resultado', async () => {
    responder(pagina(candidatoDePrueba({ id: 'c-1', servicio: 'Spotify' })), pagina(spotify('por_enviar')), pagina(spotify('enviada')), pagina(spotify('aplicada')));
    await montar();

    fireEvent.click(screen.getByRole('checkbox', { name: /^Seleccionar Spotify,/ }));
    fireEvent.click(screen.getByRole('button', { name: 'Confirmar 1 cobro' }));
    await avanzar(0);

    expect(screen.getByLabelText('Resultado de la confirmación')).toHaveTextContent('el estado de cada cobro se actualiza en la lista');
    expect(screen.getByText(/orden por enviar a Suscripciones/)).toBeInTheDocument();
    await avanzar(ESPERAS_DEL_SEGUIMIENTO_MS[0]);
    expect(screen.getByText(TEXTO_ENVIADA)).toBeInTheDocument();
    await avanzar(ESPERAS_DEL_SEGUIMIENTO_MS[0]);
    expect(screen.getByText(/aplicada en Suscripciones/)).toBeInTheDocument();
  });

  it('sin órdenes en espera no pregunta más', async () => {
    responder(pagina(PROPUESTO, spotify('aplicada')));
    await montar();

    await avanzar(TIEMPO_TOTAL_MS);

    expect(consultas()).toBe(1);
  });

  it('un fallo al preguntar deja la lista y la selección como estaban', async () => {
    respuestas = [
      () => Promise.resolve(pagina(spotify('enviada'), PROPUESTO)),
      () => Promise.reject(new TypeError('Failed to fetch')),
      () => Promise.resolve(pagina(spotify('aplicada'), PROPUESTO)),
    ];
    await montar();
    fireEvent.click(screen.getByRole('checkbox', { name: /^Seleccionar Netflix,/ }));

    await avanzar(ESPERAS_DEL_SEGUIMIENTO_MS[0]);

    expect(consultas()).toBe(2);
    expect(screen.queryByRole('alert')).not.toBeInTheDocument();
    expect(screen.getByText(TEXTO_ENVIADA)).toBeInTheDocument();
    expect(screen.getByRole('checkbox', { name: /^Seleccionar Netflix,/ })).toBeChecked();

    await avanzar(ESPERAS_DEL_SEGUIMIENTO_MS[1]);
    expect(screen.getByText(/aplicada en Suscripciones/)).toBeInTheDocument();
    expect(screen.getByRole('checkbox', { name: /^Seleccionar Netflix,/ })).toBeChecked();
  });

  it('si no llega la respuesta deja de preguntar, lo dice y permite actualizar a mano', async () => {
    responder(pagina(spotify('enviada')));
    await montar();

    for (const espera of ESPERAS_DEL_SEGUIMIENTO_MS) await avanzar(espera);

    expect(consultas()).toBe(1 + ESPERAS_DEL_SEGUIMIENTO_MS.length);
    expect(screen.getByText(AVISO_SIN_RESPUESTA)).toBeInTheDocument();
    await avanzar(TIEMPO_TOTAL_MS);
    expect(consultas()).toBe(1 + ESPERAS_DEL_SEGUIMIENTO_MS.length);

    responder(pagina(spotify('aplicada')));
    fireEvent.click(screen.getByRole('button', { name: 'Actualizar estado' }));
    await avanzar(0);

    expect(screen.getByText(/aplicada en Suscripciones/)).toBeInTheDocument();
    expect(screen.queryByText(AVISO_SIN_RESPUESTA)).not.toBeInTheDocument();
    expect(screen.getByRole('region', { name: 'Cobros encontrados' })).toHaveFocus();
  });

  it('con la pestaña oculta no pregunta, y al volver pregunta enseguida', async () => {
    responder(pagina(spotify('enviada')), pagina(spotify('aplicada')));
    await montar();
    await cambiarVisibilidad('hidden');

    await avanzar(TIEMPO_TOTAL_MS);
    expect(consultas()).toBe(1);

    await cambiarVisibilidad('visible');
    expect(consultas()).toBe(2);
    expect(screen.getByText(/aplicada en Suscripciones/)).toBeInTheDocument();
  });

  it('al salir de la pantalla no queda ninguna consulta pendiente', async () => {
    responder(pagina(spotify('enviada')));
    const { unmount } = await montar();

    unmount();
    await avanzar(TIEMPO_TOTAL_MS);

    expect(consultas()).toBe(1);
  });

  it('una consulta que salió antes de confirmar no pisa lo que se leyó después', async () => {
    const consultaVieja = diferida<unknown>();
    respuestas = [
      () => Promise.resolve(pagina(spotify('enviada'), PROPUESTO)),
      () => consultaVieja.promesa,
      () => Promise.resolve(pagina(spotify('enviada'), { ...PROPUESTO, estado: 'confirmado', estado_legible: 'Confirmado', aplicacion: 'por_enviar' })),
    ];
    await montar();
    await avanzar(ESPERAS_DEL_SEGUIMIENTO_MS[0]); // sale la consulta que se queda esperando

    fireEvent.click(screen.getByRole('checkbox', { name: /^Seleccionar Netflix,/ }));
    fireEvent.click(screen.getByRole('button', { name: 'Confirmar 1 cobro' }));
    await avanzar(0);
    expect(screen.getByText(/orden por enviar a Suscripciones/)).toBeInTheDocument();

    await act(async () => consultaVieja.resolver(pagina(spotify('enviada'), PROPUESTO)));

    expect(screen.getByText(/orden por enviar a Suscripciones/)).toBeInTheDocument();
    expect(screen.queryByRole('checkbox', { name: /^Seleccionar Netflix,/ })).not.toBeInTheDocument();
  });

  it('si entra otra sesión, no se aplica la respuesta pendiente ni se vuelve a preguntar', async () => {
    const consultaDeA = diferida<unknown>();
    respuestas = [() => Promise.resolve(pagina(spotify('enviada'))), () => consultaDeA.promesa];
    await montar();
    await avanzar(ESPERAS_DEL_SEGUIMIENTO_MS[0]);
    expect(consultas()).toBe(2);

    await act(async () => {
      guardarTokens({ access_token: TOKEN_DE_B, refresh_token: 'refresh-b' });
      window.dispatchEvent(new StorageEvent('storage', { key: 'access_token' }));
    });
    await act(async () => consultaDeA.resolver(pagina(spotify('aplicada'))));
    await avanzar(TIEMPO_TOTAL_MS);

    expect(screen.queryByText(/aplicada en Suscripciones/)).not.toBeInTheDocument();
    expect(consultas()).toBe(2);
    // El seguimiento de A terminó: tampoco avisa que sigue sin respuesta.
    expect(screen.queryByText(AVISO_SIN_RESPUESTA)).not.toBeInTheDocument();
  });
});

describe('una consulta que no responde (RF-14)', () => {
  const enviada = () => Promise.resolve(pagina(spotify('enviada')));

  it('no deja el seguimiento abierto: avisa dentro de los tres minutos y deja de preguntar', async () => {
    respuestas = [enviada, queNuncaResponde];
    await montar();

    await avanzar(5000);
    expect(consultas()).toBe(2);
    await avanzar(181_000);

    expect(screen.getByText(AVISO_SIN_RESPUESTA)).toBeInTheDocument();
    expect(screen.getByRole('button', { name: 'Actualizar estado' })).toBeInTheDocument();
    expect(screen.getByText(TEXTO_ENVIADA)).toBeInTheDocument();
    const hechas = consultas();
    await avanzar(181_000);
    expect(consultas()).toBe(hechas);
  });

  it('se cancela al vencer su límite y el seguimiento sigue con la siguiente', async () => {
    respuestas = [enviada, queNuncaResponde, () => Promise.resolve(pagina(spotify('aplicada')))];
    await montar();
    await avanzar(ESPERAS_DEL_SEGUIMIENTO_MS[0]);
    expect(senalDeLaConsulta(2)?.aborted).toBe(false);

    await avanzar(LIMITE_DE_CADA_CONSULTA_MS);
    expect(senalDeLaConsulta(2)?.aborted).toBe(true);
    await avanzar(ESPERAS_DEL_SEGUIMIENTO_MS[1]);

    expect(consultas()).toBe(3);
    expect(screen.getByText(/aplicada en Suscripciones/)).toBeInTheDocument();
  });

  it('si responde después de vencida, esa respuesta ya no se aplica', async () => {
    const tardia = diferida<unknown>();
    respuestas = [enviada, () => tardia.promesa, enviada];
    await montar();
    await avanzar(ESPERAS_DEL_SEGUIMIENTO_MS[0]);
    await avanzar(LIMITE_DE_CADA_CONSULTA_MS);

    await act(async () => tardia.resolver(pagina(spotify('fallida'))));

    expect(screen.getByText(TEXTO_ENVIADA)).toBeInTheDocument();
  });

  it('después del aviso, «Actualizar estado» vuelve a consultar y lo viejo no pisa el resultado', async () => {
    const tardia = diferida<unknown>();
    respuestas = [enviada, () => tardia.promesa, queNuncaResponde];
    await montar();
    await avanzar(ESPERAS_DEL_SEGUIMIENTO_MS[0]);
    await avanzar(181_000);

    responder(pagina(spotify('aplicada')));
    fireEvent.click(screen.getByRole('button', { name: 'Actualizar estado' }));
    await avanzar(0);
    expect(screen.getByText(/aplicada en Suscripciones/)).toBeInTheDocument();
    await act(async () => tardia.resolver(pagina(spotify('enviada'))));

    expect(screen.getByText(/aplicada en Suscripciones/)).toBeInTheDocument();
    expect(screen.queryByText(TEXTO_ENVIADA)).not.toBeInTheDocument();
  });

  it('con respuestas lentas tampoco pasa del plazo', async () => {
    const lenta = () =>
      new Promise((resolver) => setTimeout(() => resolver(pagina(spotify('enviada'))), LIMITE_DE_CADA_CONSULTA_MS - 1000));
    respuestas = [enviada, lenta];
    await montar();

    await avanzar(PLAZO_DEL_SEGUIMIENTO_MS);

    expect(screen.getByText(AVISO_SIN_RESPUESTA)).toBeInTheDocument();
  });

  it('el rato con la pestaña oculta no gasta el plazo', async () => {
    responder(pagina(spotify('enviada')));
    await montar();
    await cambiarVisibilidad('hidden');
    await avanzar(PLAZO_DEL_SEGUIMIENTO_MS * 2);

    await cambiarVisibilidad('visible');
    await avanzar(ESPERAS_DEL_SEGUIMIENTO_MS[1]);

    expect(consultas()).toBe(3);
    expect(screen.queryByText(AVISO_SIN_RESPUESTA)).not.toBeInTheDocument();
  });

  it('salir de la pantalla cancela la consulta en curso', async () => {
    respuestas = [enviada, queNuncaResponde];
    const { unmount } = await montar();
    await avanzar(ESPERAS_DEL_SEGUIMIENTO_MS[0]);

    unmount();

    expect(senalDeLaConsulta(2)?.aborted).toBe(true);
    await avanzar(PLAZO_DEL_SEGUIMIENTO_MS);
    expect(consultas()).toBe(2);
  });

  it('si entra otra sesión con la consulta colgada, al vencer no vuelve a preguntar ni avisa', async () => {
    respuestas = [enviada, queNuncaResponde];
    await montar();
    await avanzar(ESPERAS_DEL_SEGUIMIENTO_MS[0]);

    await act(async () => {
      guardarTokens({ access_token: TOKEN_DE_B, refresh_token: 'refresh-b' });
      window.dispatchEvent(new StorageEvent('storage', { key: 'access_token' }));
    });
    await avanzar(PLAZO_DEL_SEGUIMIENTO_MS);

    expect(consultas()).toBe(2);
    expect(screen.queryByText(AVISO_SIN_RESPUESTA)).not.toBeInTheDocument();
  });

  it('confirmar otro cobro cancela la consulta en curso', async () => {
    const conPropuesto = () => Promise.resolve(pagina(spotify('enviada'), PROPUESTO));
    respuestas = [conPropuesto, queNuncaResponde, conPropuesto];
    await montar();
    await avanzar(ESPERAS_DEL_SEGUIMIENTO_MS[0]);

    fireEvent.click(screen.getByRole('checkbox', { name: /^Seleccionar Netflix,/ }));
    fireEvent.click(screen.getByRole('button', { name: 'Confirmar 1 cobro' }));
    await avanzar(0);

    expect(senalDeLaConsulta(2)?.aborted).toBe(true);
  });
});

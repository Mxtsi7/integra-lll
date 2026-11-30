export function normalizarDominio(entrada) {
  if (typeof entrada !== 'string') return null;
  const dominio = entrada.trim().toLowerCase().replace(/\.$/, '');
  if (!/^(?:[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?\.)+[a-z]{2,63}$/.test(dominio)) return null;
  return dominio.length <= 253 ? dominio : null;
}

export function dominioAutorizado(direccion, dominios) {
  try {
    const url = new URL(direccion);
    if (url.protocol !== 'https:' || url.username || url.password || (url.port && url.port !== '443')) return null;
    const dominio = normalizarDominio(url.hostname);
    return dominios.includes(dominio) ? dominio : null;
  } catch { return null; } // Una pestaña interna o en carga puede no tener URL.
}

export function leerAsociaciones(texto, dominios) {
  const asociaciones = {};
  const uuid = /^[0-9a-f]{8}-[0-9a-f]{4}-[1-8][0-9a-f]{3}-[89ab][0-9a-f]{3}-[0-9a-f]{12}$/i;
  for (const linea of texto.split(/\r?\n/).filter(linea => linea.trim())) {
    const partes = linea.split('=');
    const dominio = normalizarDominio(partes[0]);
    const id = partes[1]?.trim();
    if (partes.length !== 2 || !dominios.includes(dominio) || !uuid.test(id ?? '') || Object.hasOwn(asociaciones, dominio)) {
      throw new Error('Cada asociación requiere un dominio autorizado único y un UUID de suscripción.');
    }
    asociaciones[dominio] = id.toLowerCase();
  }
  return asociaciones;
}

export const MAX_DOMINIOS = 20;

/** @param {{id: string, dominio_uso?: string, estado?: string}[]} suscripciones */
export function asociacionesDeCuenta(suscripciones) {
  const candidatos = suscripciones.filter(suscripcion =>
    suscripcion.estado !== 'cancelado' && suscripcion.dominio_uso &&
    normalizarDominio(suscripcion.dominio_uso) === suscripcion.dominio_uso);
  const frecuencia = new Map();
  for (const { dominio_uso } of candidatos) {
    frecuencia.set(dominio_uso, (frecuencia.get(dominio_uso) ?? 0) + 1);
  }
  const elegibles = candidatos.filter(({ dominio_uso }) => frecuencia.get(dominio_uso) === 1)
    .sort((primera, segunda) => primera.dominio_uso < segunda.dominio_uso ? -1 : 1);
  return {
    asociaciones: Object.fromEntries(elegibles.slice(0, MAX_DOMINIOS)
      .map(({ id, dominio_uso }) => [dominio_uso, id])),
    fueraDeLimite: new Set(elegibles.slice(MAX_DOMINIOS).map(({ dominio_uso }) => dominio_uso)),
  };
}

export function mismasAsociaciones(asociaciones, esperadas) {
  const registros = Object.entries(asociaciones ?? {});
  return registros.length === Object.keys(esperadas).length &&
    registros.every(([dominio, id]) => esperadas[dominio] === id);
}

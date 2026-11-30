import { asociacionesDeCuenta, MAX_DOMINIOS, mismasAsociaciones } from './dominio.js';
import { resumirMinutos } from './medicion.js';

const elemento = selector => document.querySelector(selector);
const estado = elemento('#estado');
const autorizar = elemento('#autorizar');
const urlBase = __URL_API_EXTENSION__;
const textosCaptura = {
  activo: 'Registrando uso',
  sin_dominio_autorizado: 'Esperando un sitio autorizado',
  sin_consentimiento: 'Registro desactivado',
  sin_foco: 'Chrome está en segundo plano',
  inactivo: 'En pausa por inactividad',
  bloqueado: 'Pantalla bloqueada',
  pausado: 'Registro en pausa',
  navegando: 'Cargando página',
};

let generacion = 0;
let preparacion;
let configuracion;
let suscripciones = [];
let asociaciones = {};
let fueraDeLimite = new Set();
let listaCargada = false;
let conectado = false;
let sincronizacion = [];

function mostrarObservacion(observacion) {
  const texto = textosCaptura[observacion?.estado] ?? 'Registro en espera';
  elemento('#observacion').textContent = observacion?.dominio
    ? texto + ' · ' + observacion.dominio
    : texto;
}

function mostrarMinutos(medicion) {
  const minutos = Object.values(resumirMinutos(medicion)).reduce((total, valor) => total + valor, 0);
  elemento('#minutos').textContent = minutos ? minutos.toLocaleString('es-CL') + ' min en esta sesión' : '';
}

function mostrarSincronizacion(valores = []) {
  sincronizacion = valores;
  elemento('#sincronizacion').textContent = valores.map(registro => {
    const nombre = suscripciones.find(suscripcion => suscripcion.id === registro.suscripcionId)?.nombre ?? 'Suscripción';
    const ultimoEnvio = registro.ultimoEnvio ? new Date(registro.ultimoEnvio).toLocaleString('es-CL') : 'sin envíos confirmados';
    return [nombre + ' · ' + registro.pendientes + ' pendientes · Último envío: ' + ultimoEnvio,
      registro.accionPendiente && 'Por confirmar: ' + registro.accionPendiente, registro.error].filter(Boolean).join('. ');
  }).join('\n');
}

function mostrarControles() {
  const autorizado = configuracion?.consentimiento;
  const vigente = autorizado && listaCargada && mismasAsociaciones(configuracion.asociaciones, asociaciones);
  elemento('#configuracion').hidden = !conectado || !listaCargada || !Object.keys(asociaciones).length || !!vigente;
  elemento('#captura').hidden = !autorizado;
  elemento('#pausar').hidden = !autorizado || !!configuracion.pausado;
  elemento('#reanudar').hidden = !configuracion?.pausado || !vigente;
}

function mostrarSesion() {
  elemento('#acceso').hidden = conectado;
  elemento('#cuenta').hidden = !conectado;
  mostrarControles();
}

function mostrarCuenta() {
  elemento('#lista-suscripciones').replaceChildren(...suscripciones.map(suscripcion => {
    const fila = document.createElement('li');
    const nombre = document.createElement('strong');
    const dominio = document.createElement('small');
    nombre.textContent = suscripcion.nombre;
    const host = suscripcion.dominio_uso;
    const habilitada = asociaciones[host] === suscripcion.id;
    dominio.textContent = suscripcion.estado === 'cancelado' ? 'Cancelada' :
      !host ? 'Sin dominio configurado' : habilitada ? host :
        host + (fueraDeLimite.has(host) ? ' · Fuera del límite' : ' · No disponible');
    fila.append(nombre, dominio);
    return fila;
  }));
  const incompletas = suscripciones.some(suscripcion => suscripcion.estado !== 'cancelado' &&
    asociaciones[suscripcion.dominio_uso] !== suscripcion.id && !fueraDeLimite.has(suscripcion.dominio_uso));
  elemento('#lista-ayuda').textContent = [
    !suscripciones.length && 'Agrega una suscripción desde Ojo al Gasto.',
    incompletas && 'Configura un dominio distinto por suscripción desde la web.',
    fueraDeLimite.size > 0 && `Se incluyen los primeros ${MAX_DOMINIOS} dominios por orden alfabético.`,
  ].filter(Boolean).join(' ');
  mostrarControles();
  mostrarSincronizacion(sincronizacion);
}

async function pedir(tipo, datos = {}) {
  const respuesta = await chrome.runtime.sendMessage({ tipo, ...datos });
  if (!respuesta?.ok) throw new Error(respuesta?.error ?? 'No se pudo completar. Intenta nuevamente.');
  return respuesta;
}

// El intento debe estar registrado antes del clic que abre el permiso nativo.
async function prepararAutorizacion(actual) {
  if (elemento('#configuracion').hidden) return;
  const intentoId = crypto.randomUUID();
  const dominios = Object.keys(asociaciones);
  await pedir('iniciar_autorizacion', { intentoId, dominios, asociaciones });
  if (actual !== generacion) {
    await pedir('cancelar_autorizacion', { intentoId });
    return;
  }
  preparacion = { intentoId, dominios, actual };
  autorizar.disabled = false;
}

async function cargarCuenta(preparar = true) {
  const actual = ++generacion;
  const intentoAnterior = preparacion?.intentoId;
  preparacion = null;
  autorizar.disabled = true;
  listaCargada = false;
  mostrarControles();
  try {
    const sesion = await pedir('estado_sesion');
    if (actual !== generacion) return;
    conectado = sesion.conectado;
    mostrarSesion();
    if (intentoAnterior) await pedir('cancelar_autorizacion', { intentoId: intentoAnterior });
    if (actual !== generacion) return;

    if (conectado) {
      elemento('#lista-ayuda').textContent = 'Cargando suscripciones…';
      const cuenta = await pedir('estado_cuenta');
      if (actual !== generacion) return;
      conectado = cuenta.conectado;
      suscripciones = cuenta.suscripciones ?? [];
      ({ asociaciones, fueraDeLimite } = asociacionesDeCuenta(suscripciones));
      listaCargada = conectado;
      mostrarSesion();
      mostrarCuenta();
    } else {
      suscripciones = [];
      asociaciones = {};
      fueraDeLimite = new Set();
      mostrarCuenta();
      await pedir('preparar_conexion', { urlBase });
      if (actual === generacion) elemento('#ingresar').disabled = false;
    }
    if (actual !== generacion) return;
    elemento('#reintentar').hidden = true;
    if (preparar) await prepararAutorizacion(actual);
    else elemento('#configuracion').hidden = true;
  } catch (error) {
    if (actual !== generacion) return;
    if (conectado && !listaCargada) {
      elemento('#lista-ayuda').textContent = 'No se pudieron cargar las suscripciones. ' + error.message;
    } else {
      estado.textContent = error.message;
    }
    elemento('#reintentar').hidden = false;
  }
}

elemento('#acceso').addEventListener('submit', async evento => {
  evento.preventDefault();
  const ingresar = elemento('#ingresar');
  if (ingresar.disabled) return;
  ingresar.disabled = true;
  try {
    const origen = new URL(urlBase).origin + '/*';
    if (!await chrome.permissions.request({ origins: [origen] })) throw new Error('Concede acceso al servidor para iniciar sesión.');
    await pedir('login', { urlBase, correo: elemento('#correo').value, password: elemento('#password').value });
    elemento('#password').value = '';
    estado.textContent = '';
    await cargarCuenta();
  } catch (error) {
    estado.textContent = error.message;
  } finally {
    ingresar.disabled = false;
  }
});

elemento('#configuracion').addEventListener('submit', async evento => {
  evento.preventDefault();
  if (!preparacion) return;
  const { intentoId, dominios, actual } = preparacion;
  preparacion = null;
  autorizar.disabled = true;
  try {
    const concedido = await chrome.permissions.request({ origins: dominios.map(dominio => 'https://' + dominio + '/*') });
    if (actual !== generacion) {
      await pedir('cancelar_autorizacion', { intentoId });
      return;
    }
    if (!concedido) throw new Error('Permiso denegado. Puedes volver a activar el registro.');
    await pedir('guardar', { intentoId, configuracion: { consentimiento: true } });
    if (actual === generacion) estado.textContent = 'Registro de uso activado.';
  } catch (error) {
    await pedir('cancelar_autorizacion', { intentoId }).catch(() => {});
    if (actual === generacion) {
      estado.textContent = error.message;
      await cargarCuenta();
    }
  }
});

for (const selector of ['#recargar', '#reintentar']) {
  elemento(selector).addEventListener('click', () => {
    estado.textContent = '';
    return cargarCuenta();
  });
}

for (const [tipo, mensaje] of Object.entries({
  pausar: 'Registro en pausa.', reanudar: 'Registro reanudado.', sincronizar: 'Revisa el estado de los envíos.',
  retirar: 'Consentimiento retirado y pendientes descartados.', salir: 'Sesión cerrada.',
})) {
  elemento('#' + tipo).addEventListener('click', async () => {
    const actual = ++generacion;
    const intentoId = preparacion?.intentoId;
    preparacion = null;
    autorizar.disabled = true;
    try {
      const accion = pedir(tipo);
      if (intentoId) void pedir('cancelar_autorizacion', { intentoId }).catch(() => {});
      await accion;
      if (actual === generacion) estado.textContent = mensaje;
    } catch (error) {
      if (actual === generacion) estado.textContent = error.message;
    } finally {
      if (actual === generacion) await cargarCuenta(tipo !== 'retirar');
    }
  });
}

// Una notificación más reciente prevalece sobre el snapshot al abrir el popup.
const mostrar = {
  configuracion: valor => { configuracion = valor; mostrarControles(); },
  observacion: mostrarObservacion,
  medicion: mostrarMinutos,
  sincronizacion: mostrarSincronizacion,
};
const recibidos = new Set();
chrome.storage.onChanged.addListener((cambios, area) => {
  if (area !== 'session') return;
  for (const [clave, mostrarValor] of Object.entries(mostrar)) {
    if (!Object.hasOwn(cambios, clave)) continue;
    recibidos.add(clave);
    mostrarValor(cambios[clave].newValue);
  }
});
void chrome.storage.session.get(Object.keys(mostrar)).then(valores => {
  for (const [clave, mostrarValor] of Object.entries(mostrar)) {
    if (!recibidos.has(clave)) mostrarValor(valores[clave]);
  }
}).catch(() => { estado.textContent = 'No se pudo leer el estado del registro.'; });
void cargarCuenta();

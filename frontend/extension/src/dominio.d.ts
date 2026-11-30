export const MAX_DOMINIOS: number;

export function normalizarDominio(entrada: unknown): string | null;
export function dominioAutorizado(direccion: string, dominios: string[]): string | null;
export function leerAsociaciones(texto: string, dominios: string[]): Record<string, string>;

export function asociacionesDeCuenta(suscripciones: readonly {
  id: string;
  dominio_uso?: string;
  estado?: string;
}[]): { asociaciones: Record<string, string>; fueraDeLimite: Set<string> };

export function mismasAsociaciones(
  asociaciones: Record<string, string> | null | undefined,
  esperadas: Record<string, string>,
): boolean;

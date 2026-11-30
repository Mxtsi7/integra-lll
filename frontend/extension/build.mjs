import { build } from 'esbuild';

const urlApi = process.env.OJOALGASTO_EXTENSION_API ?? 'https://ojoalgasto-forellana.dev.censei.cl/api';

await build({
  entryPoints: { background: 'src/entrada.ts', popup: 'src/popup.js' },
  outdir: 'dist',
  bundle: true,
  format: 'esm',
  platform: 'browser',
  target: 'chrome120',
  define: { __URL_API_EXTENSION__: JSON.stringify(urlApi) },
});

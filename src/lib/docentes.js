export const DOCENTES_SIAP = [
  { codigo: 'KC-2026', nombre: 'Kenet Chungandro' },
  { codigo: 'BO-2026', nombre: 'Bladimir Ortiz' },
  { codigo: 'CG-2026', nombre: 'Carlos Guano' },
  { codigo: 'JO-2026', nombre: 'Jorge Ortega' },
  { codigo: 'MM-2026', nombre: 'Micaela Maleza' },
  { codigo: 'DM-2026', nombre: 'Dora Montenegro' },
  { codigo: 'KV-2026', nombre: 'Kelly Viñamagua' },
  { codigo: 'KS-2026', nombre: 'Kelly Sam' },
  { codigo: 'MV-2026', nombre: 'Mishell Vinueza' },
  { codigo: 'FI-2026', nombre: 'Fernanda Ibañez' },
  { codigo: 'II-2026', nombre: 'Ivonne Iñiguez' },
  { codigo: 'EB-2026', nombre: 'Erly Bastidas' },
];

export function normalizarNombreDocente(texto) {
  return String(texto || '')
    .toLowerCase()
    .normalize('NFD')
    .replace(/[\u0300-\u036f]/g, '')
    .replace(/\b(lic\.?|licenciado|licenciada|docente|prof\.?|profesor|ing\.?|msc\.?)\b/g, '')
    .replace(/\s+/g, ' ')
    .trim();
}

export function validarCredencialDocente(nombreInput, codigoInput) {
  const nombreNorm = normalizarNombreDocente(nombreInput);
  const codigoNorm = String(codigoInput || '').trim().toUpperCase();

  if (!nombreNorm || !codigoNorm) return null;

  return (
    DOCENTES_SIAP.find(
      (d) =>
        d.codigo.toUpperCase() === codigoNorm &&
        normalizarNombreDocente(d.nombre) === nombreNorm
    ) || null
  );
}
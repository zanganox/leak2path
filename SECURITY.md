# Política de Seguridad

## Alcance

Leak2Path procesa observaciones de credenciales (ULP, stealer logs, etc.).  
Este documento cubre el reporte de vulnerabilidades en el código y el manejo responsable de datos sensibles.

## Reportar una vulnerabilidad

**No abras issues públicos** para reportar problemas de seguridad o posibles filtraciones de datos.

Contacta al mantenedor de forma privada a través de GitHub (zanganox).

Incluye:
- Versión de Leak2Path
- Descripción del problema
- Pasos de reproducción usando **únicamente datos sintéticos**
- Impacto potencial

**Prohibido** adjuntar:
- Logs reales de stealer
- Credenciales reales
- Claves HMAC (`password_hmac_key.bin`)
- Reportes generados a partir de datos reales

## Tratamiento de datos sensibles

- Nunca subas corpus reales, evidencias originales ni resultados derivados de evaluaciones.
- Usa siempre el modo `--demo` o datos sintéticos para pruebas y reportes de bugs.
- La clave HMAC se genera localmente en el directorio de salida. **No la versionas**.

Gracias por ayudar a mantener el proyecto seguro.

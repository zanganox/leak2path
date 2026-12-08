# Origen de Leak2Path

Leak2Path nació de una observación simple pero poderosa:

> «Más valioso que encontrar el oro, era conocer la ubicación de la mina.»

Durante investigaciones de Threat Intelligence y operaciones de Red Team autorizadas, Alexander Huamán ([@zanganox](https://github.com/zanganox) · [LinkedIn](https://www.linkedin.com/in/alexanderhj)) se encontró con un volumen creciente de archivos ULP y stealer logs distribuidos principalmente a través de canales de Telegram. 

Estos archivos contienen observaciones de credenciales (URL + identidad + contraseña), pero por sí solos son solo “pepitas”: datos dispersos, ruidosos y difíciles de convertir en inteligencia accionable.

## El problema

- Los datasets son grandes (varios GB).
- El formato es irregular (líneas rotas, encodings distintos, duplicados, alias).
- Una coincidencia de credenciales no es automáticamente una ruta de ataque válida.
- El análisis manual no escala y pierde el rastro de la evidencia.

## La solución

Leak2Path convierte esas observaciones en:

1. **Evidencia estructurada** (con trazabilidad de archivo y línea).
2. **Perfiles de identidad** correlacionados.
3. **Hallazgos deterministas** basados en reglas explícitas.
4. **Hipótesis de Attack Paths** que el analista puede validar de forma independiente.

Todo de forma local, reproducible y sin exponer contraseñas en texto plano en las salidas estructuradas.

## Principios que guiaron el diseño

- **Determinista**: la misma evidencia produce siempre el mismo resultado.
- **Explicable**: cada hallazgo apunta a una regla y una condición escrita.
- **Auditable**: se puede revisar por qué se generó un hallazgo.
- **Local**: no depende de servicios externos para procesar el corpus.
- **Performance**: integración con tgrep para que el análisis de corpus grandes sea viable.

Este repositorio es la materialización de ese proceso: de stealer logs a inteligencia estructurada para operaciones de Red Team autorizadas.
igencia estructurada para operaciones de Red Team autorizadas.

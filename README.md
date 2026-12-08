# Leak2Path

**De Stealer Logs y ULP a inteligencia estructurada de Attack Paths.**

Leak2Path es un pipeline determinista escrito en Python para analizar archivos TXT de observaciones de credenciales (ULP, stealer logs, combolists, etc.), correlacionar identidades con servicios y generar hallazgos e hipótesis de rutas de ataque basados en evidencia.

No valida credenciales, no confirma accesos ni autoriza ninguna acción ofensiva. Solo organiza observaciones en evidencia estructurada, correlaciones y hipótesis que requieren validación independiente.

**Versión:** 5.4.1  
**Lenguaje:** Python 3.10+ (solo librería estándar)

---

## Características principales

- Parsing flexible de formatos de credenciales
- Normalización de identidades, dominios y servicios
- Correlación de identidades corporativas
- Clasificación determinista mediante reglas explícitas
- Huellas HMAC de contraseñas (nunca se expone texto plano en salidas estructuradas)
- Generación de `report.html` navegable (español o inglés)
- Modo demo con corpus sintético integrado
- Motores de búsqueda: Python nativo o `tgrep` opcional (recomendado para corpus grandes)

---

## Qué NO hace Leak2Path

- No prueba la validez de las credenciales
- No confirma que una cuenta esté activa o comprometida
- No autoriza acceso a sistemas
- Las hipótesis de attack paths requieren validación manual independiente

---

## Requisitos

- Python 3.10 o superior
- (Opcional) [tgrep](https://github.com/microsoft/tgrep) de Microsoft para búsquedas más rápidas en corpus grandes

---

## Instalación y verificación

```bash
git clone https://github.com/zanganox/leak2path.git
cd leak2path
python -m py_compile leak2path.py rules.py dashboard.py
python leak2path.py --help
```

---

## Inicio rápido

### Demo sintética (recomendada)

```bash
python leak2path.py --demo --output-dir demo-output
```

Abre `demo-output/report.html` en un navegador.

### Análisis de un corpus real (autorizado)

```bash
python leak2path.py --leak2path ejemplo.com \
  --input-dir /ruta/al/corpus \
  --output-dir /ruta/salida \
  --language es
```

---

## Uso responsable

Este proyecto está destinado exclusivamente a:

- Investigación de Threat Intelligence autorizada
- Evaluaciones de seguridad defensivas con permiso explícito
- Análisis de datos que el operador tenga derecho legal a procesar

**Nunca** subas a este repositorio (ni a ningún sitio público) corpus reales, evidencias originales, reportes generados a partir de datos sensibles ni claves HMAC.

---

## Estructura del repositorio

```text
leak2path/
├── leak2path.py      # Pipeline principal
├── rules.py          # Catálogo de reglas
├── dashboard.py      # Generación de reportes HTML
├── README.md
├── LICENSE
├── SECURITY.md
└── .gitignore
```

---

## Licencia

MIT License. Ver archivo `LICENSE`.

---

## Seguridad

Consulta `SECURITY.md` para el proceso de reporte de vulnerabilidades y manejo de datos sensibles.

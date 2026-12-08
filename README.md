# Leak2Path

<img src="leak2path-logo-small.jpg" width="120" alt="Leak2Path logo">

**De Stealer Logs y ULP a inteligencia estructurada de Attack Paths.**

Leak2Path es un pipeline determinista escrito en Python para analizar archivos TXT de observaciones de credenciales (ULP, stealer logs, combolists, etc.), correlacionar identidades con servicios y generar hallazgos e hipótesis de rutas de ataque basados en evidencia.

**Diferencial clave:** integración nativa con [tgrep](https://github.com/microsoft/tgrep) (motor de búsqueda por trigramas de Microsoft). Soporta tanto el modo indexado como el modo full-text nativo (`tgrep-text`), que en pruebas reales sobre corpus de varios GB resultó significativamente más rápido.

No valida credenciales, no confirma accesos ni autoriza ninguna acción ofensiva. Solo organiza observaciones en evidencia estructurada, correlaciones y hipótesis que requieren validación independiente.

---

## Origen

Leak2Path nació de la necesidad de convertir observaciones dispersas de stealer logs y ULP en inteligencia estructurada y reproducible para operaciones de Red Team autorizadas.  
Más detalles en [ORIGIN.md](ORIGIN.md).

---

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
- **Motor tgrep** (indexado o full-text) para corpus grandes — ver [TGREP.md](TGREP.md)

---

## Qué NO hace Leak2Path

- No prueba la validez de las credenciales
- No confirma que una cuenta esté activa o comprometida
- No autoriza acceso a sistemas
- Las hipótesis de attack paths requieren validación manual independiente

---

## Requisitos

- Python 3.10 o superior
- **Recomendado para datasets grandes:** [tgrep](https://github.com/microsoft/tgrep) (ver [TGREP.md](TGREP.md))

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

### Demo sintética

```bash
python leak2path.py --demo --output-dir demo-output
```

### Análisis de un corpus real (autorizado)

```bash
python leak2path.py --leak2path ejemplo.com \
  --input-dir /ruta/al/corpus \
  --output-dir /ruta/salida \
  --language es \
  --search-engine auto
```

Para máximo rendimiento consulta [TGREP.md](TGREP.md).

---

## Uso responsable

Este proyecto está destinado exclusivamente a investigación de Threat Intelligence autorizada y evaluaciones de seguridad defensivas con permiso explícito.

**Nunca** subas a este repositorio corpus reales, evidencias originales, reportes generados a partir de datos sensibles ni claves HMAC.

---

## Estructura del repositorio

```text
leak2path/
├── leak2path.py
├── rules.py
├── dashboard.py
├── README.md
├── TGREP.md
├── LICENSE
├── SECURITY.md
├── .gitignore
├── leak2path-logo.jpg          # versión grande
└── leak2path-logo-small.jpg    # versión para README
```

---

## Presentación

La presentación original de la charla **Black Alpaca II 2026** está disponible en el repositorio de presentaciones:

- [Black Alpaca 2026 – Leak2Path](https://github.com/zanganox/presentations)

## Autor

**Alexander Huamán** ([@zanganox](https://github.com/zanganox) · [LinkedIn](https://www.linkedin.com/in/alexanderhj))  
Especialista Senior en ciberseguridad ofensiva.  
Leak2Path es un proyecto de investigación independiente desarrollado en paralelo a su trabajo profesional.

## Licencia

MIT License. Ver archivo `LICENSE`.

---

## Seguridad

Consulta `SECURITY.md`.

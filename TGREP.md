# Usando tgrep con Leak2Path

**tgrep** (Microsoft) es el motor de búsqueda basado en índices de trigramas que convierte a Leak2Path en una herramienta viable para corpus de gran volumen. Sin él, el motor nativo de Python funciona, pero es significativamente más lento cuando el dataset supera varios cientos de megabytes o millones de líneas.

## ¿Por qué tgrep?

- Índice de trigramas → solo examina archivos candidatos.
- Arquitectura cliente/servidor opcional.
- Hasta decenas de veces más rápido que un grep tradicional en corpus grandes.
- Ideal para stealer logs y ULP de varios GB.

## Instalación

### Opción recomendada: binarios precompilados

Descarga la última release desde:

https://github.com/microsoft/tgrep/releases

Elige el archivo según tu sistema:

| Sistema              | Archivo aproximado                          |
|----------------------|---------------------------------------------|
| Windows x64          | `tgrep-*-x86_64-pc-windows-msvc.zip`       |
| Linux x86_64         | `tgrep-*-x86_64-unknown-linux-musl.tar.gz` |
| macOS Apple Silicon  | `tgrep-*-aarch64-apple-darwin.tar.gz`      |
| macOS Intel          | `tgrep-*-x86_64-apple-darwin.tar.gz`       |

Descomprime y coloca el ejecutable `tgrep` en tu `PATH`.

### macOS / Linux con Homebrew

```bash
brew install tgrep
```

### Compilar desde código fuente (requiere Rust)

```bash
# Instala Rust si no lo tienes: https://rustup.rs
git clone https://github.com/microsoft/tgrep.git
cd tgrep
cargo install --path tgrep-cli --locked
```

El binario quedará en `~/.cargo/bin/tgrep` (asegúrate de que esté en el PATH).

## Uso con Leak2Path

### 1. Indexar el corpus (recomendado para datasets grandes)

```bash
tgrep index /ruta/al/corpus --index-path /ruta/al/indice
```

### 2. Ejecutar Leak2Path usando el índice

```bash
python leak2path.py --leak2path dominio.com \
  --input-dir /ruta/al/corpus \
  --output-dir /ruta/salida \
  --search-engine tgrep \
  --index-path /ruta/al/indice \
  --tgrep-path tgrep
```

### 3. Modo automático (recomendado)

```bash
python leak2path.py --leak2path dominio.com \
  --input-dir /ruta/al/corpus \
  --search-engine auto
```

Leak2Path detectará automáticamente `tgrep` si está en el PATH y usará el índice si existe.

## Notas importantes

- El índice se guarda por defecto en `.tgrep-index/` (ya está en el `.gitignore`).
- No subas índices ni corpus al repositorio.
- Para corpus pequeños (< 100 MB) el motor Python nativo es suficiente y no requiere tgrep.
- Puedes verificar que tgrep funciona con:
  ```bash
  tgrep --version
  tgrep index . --index-path /tmp/test-index
  ```

## Enlaces

- Repositorio oficial: https://github.com/microsoft/tgrep
- Documentación: https://github.com/microsoft/tgrep#readme

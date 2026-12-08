# Usando tgrep con Leak2Path

**tgrep** (Microsoft) es el motor de búsqueda basado en índices de trigramas que convierte a Leak2Path en una herramienta viable para corpus de gran volumen.

Leak2Path soporta **dos modos** de tgrep:

| Modo              | Flag / engine     | Descripción                                      | Cuándo usarlo                     |
|-------------------|-------------------|--------------------------------------------------|-----------------------------------|
| Indexado          | `tgrep`           | Usa un índice de trigramas preconstruido         | Consultas repetidas sobre el mismo corpus |
| Full-text nativo  | `tgrep-text`      | Búsqueda nativa de tgrep **sin índice**          | Una sola pasada o cuando el índice no es práctico |

En pruebas reales sobre corpus de varios GB, el modo **`tgrep-text` (sin índice)** resultó significativamente más rápido que el modo indexado y que el motor Python puro.

## Instalación de tgrep

### Binarios precompilados (recomendado)

https://github.com/microsoft/tgrep/releases

| Sistema              | Archivo aproximado                          |
|----------------------|---------------------------------------------|
| Windows x64          | `tgrep-*-x86_64-pc-windows-msvc.zip`       |
| Linux x86_64         | `tgrep-*-x86_64-unknown-linux-musl.tar.gz` |
| macOS Apple Silicon  | `tgrep-*-aarch64-apple-darwin.tar.gz`      |
| macOS Intel          | `tgrep-*-x86_64-apple-darwin.tar.gz`       |

### Homebrew (macOS / Linux)

```bash
brew install tgrep
```

### Compilar desde código fuente (requiere Rust)

```bash
git clone https://github.com/microsoft/tgrep.git
cd tgrep
cargo install --path tgrep-cli --locked
```

## Ejemplos de uso

### 1. Búsqueda simple con motor Python (baseline)

```bash
python leak2path.py --simple-search "intercorp.com.pe" \
  --input-dir "/ruta/al/corpus"
```

### 2. Búsqueda simple con tgrep nativo sin índice (recomendado para comparar velocidad)

```bash
python leak2path.py --simple-search "intercorp.com.pe" \
  --simple-engine tgrep-text \
  --input-dir "/ruta/al/corpus"
```

### 3. Pipeline completo con modo automático

```bash
python leak2path.py --leak2path dominio.com \
  --input-dir /ruta/al/corpus \
  --output-dir /ruta/salida \
  --search-engine auto
```

Leak2Path detectará `tgrep` si está en el PATH.

### 4. Forzar modo full-text de tgrep en el pipeline

```bash
python leak2path.py --leak2path dominio.com \
  --input-dir /ruta/al/corpus \
  --search-engine tgrep-text
```

### 5. Modo indexado (cuando se reutilizará el índice)

```bash
# Primero crear el índice (opcional)
tgrep index /ruta/al/corpus --index-path /ruta/al/indice

# Luego ejecutar
python leak2path.py --leak2path dominio.com \
  --input-dir /ruta/al/corpus \
  --search-engine tgrep \
  --index-path /ruta/al/indice
```

## Notas importantes

- El índice se guarda por defecto en `.tgrep-index/` (ya está en el `.gitignore`).
- No subas índices ni corpus al repositorio.
- Para corpus pequeños el motor Python nativo es suficiente.
- Puedes verificar tgrep con:
  ```bash
  tgrep --version
  ```

## Enlaces

- Repositorio oficial: https://github.com/microsoft/tgrep
- Documentación: https://github.com/microsoft/tgrep#readme

# 📋 Resumen de Archivos Ignore

## 🔒 .gitignore
**Propósito**: Excluir archivos del control de versiones Git

### ✅ Incluye en Git (lo que SÍ se versiona):
```
src/                    # Código fuente de la aplicación
main.py                 # Punto de entrada
requirements.txt        # Dependencias Python
docker-compose.yml      # Configuración Docker
Dockerfile             # Imagen Docker
.dockerignore          # Configuración Docker
env.example            # Plantilla de configuración
README_*.md            # Documentación
RESOURCES/.gitkeep     # Mantiene directorio RESOURCES
```

### ❌ Excluye de Git (lo que NO se versiona):
```
# Datos sensibles/locales
.env                   # Configuración local con API keys
chroma_db/            # Base de datos vectorial (se regenera)
*.pdf                 # Archivos PDF (pueden ser grandes)

# Archivos de desarrollo
__pycache__/          # Cache de Python
venv/                 # Entorno virtual
.vscode/              # Configuración IDE
.idea/                # Configuración IDE

# Archivos temporales
*.log                 # Logs
tmp/                  # Archivos temporales
.cache/               # Cache general
```

## 🐳 .dockerignore
**Propósito**: Excluir archivos de la imagen Docker (optimizar build)

### ✅ Incluye en imagen Docker:
```
src/                   # Código fuente (ESENCIAL)
main.py               # Punto de entrada (ESENCIAL)
requirements.txt      # Dependencias (ESENCIAL)
RESOURCES/            # Directorio PDFs (se monta como volumen)
```

### ❌ Excluye de imagen Docker:
```
# Archivos innecesarios en contenedor
.git/                 # Historia Git
*.md                  # Documentación
venv/                 # Entorno virtual local
__pycache__/          # Cache Python
.env.local            # Configuraciones locales específicas
chroma_db/            # DB local (usamos servidor separado)

# Archivos de desarrollo
.vscode/              # IDE
.idea/                # IDE
tests/                # Tests (si los hubiera)
```

## 🎯 Diferencias Clave

| Archivo | .gitignore | .dockerignore |
|---------|------------|---------------|
| `src/` | ✅ Incluye | ✅ Incluye |
| `main.py` | ✅ Incluye | ✅ Incluye |
| `requirements.txt` | ✅ Incluye | ✅ Incluye |
| `.env` | ❌ Excluye | ✅ Incluye* |
| `chroma_db/` | ❌ Excluye | ❌ Excluye |
| `*.pdf` | ❌ Excluye | ✅ Incluye |
| `README_*.md` | ✅ Incluye | ❌ Excluye |
| `venv/` | ❌ Excluye | ❌ Excluye |

*Se monta como volumen, no se copia en la imagen

## ✨ Beneficios de esta Configuración

### Para .gitignore:
- 🔐 **Seguridad**: No expone API keys ni configuraciones sensibles
- 📦 **Tamaño**: Evita archivos grandes (PDFs, base de datos)
- 🧹 **Limpieza**: Excluye archivos generados automáticamente

### Para .dockerignore:
- ⚡ **Velocidad**: Build más rápido al excluir archivos innecesarios
- 📉 **Tamaño**: Imagen Docker más pequeña
- 🎯 **Foco**: Solo incluye lo esencial para ejecutar la aplicación

## 🔍 Verificación

### Comprobar .gitignore:
```bash
# Si es repositorio Git
git status --ignored

# Verificar que .env no aparece en git status
git status
```

### Comprobar .dockerignore:
```bash
# Ver contenido que se envía al contexto Docker
docker build -t test-image . --progress=plain

# Verificar tamaño de imagen
docker images test-image
```

## 🚨 Archivos Críticos

**NUNCA ignorar estos archivos:**
- `src/` - Código fuente
- `main.py` - Punto de entrada  
- `requirements.txt` - Dependencias
- `Dockerfile` - Configuración imagen
- `docker-compose.yml` - Orquestación

**SIEMPRE ignorar estos archivos:**
- `.env` - Claves API (Git)
- `__pycache__/` - Cache Python
- `venv/` - Entorno virtual local

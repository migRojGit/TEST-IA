# 🐳 Guía de Docker para la Aplicación RAG

## 📋 Requisitos Previos

- Docker instalado (versión 20.10 o superior)
- Docker Compose instalado (versión 2.0 o superior)
- Archivo `.env` configurado con tu `OPENAI_API_KEY`

## 🚀 Configuración Inicial

### 1. Configurar Variables de Entorno

Copia el archivo de ejemplo y configura tus variables:

```bash
# Copiar archivo de ejemplo
cp env.example .env

# Editar y agregar tu OPENAI_API_KEY
nano .env
```

**Variable requerida mínima:**
```bash
OPENAI_API_KEY=tu_clave_openai_aqui
```

### 2. Verificar Estructura de Archivos

Asegúrate de tener la siguiente estructura:

```
Ejercicio-n/
├── Dockerfile
├── docker-compose.yml
├── .dockerignore
├── .env                    # ← Tu archivo de configuración
├── env.example             # ← Archivo de ejemplo
├── main.py
├── requirements.txt
├── src/
│   └── ...
├── RESOURCES/
│   └── *.pdf              # ← Tus archivos PDF
└── chroma_db/             # ← Se creará automáticamente
```

## 🏗️ Construcción y Ejecución

### Opción 1: Docker Compose (Recomendado)

```bash
# Construir y ejecutar todos los servicios en modo interactivo
docker-compose up --build

# Ejecutar en segundo plano
docker-compose up -d --build

# Ver logs en tiempo real de la aplicación
docker-compose logs -f rag-app

# Ver logs del servidor Chroma
docker-compose logs -f chroma-server

# Ver logs de todos los servicios
docker-compose logs -f

# Detener todos los servicios
docker-compose down
```

### Servicios incluidos:
- **rag-app**: Aplicación principal de RAG
- **chroma-server**: Base de datos vectorial Chroma

### Opción 2: Docker Manual

```bash
# Construir imagen
docker build -t rag-langchain-app .

# Ejecutar contenedor
docker run -it --rm \
  --name rag-app \
  -v $(pwd)/RESOURCES:/app/RESOURCES:ro \
  -v $(pwd)/chroma_db:/app/chroma_db \
  -v $(pwd)/.env:/app/.env:ro \
  -e OPENAI_API_KEY=${OPENAI_API_KEY} \
  rag-langchain-app
```

## 📁 Volúmenes y Persistencia

### Volúmenes Montados

1. **`./RESOURCES:/app/RESOURCES:ro`** (Solo lectura)
   - Tus archivos PDF son accesibles dentro del contenedor
   - Cambios en RESOURCES/ se reflejan inmediatamente

2. **`chroma_data:/chroma/chroma`** (Docker Volume)
   - Base de datos vectorial Chroma persiste entre reinicios
   - Los embeddings no se pierden al reiniciar los contenedores

3. **`./.env:/app/.env:ro`** (Solo lectura)
   - Variables de entorno cargadas desde tu archivo local

### Persistencia de Datos

- ✅ **Base de datos Chroma**: Persiste en volumen Docker `chroma_data`
- ✅ **Archivos PDF**: Accesibles desde `./RESOURCES/`
- ✅ **Configuración**: Cargada desde `./.env`
- ✅ **Servidor Chroma**: Ejecutándose en contenedor separado en puerto 8000

## 🔧 Comandos Útiles

### Gestión de Contenedores

```bash
# Ver contenedores en ejecución
docker-compose ps

# Acceder al contenedor en ejecución
docker-compose exec rag-app bash

# Reiniciar solo el servicio de la app
docker-compose restart rag-app

# Ver uso de recursos
docker stats rag_langchain_app
```

### Gestión de Imágenes

```bash
# Reconstruir sin cache
docker-compose build --no-cache

# Limpiar imágenes no utilizadas
docker image prune

# Ver tamaño de la imagen
docker images rag-langchain-app
```

### Logs y Debugging

```bash
# Ver logs completos
docker-compose logs rag-app

# Seguir logs en tiempo real
docker-compose logs -f --tail=100 rag-app

# Verificar variables de entorno dentro del contenedor
docker-compose exec rag-app env | grep OPENAI
```

## 🛠️ Desarrollo con Docker

### Desarrollo con Hot Reload

Para desarrollo, puedes montar el código fuente:

```bash
# Agregar en docker-compose.yml (desarrollo solamente)
volumes:
  - ./src:/app/src
  - ./main.py:/app/main.py
```

### Debugging

```bash
# Ejecutar con shell interactivo
docker-compose run --rm rag-app bash

# Verificar instalación de dependencias
docker-compose exec rag-app pip list

# Verificar archivos PDF detectados
docker-compose exec rag-app ls -la /app/RESOURCES/
```

## 🚨 Solución de Problemas

### Error: No se encuentra OPENAI_API_KEY

```bash
# Verificar que el archivo .env existe
ls -la .env

# Verificar contenido del archivo .env
cat .env

# Verificar que la variable se carga en el contenedor
docker-compose exec rag-app env | grep OPENAI
```

### Error: No se encuentran archivos PDF

```bash
# Verificar archivos en el host
ls -la RESOURCES/

# Verificar archivos en el contenedor
docker-compose exec rag-app ls -la /app/RESOURCES/

# Verificar permisos
docker-compose exec rag-app ls -la /app/
```

### Error: Problemas de permisos

```bash
# Verificar ownership
docker-compose exec rag-app whoami
docker-compose exec rag-app id

# Verificar permisos de chroma_db
ls -la chroma_db/
```

### Error: Contenedor se cierra inmediatamente

```bash
# Ver logs para identificar el error
docker-compose logs rag-app

# Ejecutar en modo debug
docker-compose run --rm rag-app python main.py
```

## 📊 Monitoreo

### Verificar Estado de la Aplicación

```bash
# Verificar que el vectorstore se inicializa
docker-compose logs rag-app | grep "Vectorstore"

# Verificar carga de documentos
docker-compose logs rag-app | grep "documentos"

# Verificar configuración del agente
docker-compose logs rag-app | grep "configurado"
```

## 🔒 Seguridad

### Buenas Prácticas Implementadas

- ✅ Usuario no-root dentro del contenedor
- ✅ Variables de entorno para secretos
- ✅ Archivos sensibles no incluidos en la imagen
- ✅ Volúmenes de solo lectura donde corresponde

### Recomendaciones Adicionales

```bash
# No incluir .env en control de versiones
echo ".env" >> .gitignore

# Usar secrets en producción (Docker Swarm/Kubernetes)
# En lugar de variables de entorno planas
```

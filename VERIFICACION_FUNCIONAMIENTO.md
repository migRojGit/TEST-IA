# 🔍 Guía de Verificación - ¿Cómo saber que está funcionando?

## 🚀 Verificación Paso a Paso

### 1️⃣ **Verificación de Pre-requisitos**

```bash
# Verificar Docker instalado
docker --version
docker-compose --version

# Verificar archivo .env existe y tiene OPENAI_API_KEY
type .env
# Debe mostrar: OPENAI_API_KEY=tu_clave_aqui

# Verificar PDFs en RESOURCES
dir RESOURCES\*.pdf
# Debe mostrar al menos un archivo PDF
```

### 2️⃣ **Verificación de Construcción**

```bash
# Construir servicios (debe completarse sin errores)
docker-compose build

# Verificar imágenes creadas
docker images
# Debe mostrar: ejercicio-n_rag-app y chromadb/chroma
```

### 3️⃣ **Verificación de Servicios**

```bash
# Levantar servicios
docker-compose up -d

# Verificar estado de contenedores
docker-compose ps
```

**Salida esperada:**
```
Name                   Command               State           Ports
--------------------------------------------------------------------------
chroma_server          /docker-entrypoint.sh            Up      0.0.0.0:8000->8000/tcp
rag_langchain_app      python main.py                   Up
```

### 4️⃣ **Verificación de Logs**

```bash
# Ver logs de Chroma server
docker-compose logs chroma-server
```

**✅ Buscar estas líneas:**
```
[INFO] Starting Chroma server on host 0.0.0.0 port 8000
[INFO] Server started successfully
```

```bash
# Ver logs de la aplicación
docker-compose logs rag-app
```

**✅ Buscar estas líneas:**
```
¡Aplicación RAG con LangGraph iniciada correctamente!
Conectando a Chroma server en chroma-server:8000
✅ Conexión exitosa con Chroma server
Cargando PDF: RESOURCES/tu_archivo.pdf
Procesando archivo: RESOURCES/tu_archivo.pdf
Documentos cargados y fragmentados: X
✅ Vectorstore inicializado con éxito
✅ Agente RAG configurado
```

## 🧪 Pruebas Funcionales

### **Prueba 1: Conectividad de Chroma**

```bash
# Probar endpoint de Chroma directamente
curl http://localhost:8000/api/v1/heartbeat
```

**✅ Respuesta esperada:** `OK` o JSON con estado healthy

### **Prueba 2: Interacción con la Aplicación**

```bash
# Ejecutar aplicación en modo interactivo
docker-compose up rag-app
```

**✅ Secuencia esperada:**
1. Mensajes de inicialización ✅
2. Menú de opciones ✅
3. Seleccionar opción "1" (interactivo) ✅
4. Prompt: `🔎 Tu pregunta:` ✅

### **Prueba 3: Consulta de Prueba**

En el prompt interactivo, escribir:
```
¿qué es una oración simple?
```

**✅ Respuesta esperada:**
- Aparecen mensajes de procesamiento
- Se muestra búsqueda en documentos
- Respuesta coherente basada en el PDF cargado
- Incluye referencias [Fuente: ...]

## 🔧 Comandos de Diagnóstico

### **Verificar Recursos del Sistema**

```bash
# Ver uso de memoria y CPU
docker stats

# Ver espacio en disco
docker system df

# Ver volúmenes de Docker
docker volume ls
```

### **Verificar Conectividad Interna**

```bash
# Acceder al contenedor de la aplicación
docker-compose exec rag-app bash

# Dentro del contenedor, verificar conexión a Chroma
curl http://chroma-server:8000/api/v1/heartbeat

# Verificar archivos PDF
ls -la /app/RESOURCES/

# Verificar variables de entorno
env | grep -E "(OPENAI|CHROMA)"
```

### **Verificar Base de Datos Chroma**

```bash
# Acceder al contenedor de Chroma
docker-compose exec chroma-server bash

# Ver logs internos de Chroma
cat /var/log/chroma.log
```

## 🚨 Señales de Problemas

### ❌ **Problemas Comunes y Soluciones**

#### 1. **Error: OPENAI_API_KEY no encontrada**
```bash
# Verificar archivo .env
cat .env | grep OPENAI_API_KEY

# Si no existe, crear desde plantilla
copy env.example .env
# Editar .env y agregar tu clave
```

#### 2. **Error: No se encuentran PDFs**
```bash
# Verificar directorio RESOURCES
dir RESOURCES\

# Si está vacío, agregar un PDF
copy "tu_archivo.pdf" RESOURCES\
```

#### 3. **Error: Chroma server no responde**
```bash
# Verificar logs de Chroma
docker-compose logs chroma-server | tail -20

# Reiniciar solo Chroma
docker-compose restart chroma-server

# Verificar puerto no está ocupado
netstat -an | findstr :8000
```

#### 4. **Error: Build falla**
```bash
# Limpiar cache de Docker
docker system prune -f

# Reconstruir sin cache
docker-compose build --no-cache
```

## ✅ Checklist de Funcionamiento Completo

Marca cada ítem cuando funcione:

- [ ] **Docker**: `docker --version` funciona
- [ ] **Archivo .env**: Existe y tiene `OPENAI_API_KEY`
- [ ] **PDFs**: Al menos un PDF en `RESOURCES/`
- [ ] **Build**: `docker-compose build` sin errores
- [ ] **Chroma server**: Puerto 8000 responde
- [ ] **Aplicación**: Inicia sin errores
- [ ] **Conexión**: App se conecta a Chroma
- [ ] **Vectorstore**: PDFs se procesan correctamente
- [ ] **Agente**: Se configura exitosamente
- [ ] **Interfaz**: Menú interactivo aparece
- [ ] **Consultas**: Responde preguntas coherentemente

## 🎯 Prueba de Aceptación Final

**Ejecuta esta secuencia completa:**

1. `docker-compose up --build` ✅
2. Esperar mensajes de inicialización ✅
3. Seleccionar opción "1" ✅
4. Escribir: "¿qué es una oración simple?" ✅
5. Recibir respuesta coherente con referencias ✅
6. Escribir: "salir" ✅
7. Aplicación termina correctamente ✅

**Si todos los pasos funcionan = ¡TODO ESTÁ PERFECTO! 🎉**

## 📊 Métricas de Rendimiento

### **Tiempos Esperados:**
- **Inicio de Chroma**: 10-30 segundos
- **Inicio de aplicación**: 5-15 segundos
- **Procesamiento PDF**: 30-120 segundos (según tamaño)
- **Primera consulta**: 5-15 segundos
- **Consultas posteriores**: 2-8 segundos

### **Uso de Recursos:**
- **RAM**: 2-4 GB total
- **CPU**: Picos durante procesamiento inicial
- **Disco**: Volumen chroma_data crecerá según PDFs

Si algún paso falla, consulta los logs específicos y las soluciones propuestas arriba.

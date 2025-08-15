# ⚡ Comandos Rápidos de Verificación

## 🚀 Verificación Automática (Recomendado)

```bash
# Ejecutar script de verificación completa
verificar.bat
```

Este script verifica automáticamente:
- ✅ Docker instalado
- ✅ Archivo .env configurado
- ✅ PDFs en RESOURCES/
- ✅ Servicios funcionando
- ✅ Conectividad de Chroma
- ✅ Estado general del sistema

## 🔧 Comandos Manuales Específicos

### **Estado General**
```bash
# Ver estado de todos los contenedores
docker-compose ps

# Ver uso de recursos en tiempo real
docker stats

# Ver logs de todos los servicios
docker-compose logs -f
```

### **Verificar Chroma Server**
```bash
# Verificar que Chroma responde (requiere curl)
curl http://localhost:8000/api/v1/heartbeat

# Ver logs específicos de Chroma
docker-compose logs -f chroma-server

# Estado del contenedor Chroma
docker inspect chroma_server
```

### **Verificar Aplicación RAG**
```bash
# Ver logs de la aplicación
docker-compose logs -f rag-app

# Acceder al contenedor de la aplicación
docker-compose exec rag-app bash

# Verificar archivos PDF dentro del contenedor
docker-compose exec rag-app ls -la /app/RESOURCES/

# Verificar variables de entorno
docker-compose exec rag-app env | grep -E "(OPENAI|CHROMA)"
```

### **Solución de Problemas**
```bash
# Reiniciar todos los servicios
docker-compose restart

# Reiniciar solo la aplicación
docker-compose restart rag-app

# Reiniciar solo Chroma
docker-compose restart chroma-server

# Reconstruir e iniciar
docker-compose down
docker-compose up --build

# Limpiar y empezar de nuevo
docker-compose down -v
docker system prune -f
docker-compose up --build
```

## 🎯 Prueba Rápida de Funcionamiento

### **Opción 1: Verificación Automática**
```bash
verificar.bat
```

### **Opción 2: Verificación Manual**
```bash
# 1. Verificar pre-requisitos
docker --version
type .env
dir RESOURCES\*.pdf

# 2. Iniciar servicios
docker-compose up -d

# 3. Verificar estado
docker-compose ps

# 4. Probar conectividad
curl http://localhost:8000/api/v1/heartbeat

# 5. Ver logs de inicialización
docker-compose logs rag-app | tail -20
```

## 🔍 Señales de Éxito

### **En los logs de Chroma:**
```
✅ "Starting Chroma server on host 0.0.0.0 port 8000"
✅ "Server started successfully"
```

### **En los logs de la aplicación:**
```
✅ "¡Aplicación RAG con LangGraph iniciada correctamente!"
✅ "Conectando a Chroma server en chroma-server:8000"
✅ "✅ Conexión exitosa con Chroma server"
✅ "Procesando archivo: RESOURCES/tu_archivo.pdf"
✅ "Documentos cargados y fragmentados: X"
✅ "✅ Vectorstore inicializado con éxito"
✅ "✅ Agente RAG configurado"
```

### **En curl de Chroma:**
```bash
curl http://localhost:8000/api/v1/heartbeat
# Respuesta: OK o {"status": "healthy"}
```

## 🚨 Señales de Problemas

### **Errores Comunes:**
```
❌ "OPENAI_API_KEY not found"
❌ "No se encontraron archivos PDF"
❌ "Error conectando a Chroma server"
❌ "Connection refused"
❌ "Container exited with code 1"
```

### **Soluciones Rápidas:**
```bash
# Error de API key
echo "OPENAI_API_KEY=tu_clave_real" > .env

# Error de PDFs
copy "archivo.pdf" RESOURCES\

# Error de conexión Chroma
docker-compose restart chroma-server
timeout /t 10 /nobreak
docker-compose restart rag-app

# Error general
docker-compose down
docker-compose up --build
```

## 📱 Uso Interactivo

Una vez verificado que todo funciona:

```bash
# Modo interactivo
docker-compose up rag-app

# En el menú, seleccionar: 1
# Escribir preguntas como:
# "¿qué es una oración simple?"
# "explícame los tipos de verbos"
# "salir" para terminar
```

## 🎉 Test de Aceptación Final

```bash
# Ejecutar este comando y seguir las instrucciones
docker-compose up --build

# Resultado esperado:
# 1. Servicios inician sin errores ✅
# 2. Aparece menú de opciones ✅  
# 3. Seleccionar "1" funciona ✅
# 4. Responde preguntas coherentemente ✅
# 5. Incluye referencias del PDF ✅
```

**Si todo lo anterior funciona = ¡SISTEMA COMPLETAMENTE OPERATIVO! 🚀**

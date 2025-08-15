# 🤖 Aplicación RAG con LangChain y Chroma

Sistema de Retrieval-Augmented Generation (RAG) que permite hacer preguntas sobre documentos PDF utilizando LangChain, Chroma y OpenAI.

## 📋 Descripción

Esta aplicación permite:
- ✅ Procesar documentos PDF automáticamente
- ✅ Crear embeddings con modelos de Hugging Face
- ✅ Almacenar vectores en base de datos Chroma
- ✅ Hacer preguntas interactivas sobre el contenido
- ✅ Obtener respuestas contextualizadas con referencias

## 🚀 Inicio Rápido

### 1. **Configurar Variables de Entorno**

```bash
# Copiar plantilla de configuración
copy env.example .env

# Editar .env y agregar tu clave de OpenAI
notepad .env
```

**Configuración mínima requerida en `.env`:**
```env
OPENAI_API_KEY=tu_clave_openai_aqui
```

### 2. **Agregar Documentos PDF**

```bash
# Colocar archivos PDF en el directorio RESOURCES
copy "tu_documento.pdf" RESOURCES\
```

### 3. **Ejecutar con Docker**

```bash
# Iniciar todos los servicios
docker-compose up -d

# Conectar a la aplicación interactiva
docker-compose exec rag-app python main.py
```

## 🎮 Uso de la Aplicación

### **Paso 1: Iniciar Servicios**
```bash
docker-compose up -d
```

### **Paso 2: Conectar a la Aplicación**
```bash
# ⚠️ IMPORTANTE: Usar terminal, NO Docker Desktop
docker-compose exec rag-app python main.py
```

### **Paso 3: Seleccionar Modo**
```
============================================================
OPCIONES DISPONIBLES
============================================================
1. Modo interactivo - Hacer preguntas por consola
2. Demostración - Ejecutar pregunta de ejemplo
============================================================

Selecciona una opción (1/2) o 'salir' para terminar: 1
```

### **Paso 4: Hacer Preguntas**
```
🔎 Tu pregunta: ¿Qué es una oración simple?

[Procesando...]

🤖 RESPUESTA:
Una oración simple es aquella que contiene un solo predicado...
[85.2% similitud] [Fuente: RESOURCES/documento.pdf]
```

### **Comandos Especiales:**
- `ayuda` - Mostrar comandos disponibles
- `demo` - Ejecutar pregunta de demostración  
- `salir` - Terminar sesión

## 🔧 Comandos Útiles

### **Gestión de Servicios**
```bash
# Ver estado de contenedores
docker-compose ps

# Ver logs en tiempo real
docker-compose logs -f

# Reiniciar servicios
docker-compose restart

# Detener servicios
docker-compose down
```

### **Verificación del Sistema**
```bash
# Script de verificación automática
verificar.bat

# Verificar conectividad de Chroma
curl http://localhost:8000/api/v1/heartbeat

# Ver logs específicos
docker-compose logs rag-app
docker-compose logs chroma-server
```

### **Solución de Problemas**
```bash
# Reconstruir servicios
docker-compose down
docker-compose up --build

# Limpiar y empezar de nuevo
docker-compose down -v
docker system prune -f
docker-compose up --build
```

## ⚠️ Problemas Comunes y Soluciones

### **1. "No puedo escribir en Docker Desktop"**
❌ **Problema**: Intentar interactuar desde los logs de Docker Desktop
✅ **Solución**: Usar terminal con `docker-compose exec rag-app python main.py`

### **2. "OPENAI_API_KEY not found"**
❌ **Problema**: Archivo .env no configurado
✅ **Solución**: 
```bash
copy env.example .env
# Editar .env y agregar tu clave API
```

### **3. "No se encontraron archivos PDF"**
❌ **Problema**: Directorio RESOURCES vacío
✅ **Solución**: 
```bash
copy "tu_archivo.pdf" RESOURCES\
```

### **4. "Chroma server no responde"**
❌ **Problema**: Servidor Chroma no está listo
✅ **Solución**: 
```bash
docker-compose restart chroma-server
# Esperar 30 segundos
docker-compose restart rag-app
```

### **5. "Aplicación se cuelga en inicialización"**
❌ **Problema**: PDF muy grande o problemas de red
✅ **Solución**: Esperar más tiempo (puede tomar 2-5 minutos para PDFs grandes)

## 📁 Estructura del Proyecto

```
📦 Ejercicio-n/
├── 🐳 docker-compose.yml          # Orquestación de servicios
├── 🐳 Dockerfile                  # Imagen de la aplicación
├── 🚀 main.py                     # Punto de entrada principal
├── 📋 requirements.txt            # Dependencias Python
├── ⚙️ .env                        # Configuración local (crear desde env.example)
├── 📝 env.example                 # Plantilla de configuración
├── 📂 src/                        # Código fuente modular
│   ├── 🔧 config.py              # Configuración y variables
│   ├── 📄 document_processor.py  # Procesamiento de PDFs
│   ├── 🗃️ vectorstore_manager.py # Gestión de Chroma
│   ├── 🤖 rag_agent.py           # Agente conversacional
│   └── 💻 console_interface.py   # Interfaz de usuario
├── 📚 RESOURCES/                  # Directorio para archivos PDF
├── 🗄️ chroma_db/                 # Base de datos vectorial (auto-generada)
└── 📖 README*.md                  # Documentación del proyecto
```

## 🏗️ Arquitectura

```
┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐
│     Usuario     │◄──►│   rag-app       │◄──►│  chroma-server  │
│   (Terminal)    │    │  (Puerto INT)   │    │  (Puerto 8000)  │
└─────────────────┘    └─────────────────┘    └─────────────────┘
                                │                       │
                                ▼                       ▼
                       ┌─────────────────┐    ┌─────────────────┐
                       │   RESOURCES/    │    │  chroma_data    │
                       │   (PDFs)        │    │  (Volumen)      │
                       └─────────────────┘    └─────────────────┘
```

## 🛠️ Tecnologías Utilizadas

- **🐍 Python 3.11** - Lenguaje principal
- **🔗 LangChain** - Framework para aplicaciones LLM
- **🧠 OpenAI GPT-4o-mini** - Modelo de lenguaje
- **📊 Chroma DB** - Base de datos vectorial
- **🤗 Hugging Face** - Modelos de embeddings
- **🐳 Docker** - Containerización
- **📄 PyPDF** - Procesamiento de documentos

## 📚 Documentación Adicional

- **[Instrucciones de Docker](README_DOCKER.md)** - Guía completa de containerización
- **[Refactorización](README_REFACTORIZACION.md)** - Arquitectura modular del proyecto
- **[Verificación](VERIFICACION_FUNCIONAMIENTO.md)** - Cómo verificar que todo funciona
- **[Comandos Rápidos](COMANDOS_VERIFICACION.md)** - Referencia de comandos útiles
- **[Inicio Rápido](INSTRUCCIONES_RAPIDAS.md)** - Guía express de uso

## 🔒 Configuración de Seguridad

- ✅ Variables de entorno para API keys
- ✅ Usuario no-root en contenedores
- ✅ Volúmenes de solo lectura donde corresponde
- ✅ Archivos sensibles excluidos de Git

## 🎯 Ejemplos de Uso

### **Preguntas sobre Sintaxis Española:**
```
🔎 Tu pregunta: ¿Qué tipos de oraciones existen?
🔎 Tu pregunta: ¿Cómo se clasifican los verbos?
🔎 Tu pregunta: Explícame el uso del subjuntivo
```

### **Preguntas Generales:**
```
🔎 Tu pregunta: Resúmeme el contenido principal
🔎 Tu pregunta: ¿Qué dice sobre las preposiciones?
🔎 Tu pregunta: Dame ejemplos de oraciones compuestas
```

## 🆘 Soporte

Si tienes problemas:

1. **Ejecuta el verificador**: `verificar.bat`
2. **Consulta los logs**: `docker-compose logs -f`
3. **Revisa la documentación** en los archivos README_*.md
4. **Verifica la configuración** en `.env`

## 📄 Licencia

Este proyecto es para uso educativo y de demostración.

---

**¡Listo para usar!** 🚀

Para comenzar: `docker-compose up -d && docker-compose exec rag-app python main.py`

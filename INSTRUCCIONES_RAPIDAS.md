# 🚀 Instrucciones Rápidas - Aplicación RAG con Docker

## ⚡ Inicio Rápido

### 1. Configurar archivo .env
```bash
# Copiar plantilla
copy env.example .env

# Editar y agregar tu clave OpenAI
notepad .env
```

### 2. Asegurar que tienes PDFs
```bash
# Verificar que existe el directorio y tiene PDFs
dir RESOURCES\*.pdf
```

### 3. Ejecutar con Docker
```bash
# Levantar todos los servicios
docker-compose up --build
```

## 🎯 Lo que se ejecuta

1. **Chroma Server** (puerto 8000)
   - Base de datos vectorial
   - Persiste los embeddings

2. **Aplicación RAG** 
   - Se conecta automáticamente a Chroma
   - Interfaz interactiva por consola

## 🔧 Comandos Útiles

```bash
# Ver estado de los servicios
docker-compose ps

# Ver logs en tiempo real
docker-compose logs -f

# Detener todo
docker-compose down

# Reconstruir sin cache
docker-compose build --no-cache

# Ver logs solo de la app
docker-compose logs -f rag-app

# Ver logs solo de Chroma
docker-compose logs -f chroma-server
```

## ❓ Solución de Problemas

### La aplicación no arranca
```bash
# Verificar logs
docker-compose logs rag-app

# Verificar que Chroma está corriendo
docker-compose logs chroma-server
```

### No encuentra archivos PDF
```bash
# Verificar archivos en el contenedor
docker-compose exec rag-app ls -la /app/RESOURCES/
```

### Problemas de conexión a OpenAI
```bash
# Verificar variable de entorno
docker-compose exec rag-app env | grep OPENAI
```

## 📊 Arquitectura

```
┌─────────────────┐    ┌─────────────────┐
│   Usuario       │    │   rag-app       │
│   (Consola)     │◄──►│   (Puerto INT)  │
└─────────────────┘    └─────────┬───────┘
                                 │
                                 ▼
                       ┌─────────────────┐
                       │  chroma-server  │
                       │  (Puerto 8000)  │
                       └─────────────────┘
                                 │
                                 ▼
                       ┌─────────────────┐
                       │  chroma_data    │
                       │  (Volumen)      │
                       └─────────────────┘
```

## 🎮 Uso de la Aplicación

1. **Iniciar**: `docker-compose up --build`
2. **Seleccionar opción 1**: Modo interactivo
3. **Hacer preguntas**: Sobre el contenido del PDF
4. **Comandos especiales**:
   - `ayuda`: Ver comandos
   - `demo`: Pregunta de ejemplo
   - `salir`: Terminar sesión

## 🏁 Resultado Esperado

```
¡Aplicación RAG con LangGraph iniciada correctamente!
Conectando a Chroma server en chroma-server:8000
✅ Conexión exitosa con Chroma server
✅ Vectorstore inicializado con éxito
✅ Agente RAG configurado

============================================================
OPCIONES DISPONIBLES
============================================================
1. Modo interactivo - Hacer preguntas por consola
2. Demostración - Ejecutar pregunta de ejemplo
============================================================

Selecciona una opción (1/2) o 'salir' para terminar:
```

¡Listo para usar! 🎉

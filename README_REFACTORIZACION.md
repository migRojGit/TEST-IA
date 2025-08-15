# Refactorización de la Aplicación RAG

## 📁 Nueva Estructura del Proyecto

```
Ejercicio-n/
├── main.py                    # Punto de entrada principal (refactorizado)
├── requirements.txt           # Dependencias de Python
├── src/                      # Paquete principal de la aplicación
│   ├── __init__.py           # Exportaciones del paquete
│   ├── config.py             # Configuración y variables de entorno
│   ├── document_processor.py # Procesamiento de documentos PDF
│   ├── vectorstore_manager.py# Manejo del vectorstore Chroma
│   ├── rag_agent.py          # Agente RAG con LangGraph
│   └── console_interface.py  # Interfaz de consola interactiva
├── RESOURCES/                # Archivos PDF para procesar
│   └── *.pdf
└── chroma_db/                # Base de datos vectorial persistente
    └── ...
```

## 🏗️ Principio de Responsabilidad Única Aplicado

### 📄 `src/config.py`
**Responsabilidad**: Configuración y variables de entorno
- Carga variables de entorno desde `.env`
- Define constantes de configuración
- Maneja la configuración de embeddings
- Configura claves API

### 📚 `src/document_processor.py`
**Responsabilidad**: Procesamiento de documentos PDF
- Clase `DocumentProcessor`
- Carga y fragmenta documentos PDF
- Maneja metadatos de documentos
- Busca archivos PDF en directorios

### 🗃️ `src/vectorstore_manager.py`
**Responsabilidad**: Manejo del vectorstore
- Clase `VectorstoreManager`
- Inicializa y gestiona Chroma
- Implementa búsquedas de similaridad
- Proporciona la herramienta `search_docs`

### 🤖 `src/rag_agent.py`
**Responsabilidad**: Agente RAG
- Clase `RAGAgent`
- Crea y configura el agente LangGraph
- Maneja consultas al agente
- Ejecuta demostraciones con streaming

### 💻 `src/console_interface.py`
**Responsabilidad**: Interfaz de usuario por consola
- Clase `ConsoleInterface`
- Maneja interacciones del usuario
- Proporciona menús y comandos
- Gestiona sesiones interactivas

### 🚀 `main.py`
**Responsabilidad**: Punto de entrada y orquestación
- Inicializa componentes
- Configura el entorno
- Ejecuta la aplicación principal

## ✨ Beneficios de la Refactorización

1. **Mantenibilidad**: Cada módulo tiene una responsabilidad clara
2. **Testabilidad**: Fácil crear tests unitarios para cada componente
3. **Reutilización**: Los módulos pueden ser reutilizados independientemente
4. **Escalabilidad**: Fácil agregar nuevas funcionalidades
5. **Legibilidad**: Código más organizado y comprensible

## 🔧 Uso de la Aplicación Refactorizada

La funcionalidad de la aplicación permanece exactamente igual:

```bash
python main.py
```

### Opciones disponibles:
1. **Modo interactivo**: Hacer preguntas por consola
2. **Demostración**: Ejecutar pregunta de ejemplo

### Comandos en modo interactivo:
- `ayuda`: Mostrar comandos disponibles
- `demo`: Ejecutar pregunta de demostración
- `salir`/`exit`/`quit`: Terminar sesión

## 🧪 Importación de Módulos

Ahora puedes importar y usar los componentes individualmente:

```python
from src import DocumentProcessor, VectorstoreManager, RAGAgent, ConsoleInterface
from src.config import setup_openai_key, get_embeddings

# Usar componentes específicos
processor = DocumentProcessor()
docs = processor.process_pdf("mi_archivo.pdf")

vectorstore_manager = VectorstoreManager()
vectorstore = vectorstore_manager.initialize_vectorstore()

agent = RAGAgent()
result = agent.run_query("¿Qué es una oración simple?")
```

## 🔄 Migración desde la Versión Anterior

- **Sin cambios** en la funcionalidad del usuario
- **Sin cambios** en los archivos de configuración (`.env`, `requirements.txt`)
- **Sin cambios** en la estructura de datos del vectorstore
- El archivo `main.py` original ha sido completamente refactorizado

## 📝 Notas Técnicas

- Todos los módulos mantienen compatibilidad hacia atrás
- Se preserva el estado del vectorstore existente
- La configuración del agente es idéntica a la versión anterior
- Los imports relativos facilitan la modularidad

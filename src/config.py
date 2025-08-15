#!/usr/bin/env python3
"""
Módulo de configuración para la aplicación RAG
"""

import os
from dotenv import load_dotenv
from langchain_huggingface import HuggingFaceEmbeddings

# Cargar variables de entorno desde .env
load_dotenv()

# Configuración de modelos
EMBED_MODEL = "intfloat/e5-large-v2"
# EMBED_MODEL = "Qwen/Qwen3-Embedding-0.6B" # Another Hugging Face model example
# EMBED_MODEL = "text-embedding-ada-002" # OpenAI embedding model example

# Configuración de rutas
RESOURCES_PATH = "RESOURCES"
CHROMA_DB_PATH = "./chroma_db"
COLLECTION_NAME = "clase_rag"

# Configuración de Chroma Server
CHROMA_HOST = os.getenv("CHROMA_HOST", "localhost")
CHROMA_PORT = os.getenv("CHROMA_PORT", "8000")
USE_CHROMA_SERVER = os.getenv("USE_CHROMA_SERVER", "true").lower() == "true"

# Configuración de procesamiento
CHUNK_SIZE = 800
CHUNK_OVERLAP = 120
SIMILARITY_THRESHOLD = 0.60
SEARCH_K = 5

# Configuración del LLM
LLM_MODEL = "gpt-4o-mini"

# Prompt del sistema
SYSTEM_PROMPT = """Eres un asistente experto en el dominio de los documentos cargados.
Reglas:
- Si la pregunta requiere información factual de los documentos, usa la tool `search_docs`.
- Integra citas de origen en el formato [Fuente: <source>] en la respuesta final.
- Si no hay resultados en la búsqueda, dilo explícitamente y sugiere ampliar filtros o bajar el umbral.
- Responde en español claro, conciso y didáctico.
"""

def setup_openai_key():
    """
    Configura la clave API de OpenAI desde variables de entorno
    """
    openai_api_key = os.getenv("OPENAI_API_KEY")
    if openai_api_key:
        os.environ["OPENAI_API_KEY"] = openai_api_key
        return True
    return False

def get_embeddings():
    """
    Retorna la instancia de embeddings configurada
    """
    return HuggingFaceEmbeddings(model_name=EMBED_MODEL)

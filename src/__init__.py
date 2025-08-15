"""
Paquete principal de la aplicación RAG
"""

from .config import setup_openai_key, get_embeddings
from .document_processor import DocumentProcessor
from .vectorstore_manager import VectorstoreManager, get_vectorstore_manager
from .rag_agent import RAGAgent
from .console_interface import ConsoleInterface

__all__ = [
    'setup_openai_key',
    'get_embeddings',
    'DocumentProcessor',
    'VectorstoreManager',
    'get_vectorstore_manager',
    'RAGAgent',
    'ConsoleInterface'
]

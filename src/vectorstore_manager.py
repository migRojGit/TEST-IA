#!/usr/bin/env python3
"""
Módulo para manejo del vectorstore con Chroma
"""

import chromadb
from langchain_chroma import Chroma
from langchain_core.tools import tool
import time
from .config import (
    CHROMA_DB_PATH, COLLECTION_NAME, SIMILARITY_THRESHOLD, SEARCH_K, 
    CHROMA_HOST, CHROMA_PORT, USE_CHROMA_SERVER, get_embeddings
)
from .document_processor import DocumentProcessor


class VectorstoreManager:
    """
    Clase responsable del manejo del vectorstore
    """
    
    def __init__(self):
        self.embeddings = get_embeddings()
        self.vectorstore = None
        self.document_processor = DocumentProcessor()
    
    def _create_chroma_client(self):
        """
        Crea el cliente de Chroma según la configuración
        
        Returns:
            chromadb.Client: Cliente configurado
        """
        if USE_CHROMA_SERVER:
            print(f"Conectando a Chroma server en {CHROMA_HOST}:{CHROMA_PORT}")
            # Intentar conectar al servidor Chroma con reintentos
            max_retries = 30
            for attempt in range(max_retries):
                try:
                    client = chromadb.HttpClient(
                        host=CHROMA_HOST,
                        port=int(CHROMA_PORT)
                    )
                    # Probar la conexión
                    client.heartbeat()
                    print("✅ Conexión exitosa con Chroma server")
                    return client
                except Exception as e:
                    if attempt < max_retries - 1:
                        print(f"⏳ Intento {attempt + 1}/{max_retries} - Esperando Chroma server...")
                        time.sleep(2)
                    else:
                        print(f"❌ Error conectando a Chroma server: {e}")
                        raise
        else:
            print(f"Usando Chroma local en {CHROMA_DB_PATH}")
            return chromadb.PersistentClient(path=CHROMA_DB_PATH)
    
    def initialize_vectorstore(self):
        """
        Inicializa el vectorstore cargando el PDF desde RESOURCES
        
        Returns:
            Chroma: Instancia del vectorstore o None si falla
        """
        # Buscar archivos PDF en la carpeta RESOURCES
        pdf_path = self.document_processor.get_first_pdf()
        
        if not pdf_path:
            print("No se encontraron archivos PDF en la carpeta RESOURCES")
            return None
        
        print(f"Cargando PDF: {pdf_path}")
        
        # Procesar el PDF
        docs = self.document_processor.process_pdf(pdf_path)
        
        if not docs:
            print("No se pudieron procesar documentos del PDF")
            return None
        
        # Initialize Chroma client
        client = self._create_chroma_client()
        
        # Delete the collection if it already exists to avoid dimension mismatch errors
        try:
            client.delete_collection(name=COLLECTION_NAME)
            print(f"Collection '{COLLECTION_NAME}' deleted.")
        except:
            print(f"Collection '{COLLECTION_NAME}' not found or could not be deleted.")
        
        # Create a new collection with the correct embedding function
        collection = client.create_collection(name=COLLECTION_NAME)
        
        # Now, create the Chroma vectorstore from documents
        self.vectorstore = Chroma.from_documents(
            documents=docs,
            embedding=self.embeddings,
            collection_name=COLLECTION_NAME,
            client=client  # Pass the client to ensure it uses the correct collection
        )
        
        storage_type = "Chroma server" if USE_CHROMA_SERVER else "Chroma local"
        print(f"Vectorstore created with collection '{COLLECTION_NAME}' usando {len(docs)} documentos en {storage_type}.")
        return self.vectorstore
    
    def get_vectorstore(self):
        """
        Retorna el vectorstore actual
        
        Returns:
            Chroma: Instancia del vectorstore
        """
        return self.vectorstore
    
    def search_docs(self, query: str, lang: str = "es") -> str:
        """
        Busca en Chroma y devuelve pasajes relevantes con % de similitud.
        
        Args:
            query (str): Consulta de búsqueda
            lang (str): Idioma del filtro
            
        Returns:
            str: Resultados de búsqueda formateados
        """
        if self.vectorstore is None:
            return "Error: Vectorstore no disponible"
        
        try:
            pairs = self.vectorstore.similarity_search_with_relevance_scores(
                query,
                k=SEARCH_K,
                filter={"lang": lang},
            )  # [(Document, score in [0,1])]
        except Exception as e:
            return f"Error en búsqueda: {str(e)}"
        
        if not pairs:
            return "(Sin resultados: intenta bajar el umbral o ampliar filtros)"

        kept = [(d, s) for d, s in pairs if (s or 0) >= SIMILARITY_THRESHOLD]
        if not kept:
            return "(Sin resultados sobre el umbral; intenta bajarlo)"

        bloques = []
        for doc, score in kept:
            pct = round(float(score) * 100, 1)
            src = doc.metadata.get("source", "?")
            bloques.append(f"[{pct:.1f}% similitud] [Fuente: {src}]\n{doc.page_content}")
        return "\n\n---\n\n".join(bloques)


# Instancia global del manager
_vectorstore_manager = None

def get_vectorstore_manager():
    """
    Retorna la instancia global del VectorstoreManager
    """
    global _vectorstore_manager
    if _vectorstore_manager is None:
        _vectorstore_manager = VectorstoreManager()
    return _vectorstore_manager

@tool("search_docs")
def search_docs_tool(query: str, lang: str = "es") -> str:
    """
    Tool para buscar en Chroma y devuelve pasajes relevantes con % de similitud.
    """
    manager = get_vectorstore_manager()
    return manager.search_docs(query, lang)

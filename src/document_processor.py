#!/usr/bin/env python3
"""
Módulo para procesamiento de documentos PDF
"""

import os
import glob
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.document_loaders import PyPDFLoader
from .config import RESOURCES_PATH, CHUNK_SIZE, CHUNK_OVERLAP


class DocumentProcessor:
    """
    Clase responsable del procesamiento de documentos PDF
    """
    
    def __init__(self):
        self.text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=CHUNK_SIZE, 
            chunk_overlap=CHUNK_OVERLAP
        )
    
    def process_pdf(self, pdf_path):
        """
        Procesa un archivo PDF y lo divide en chunks para procesamiento
        
        Args:
            pdf_path (str): Ruta al archivo PDF
            
        Returns:
            list: Lista de documentos fragmentados
        """
        if not os.path.exists(pdf_path):
            print(f"Error: No se encontró el archivo {pdf_path}")
            return []
        
        print(f"Procesando archivo: {pdf_path}")
        
        # Usar PyPDFLoader para cargar el documento PDF
        loader = PyPDFLoader(pdf_path)
        raw_docs_loaded = loader.load()  # Cargar el documento

        docs = []
        # Procesar los documentos cargados desde el PDF loader
        for doc in raw_docs_loaded:
            for chunk in self.text_splitter.split_documents([doc]):
                # Agregar metadatos personalizados si es necesario
                chunk.metadata.update({
                    "source": doc.metadata.get("source", pdf_path),
                    "lang": "es",  # Asumiendo que el documento está en español
                    "date": "N/A",  # Agregar lógica para extraer fecha si es posible
                    "section": "N/A"  # Agregar lógica para extraer sección si es posible
                })
                docs.append(chunk)

        print(f"Documentos cargados y fragmentados: {len(docs)}")
        return docs
    
    def find_pdf_files(self, directory=None):
        """
        Busca archivos PDF en el directorio especificado
        
        Args:
            directory (str, optional): Directorio donde buscar. Por defecto usa RESOURCES_PATH
            
        Returns:
            list: Lista de rutas a archivos PDF encontrados
        """
        if directory is None:
            directory = RESOURCES_PATH
            
        pattern = os.path.join(directory, "*.pdf")
        pdf_files = glob.glob(pattern)
        return pdf_files
    
    def get_first_pdf(self, directory=None):
        """
        Obtiene el primer archivo PDF encontrado en el directorio
        
        Args:
            directory (str, optional): Directorio donde buscar. Por defecto usa RESOURCES_PATH
            
        Returns:
            str or None: Ruta del primer PDF encontrado o None si no hay ninguno
        """
        pdf_files = self.find_pdf_files(directory)
        return pdf_files[0] if pdf_files else None

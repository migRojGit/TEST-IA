#!/usr/bin/env python3
"""
Aplicación Python para procesamiento de documentos PDF con LangChain
Refactorizada siguiendo el principio de responsabilidad única
"""

from src.config import setup_openai_key
from src.vectorstore_manager import get_vectorstore_manager
from src.console_interface import ConsoleInterface


def main():
    """
    Función principal de la aplicación
    """
    print("¡Aplicación RAG con LangGraph iniciada correctamente!")
    
    # Configurar clave de OpenAI
    if not setup_openai_key():
        print("⚠️  Advertencia: No se encontró OPENAI_API_KEY en las variables de entorno")
        print("Asegúrate de tener configurada OPENAI_API_KEY en tu archivo .env")
    
    # Inicializar vectorstore
    print("Inicializando vectorstore...")
    vectorstore_manager = get_vectorstore_manager()
    vectorstore = vectorstore_manager.initialize_vectorstore()
    
    # Verificar que el vectorstore se inicializó correctamente
    if vectorstore is None:
        print("❌ Error: No se pudo inicializar el vectorstore. Verifica que existe un PDF en RESOURCES/")
        return
    
    print(f"✅ Vectorstore inicializado con éxito")
    print(f"✅ Agente RAG configurado")
    
    # Inicializar interfaz de consola
    console = ConsoleInterface()
    
    # Mostrar menú principal
    console.show_main_menu()


if __name__ == "__main__":
    main()
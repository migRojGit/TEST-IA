#!/usr/bin/env python3
"""
Módulo para la interfaz de consola interactiva
"""

from langchain_core.messages import HumanMessage, AIMessage, ToolMessage
from .rag_agent import RAGAgent


class ConsoleInterface:
    """
    Clase responsable de la interfaz de consola interactiva
    """
    
    def __init__(self):
        self.rag_agent = RAGAgent()
    
    def show_help(self):
        """
        Muestra la ayuda con comandos disponibles
        """
        print("\n📚 COMANDOS DISPONIBLES:")
        print("- Haz cualquier pregunta sobre el documento")
        print("- 'salir', 'exit', 'quit': Terminar sesión")
        print("- 'ayuda': Mostrar esta ayuda")
        print("- 'demo': Ejecutar pregunta de demostración")
    
    def interactive_console(self):
        """
        Función para hacer preguntas interactivas al agente por consola
        """
        agent = self.rag_agent.get_agent()
        config = {"configurable": {"thread_id": "interactive-session"}}
        
        print("\n" + "="*60)
        print("🤖 MODO INTERACTIVO - AGENTE RAG")
        print("="*60)
        print("Puedes hacer preguntas sobre el contenido del documento cargado.")
        print("Escribe 'salir', 'exit' o 'quit' para terminar.")
        print("Escribe 'ayuda' para ver comandos disponibles.")
        print("="*60)
        
        while True:
            try:
                # Obtener pregunta del usuario
                question = input("\n🔎 Tu pregunta: ").strip()
                
                if not question:
                    continue
                    
                # Comandos especiales
                if question.lower() in ['salir', 'exit', 'quit']:
                    print("\n👋 ¡Hasta luego! Sesión terminada.")
                    break
                elif question.lower() == 'ayuda':
                    self.show_help()
                    continue
                elif question.lower() == 'demo':
                    question = "¿qué es una oración simple?"
                    print(f"🔎 Ejecutando pregunta de demostración: '{question}'")
                
                print(f"\n{'='*50}")
                print("🔄 Procesando pregunta...")
                print("="*50)
                
                # Ejecutar agente con la pregunta
                final_message = None
                
                for event in agent.stream({"messages": [{"role": "user", "content": question}]}, config=config):
                    for node, value in event.items():
                        print(f"\n— Procesando en nodo: {node} —")
                        if isinstance(value, dict) and "messages" in value:
                            msgs = value["messages"]
                            if msgs:
                                last = msgs[-1]
                                if isinstance(last, (HumanMessage, AIMessage, ToolMessage)):
                                    role = last.type
                                    content = last.content
                                elif isinstance(last, dict):
                                    role = last.get("role", "?")
                                    content = last.get("content", "")
                                else:
                                    role = "?"
                                    content = str(last)
                                
                                # Mostrar progreso de manera más concisa
                                if isinstance(content, str):
                                    preview = content[:200] + ('...' if len(content) > 200 else '')
                                    print(f"[{role}] {preview}")
                                
                                final_message = last
                
                print(f"\n{'='*50}")
                print("🤖 RESPUESTA:")
                print("="*50)
                
                if final_message is not None:
                    content = final_message.content if isinstance(final_message, (HumanMessage, AIMessage, ToolMessage)) else final_message.get("content", str(final_message))
                    print(content)
                else:
                    print("❌ No se pudo obtener una respuesta.")
                    
            except KeyboardInterrupt:
                print("\n\n⚠️  Sesión interrumpida por el usuario.")
                break
            except Exception as e:
                print(f"\n❌ Error procesando la pregunta: {str(e)}")
                print("Verifica tu configuración y vuelve a intentar.")
    
    def run_demo(self):
        """
        Ejecuta la demostración del agente
        """
        print("\n" + "="*60)
        print("DEMOSTRACIÓN DEL AGENTE RAG")
        print("="*60)
        
        demo_question = "¿qué es una oración simple?"
        print(f"Pregunta de demostración: '{demo_question}'")
        
        try:
            result = self.rag_agent.run_demo(demo_question)
            print(f"\n{'='*60}")
            print("DEMOSTRACIÓN COMPLETADA EXITOSAMENTE")
            print("="*60)
            return result
        except Exception as e:
            print(f"\n❌ Error durante la ejecución: {str(e)}")
            print("Verifica que tengas configurada OPENAI_API_KEY en tu archivo .env")
            return None
    
    def show_main_menu(self):
        """
        Muestra el menú principal y maneja la selección del usuario
        """
        print("\n" + "="*60)
        print("OPCIONES DISPONIBLES")
        print("="*60)
        print("1. Modo interactivo - Hacer preguntas por consola")
        print("2. Demostración - Ejecutar pregunta de ejemplo")
        print("="*60)
        
        while True:
            try:
                choice = input("\nSelecciona una opción (1/2) o 'salir' para terminar: ").strip()
                
                if choice.lower() in ['salir', 'exit', 'quit']:
                    print("👋 ¡Hasta luego!")
                    break
                elif choice == '1':
                    self.interactive_console()
                    break
                elif choice == '2':
                    self.run_demo()
                    break
                else:
                    print("❌ Opción inválida. Por favor selecciona 1 o 2.")
                    
            except KeyboardInterrupt:
                print("\n\n👋 ¡Hasta luego!")
                break
            except Exception as e:
                print(f"\n❌ Error: {str(e)}")
                break

#!/usr/bin/env python3
"""
Módulo para el agente RAG
"""

from langchain_openai import ChatOpenAI
from langgraph.prebuilt import create_react_agent
from langgraph.checkpoint.memory import MemorySaver
from langchain_core.messages import HumanMessage, AIMessage, ToolMessage
from pprint import pprint

from .config import LLM_MODEL, SYSTEM_PROMPT
from .vectorstore_manager import search_docs_tool


class RAGAgent:
    """
    Clase responsable del agente RAG
    """
    
    def __init__(self):
        self.agent = None
        self.llm = None
        self.checkpointer = None
        self.tools = [search_docs_tool]
    
    def create_agent(self):
        """
        Crea el agente RAG con LangGraph
        
        Returns:
            Agent: Instancia del agente creado
        """
        # LLM (usa tu OPENAI_API_KEY en variables de entorno del runtime)
        self.llm = ChatOpenAI(model=LLM_MODEL)

        # Memoria del agente (conserva contexto multi-turn por thread_id)
        self.checkpointer = MemorySaver()

        # Crear el React Agent con prompt y memoria
        self.agent = create_react_agent(
            model=self.llm,
            tools=self.tools,
            checkpointer=self.checkpointer,
            prompt=SYSTEM_PROMPT
        )
        
        return self.agent
    
    def get_agent(self):
        """
        Retorna el agente, creándolo si no existe
        
        Returns:
            Agent: Instancia del agente
        """
        if self.agent is None:
            self.create_agent()
        return self.agent
    
    def run_query(self, question: str, thread_id: str = "default", verbose: bool = False):
        """
        Ejecuta una consulta con el agente
        
        Args:
            question (str): Pregunta a realizar
            thread_id (str): ID del hilo de conversación
            verbose (bool): Si mostrar información detallada del procesamiento
            
        Returns:
            tuple: (mensaje_final, eventos) donde eventos es lista de eventos si verbose=True
        """
        agent = self.get_agent()
        config = {"configurable": {"thread_id": thread_id}}
        
        events = []
        final_message = None
        
        for event in agent.stream({"messages": [{"role": "user", "content": question}]}, config=config):
            if verbose:
                events.append(event)
                # Procesar y mostrar eventos si es necesario
                for node, value in event.items():
                    if isinstance(value, dict) and "messages" in value:
                        msgs = value["messages"]
                        if msgs:
                            last = msgs[-1]
                            final_message = last
            else:
                # Solo guardar el último mensaje sin mostrar detalles
                for node, value in event.items():
                    if isinstance(value, dict) and "messages" in value:
                        msgs = value["messages"]
                        if msgs:
                            final_message = msgs[-1]
        
        return final_message, events if verbose else None
    
    def run_demo(self, question="¿qué es una oración simple?", thread_id="demo-rag-001"):
        """
        Ejecuta una demostración del agente con streaming verboso
        
        Args:
            question (str): Pregunta de demostración
            thread_id (str): ID del hilo de conversación
            
        Returns:
            message: Mensaje final del agente
        """
        agent = self.get_agent()
        config = {"configurable": {"thread_id": thread_id}}

        # Streaming VERBOSO: imprime cada evento del grafo (razonamiento/acciones/observaciones)
        print("🔎 Ejecutando agente con streaming (alta verbosidad)...\n")
        final_message = None

        for event in agent.stream({"messages": [{"role": "user", "content": question}]}, config=config):
            # Cada 'event' es un dict del tipo {nombre_nodo: estado_actual}
            for node, value in event.items():
                print(f"\n— Evento desde nodo: {node} —")
                # value suele contener 'messages' con el rastro del ciclo ReAct
                if isinstance(value, dict) and "messages" in value:
                    msgs = value["messages"]
                    if msgs:
                        last = msgs[-1]
                        # Access role and content directly based on message type
                        if isinstance(last, (HumanMessage, AIMessage, ToolMessage)):
                            role = last.type
                            content = last.content
                        elif isinstance(last, dict):  # Handle potential dict format as well
                            role = last.get("role", "?")
                            content = last.get("content", "")
                        else:
                            role = "?"
                            content = str(last)  # Fallback to string representation

                        # Muestra un resumen del último mensaje del nodo (evita prints larguísimos)
                        if isinstance(content, str):
                            print(f"[{role}] {content[:700] + ('…' if len(content) > 700 else '')}")
                        else:
                            pprint(content)
                    # Guarda el último mensaje visto (posible respuesta final)
                    if msgs:
                        final_message = msgs[-1]
                else:
                    pprint(value)

        print("\n✅ Respuesta final del agente:")
        if final_message is not None:
            # Soporta dict o objetos tipo Message
            content = final_message.content if isinstance(final_message, (HumanMessage, AIMessage, ToolMessage)) else final_message.get("content", str(final_message))
            print(content)
        else:
            print("(No se obtuvo respuesta final)")
            
        return final_message

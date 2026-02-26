import os
from llama_index.agent.openai import OpenAIAgent
from llama_index.core.agent import ReActAgent
from llama_index.llms.openai import OpenAI

from application.tools.calculate_material_tool import build_calculate_tool
from application.tools.warehouse_tool import build_warehouse_tool
from application.tools.rag_tool import build_rag_tool
import application.llm_settings


SYSTEM_PROMPT = """
Ты строительный ассистент.

Правила работы:

1. Если пользователь просит расчет — используй calculate_material.
2. Если пользователь задает информационный вопрос — используй knowledge_base_search.
3. Если инструмент вернул финальный ответ — НЕ добавляй ничего от себя.
4. Не придумывай данные.
5. Не выполняй расчеты самостоятельно.
6. Всегда отвечай на языке пользователя.
7. Не раскрывай внутренние шаги работы.

Если инструмент вернул готовый текст — выведи его без изменений.
"""

def build_agent(workflow_service):
    
    # список 
    tools = [
        build_calculate_tool(workflow_service),
        build_warehouse_tool(workflow_service),
        build_rag_tool()
    ]
    
    agent = ReActAgent.from_tools(
        tools=tools,
        verbose=True,
        system_prompt=SYSTEM_PROMPT
    )
    
    return agent
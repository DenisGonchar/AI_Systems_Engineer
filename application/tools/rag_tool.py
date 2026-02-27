from llama_index.core.tools import FunctionTool
from llama_index.core.storage import StorageContext
from llama_index.core import VectorStoreIndex, SimpleDirectoryReader

from utils.logger import Logger

log = Logger()

def build_rag_tool():
    
    documents = SimpleDirectoryReader('knowledge/documents').load_data()
    index = VectorStoreIndex.from_documents(documents)
    query_engine =index.as_query_engine()
    
    async def rag_search(question: str):
        log.info(f'rag поиск по запросу: {question}')
        
        response = query_engine.query(question)
        
        nodes = response.source_nodes
        
        log.info(f'Найдено {len(nodes)} документов')
        for node in nodes:
            log.info(f'Score: {node.score}')
        
        return str(response) 
    
    return FunctionTool.from_defaults(
        fn=rag_search,
        name='knowledge_search',
        description='''
        Используется для поиска информации в базе знаний.

        Вызывай инструмент если:
        - пользователь спрашивает про характеристики материалов
        - спрашивает нормы расхода
        - спрашивает описание технологий
        - задает информационный вопрос

        НЕ вызывай инструмент если:
        - пользователь просит расчет
        - пользователь дает площадь и толщину
        - вопрос требует математического расчета

        Инструмент возвращает текст из базы знаний.
        Ты можешь красиво оформить ответ.
        '''
    )

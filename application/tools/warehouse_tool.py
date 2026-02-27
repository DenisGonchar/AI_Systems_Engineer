from llama_index.core.tools import FunctionTool
from jinja2 import Template

from utils.logger import Logger

log = Logger()

def build_warehouse_tool(workflow_service):
    # Шаблон ответа в формате Markdown
    response_template = Template("""
        🧮 **Поиск материалов: "{{result.work_type_name}}"**
        {% if result['error'] %}
            - **Ошибка:** {{ result['error'] }}
        {% else%}
        **🔎 Склад:** {{result.in_stock}} {{result.unit}}
        - **Размер упаковки:** {{ result.package_size }} {{ result.unit }}

        {% if result.packages_to_buy > 0 %}
        - **Стоимость:** {{ result.packages_to_buy }}
        {% endif %}
        {% endif %}
        """)
    
    async def check_warehouse(material_name: str):
        '''
        Проверяет наличие материала на складе
        '''
        
        log.info(f'warehouse_tool вызвант с поиском материала: {material_name}')
        
        result = await workflow_service.check_stock(material_name)
        
        log.info(f'Результат поиска: {result}')
        
        response = response_template.render(result=result)

        return response
    
    return FunctionTool.from_defaults(
        fn=check_warehouse,
        name='check_stock',
        description='''
        Используется для проверки наличия материалов на складе.

        Вызывай инструмент если:
        - пользователь спрашивает сколько есть на складе
        - спрашивает есть ли материал в наличии
        - спрашивает остатки

        НЕ вызывай если:
        - пользователь просит расчет
        - вопрос информационный
        ''',
        return_direct=True
    )

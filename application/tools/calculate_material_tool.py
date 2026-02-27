from llama_index.core.tools import FunctionTool
from jinja2 import Template

from utils.logger import Logger

log = Logger()

def build_calculate_tool(workflow_service):
    # Шаблон ответа в формате Markdown
    response_template = Template("""
        🧮 **Расчёт материалов для "{{ work_type }}"**
    
        **🔎 Исходные данные:**
        - **Требуется:** {{ calc.quantity }} {{ calc.unit }}
        - **На складе:** {{ warehouse.in_stock }} {{ calc.unit }}

        **📈 Результат:**
        - **Нехватка:** {{ warehouse.shortage }} {{ calc.unit }}
        {% if warehouse.shortage > 0 %}
        **🛍️ Рекомендации по закупке:**
        - **Количество упаковок к покупке:** {{ warehouse.packages_to_buy }}
        - **Размер упаковки:** {{ warehouse.package_size }} {{ calc.unit }}
        {% else %}
        ✅ **Достаточно материалов на складе**
        {% endif %}

        """)
    
    async def calculate_material(work_type: str, user_inputs: dict):
        '''
        Считает количество материала
        '''
        log.info(f"calculate_material_tool вызван с параметрами: {work_type}, {user_inputs}")
        
        result = await workflow_service.calculation_and_check(work_type, user_inputs)
        
        log.info(f"Результат расчета: {result}")
        
        calc = result['calculation']
        warehouse = result['warehouse']
        
        response = response_template.render(calc=calc, warehouse=warehouse, work_type=work_type)
        return response
    
    return FunctionTool.from_defaults(
        fn=calculate_material,
        name='calculate_material',
        description=(
            '''
            Используется ТОЛЬКО для расчета количества строительного материала.

            Вызывай этот инструмент если пользователь:
            - просит посчитать материал
            - указывает площадь
            - указывает толщину
            - спрашивает сколько нужно материала
            - спрашивает сколько купить
            - спрашивает сколько не хватает

            НЕ вызывай инструмент если:
            - пользователь просто спрашивает о характеристиках
            - пользователь задает общий вопрос
            - нет числовых данных (площадь, толщина)

            Обязательные параметры:
            - work_type: тип работы (например: штукатурка, краска, стяжка)
            user_inputs: словарь с параметрами, добавляй если они указаны:
                - area: площадь в м2
                - thickness: толщина в мм
                - rate: расход
            '''
        ),
        return_direct=True
    )
        




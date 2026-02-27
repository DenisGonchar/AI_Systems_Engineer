import math
from dataclasses import dataclass

from core.calculation_engine import CalculationEngine
from core.formula_engine import FormulaEngine
from core.validation_engine import ValidationEngine

from repositories.material_repository import MaterialRepository
from repositories.formula_repository import FormulaRepository
from repositories.history_repository import HistoryRepository
from repositories.work_type_repository import WorkTypeRepository

from utils.logger import Logger

log = Logger()

class CalculationService:
    def __init__(self, session):
        self.session = session
        self.work_type_repo = WorkTypeRepository(session)
        self.material_repo = MaterialRepository(session)
        self.formula_repo = FormulaRepository(session)
        self.history_repo = HistoryRepository(session)
        
        self.engine = CalculationEngine(FormulaEngine(), ValidationEngine())

    async def calculate_material(self, work_type_name: str, user_inputs: dict):
        #Получаем тип работы
        work_type = await self.work_type_repo.get_id(work_type_name)
        if not work_type:
            log.error(f'Тип работы не найден {work_type_name}')
            raise ValueError('Тип работы не найден')
        
        #Получаем материал
        material = await self.material_repo.get_by_id(work_type.id)
        if not material:
            log.error(f'Материал не найден')
            raise ValueError('Материал не найден')
        
        log.debug(f'Найден материал: {material.name}')
        
        #Получаем формулу для материала
        formula = await self.formula_repo.get_by_work_type(work_type.id)
        if not formula:
            log.error(f'Формула не найдена')
            raise ValueError('Формула не найдена')
        
        log.debug(f'Найдена формула: {formula.expression}')
        
        #Проверяем наличие спецификации
        spec = material.specification
        if not spec:
            log.error(f'У материала ({material.name}) нет спецификации')
            raise ValueError('У материала нет спецификации')
        
        #Параметры из спецификации
        spec_dict = spec.properties or {}
        
        #Делаем расчет
        result = self.engine.calculate(
            material=material,
            formula=formula,
            spec_dict=spec_dict,
            user_inputs=user_inputs
        )
            
        #Сохраняем в историю
        snapshot = {
            "material": {
                "name": material.name,
                "brand": material.brand,
                "unit": material.unit,
                "package_size": material.package_size,
                'price_pre_package': material.price_pre_package,
            },
            "formula": {
                "name": formula.name,
                "expression": formula.expression,
                'description': formula.description,
            }
        }
        
        #Добавляем в описание данные для истории
        await self.history_repo.create(
            material_id=material.id,
            description=snapshot,
            total_amount=result.quantity,
            info=result.used_params
        )

        return result
        
        
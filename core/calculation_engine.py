from  dataclasses import dataclass
from typing import Dict


@dataclass
class CalculationResult:
    material_id: int
    material_name: str
    quantity: float
    unit: str
    used_params: Dict
    

class CalculationEngine:
    def __init__(self, formula_engine, validation_engine):
        self.formula_engine = formula_engine
        self.validation_engine = validation_engine
        
    def calculate(
        self,
        material,
        formula,
        spec_dict: dict,
        user_inputs: dict
        ) -> CalculationResult:
        
        variables = {}
        #Добавляем параметры от материала
        variables.update(spec_dict)
        #Добавляем пользовательские переменные
        variables.update(user_inputs)
        
        #переменные для формулы 
        required_vars = self.formula_engine.extract_variables(formula.expression)
        
        #валидация и заполнение дефолтами
        variables = self.validation_engine.apply(required_vars, variables, formula.required_params)
        
        #Оставляем только нужные для формулы переменные
        final_variables = {
            var: variables.get(var)
            for var in required_vars
        }

        # Проверяем наличие обязательных переменных
        missing_vars = [
            var for var, value in final_variables.items()
            if value is None
        ]
        
        if missing_vars:
            raise ValueError(f"Не хватает переменных для расчета: {missing_vars}")
        
        #Вычисляем
        total_amount = self.formula_engine.calculate(formula.expression, final_variables)
         
        #Сохраняем результат
        return CalculationResult(
            material_id=material.id,
            material_name=material.name,
            quantity=round(total_amount, 2),
            unit=material.unit,
            used_params=final_variables
        )
         
         
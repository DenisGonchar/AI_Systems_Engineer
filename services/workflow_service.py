from core.warehouse_engine import WarehouseEngine
from repositories.warehouse_repository import WarehouseRepository
from repositories.work_type_repository import WorkTypeRepository
from services.calculation_service import CalculationService

from utils.logger import Logger

log = Logger()

class WorkflowService:
    def __init__(self, session):
        self.session = session
        self.calculation_service = CalculationService(session)
        self.warehouse_repo = WarehouseRepository(session)
        self.work_type_repo = WorkTypeRepository(session)
        self.warehouse_engine = WarehouseEngine()
        
    async def calculation_and_check(self, work_type_name: str, user_inputs: dict):
        
        #Подсчет калькулятора
        calc_result = await self.calculation_service.calculate_material(
            work_type_name=work_type_name,
            user_inputs=user_inputs
        )
        
        #Склад
        in_stock = await self.warehouse_repo.get_quantity(calc_result.material_id)
        material = await self.calculation_service.material_repo.get_by_id(calc_result.material_id)
        
        #Проверка склада
        warehouse_result = self.warehouse_engine.check(
            material=material,
            in_stock=in_stock,
            required_qty=calc_result.quantity
        )
        
        return {
            'calculation': calc_result,
            'warehouse': warehouse_result
        }
        
    async def check_stock(self, work_type_name: str):
        #Склад
        material = await self.calculation_service.material_repo.get_by_worktype_name(work_type_name)
        if not material:
            log.error(f'Такого материала ({work_type_name}) на складе нет!')
            return {'error': 'Такого материала на складе нет!'}
        
        in_stock = await self.warehouse_repo.get_quantity(material.id)
        
        #Проверка на складе 
        warehouse_result = self.warehouse_engine.check(
            material=material,
            in_stock=in_stock,
            required_qty=0  #Для проверки наличия нам не нужна требуемая количество
            )
        
        warehouse_result.work_type_name = work_type_name
        
        return warehouse_result
    
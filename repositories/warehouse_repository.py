from sqlalchemy import select
from models.warehouse import WarehouseItem

class WarehouseRepository:
    def __init__(self, session):
        self.session = session
        
    async def get_by_material_id(self, material_id: int):
        result = self.session.execute(
            select(WarehouseItem).where(WarehouseItem.material_id == material_id)
        )
        return result.scalar_one_or_none()
        
    async def get_quantity(self, material_id: int) -> float:
        warehouse_item = (
            await self.session.execute(
                select(WarehouseItem).where(WarehouseItem.material_id == material_id)
            )
        ).scalar_one_or_none()
        
        return warehouse_item.quantity if warehouse_item else 0.0
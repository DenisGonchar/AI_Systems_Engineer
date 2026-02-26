from sqlalchemy import select
from sqlalchemy.orm import selectinload
from models.material import Material
from models.work_type import WorkType

class MaterialRepository:
    def __init__(self, session):
        self.session = session
        
    async def get_by_id(self, material_id: int):
        result = await self.session.execute(
            select(Material)
            .options(selectinload(Material.specification))
            .where(Material.id == material_id)
        )
        
        return result.scalar_one_or_none()

    async def get_by_all(self, material_id: int):
        result = await self.session.execute(
            select(Material)
            .options(selectinload(Material.specification))
            .where(Material.id == material_id)
        )
        
        return result.scalars().all()
    
    async def get_all(self):
        result = await self.session.execute(
            select(Material)
            .options(selectinload(Material.specification))
        )
        return result.scalars().all()
        
    async def get_by_name(self, name: str):
        result = await self.session.execute(
            select(Material)
            .options(selectinload(Material.specification))
            .where(Material.name == name)
        )
        
        return result.scalar_one_or_none()
    
    async def get_by_worktype_name(self, name: str):
        if name:
            result = await self.session.execute(
                select(Material)
                .join(WorkType)
                .options(selectinload(Material.specification))
                .where(WorkType.name == name)
                )
            return result.scalar_one_or_none()
        
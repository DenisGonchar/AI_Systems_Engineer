from sqlalchemy import select
from models.work_type import WorkType

class WorkTypeRepository:
    def __init__(self, session):
        self.session = session
      
    async def get_all(self):
        result = await self.session.execute(
            select(WorkType)
        )
        
        return result.scalars().all()
    
    
    async def get_id(self, name: str):
        result = await self.session.execute(
            select(WorkType)
            .where(WorkType.name == name)
        )
        
        return result.scalar_one_or_none()
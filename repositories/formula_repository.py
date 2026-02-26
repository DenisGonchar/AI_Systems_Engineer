from sqlalchemy import select
from models.formula import Formula

class FormulaRepository:
    def __init__(self, session):
        self.session = session
        
    async def get_by_work_type(self, work_type_id: int):
        result = await self.session.execute(
            select(Formula).where(Formula.work_type_id == work_type_id)
        )
        
        return result.scalar_one_or_none()
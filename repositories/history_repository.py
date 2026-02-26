from sqlalchemy.orm import Session
from models.history import CalculationHistory

class HistoryRepository:
    def __init__(self, session):
        self.session = session
        
    async def create(self, **kwargs):
        
        history = CalculationHistory(**kwargs)
        self.session.add(history)
        return  await self.session.commit()
        
        
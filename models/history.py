
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import (
    JSON,
    Float,
    DateTime,
    ForeignKey,
)
from models.base import Base

class CalculationHistory(Base):
    __tablename__ = 'calculation_history'
    
    id: Mapped[int] = mapped_column(primary_key=True)
    
    material_id: Mapped[int] = mapped_column(ForeignKey('materials.id'))
    
    description: Mapped[dict | None] = mapped_column(JSON)
    
    total_amount: Mapped[float | None] = mapped_column(Float, default=0.0)
    packages_needed: Mapped[float | None] = mapped_column(Float, default=0.0)
    shortage: Mapped[float | None] = mapped_column(Float, default=0.0)

    info: Mapped[dict | None] = mapped_column(JSON)

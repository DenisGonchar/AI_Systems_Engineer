from models.base import Base
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import (
    String,
    Text,
    JSON,
    ForeignKey,
    )

class Formula(Base):
    __tablename__ = 'formulas'
    
    id: Mapped[int] = mapped_column(primary_key=True)
    work_type_id: Mapped[int] = mapped_column(ForeignKey('work_types.id'))
    name: Mapped[str | None] = mapped_column(String(100))    
    
    expression: Mapped[str] = mapped_column(Text)
    description: Mapped[str | None] = mapped_column(Text)
    
    required_params: Mapped[dict | None] = mapped_column(JSON)
    
    work_type: Mapped['WorkType'] = relationship(back_populates='formulas')

from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import (
    String,
    Text,
)
from models.base import Base

class WorkType(Base):
    __tablename__ = 'work_types'
    
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(100), unique=True, index=True)
    description: Mapped[str | None] = mapped_column(Text)
    
    formulas: Mapped[list['Formula']] = relationship('Formula', back_populates='work_type')
    materials: Mapped[list['Material']] = relationship('Material', back_populates='work_type')
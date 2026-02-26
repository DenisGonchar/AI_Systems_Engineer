from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import (
    String,
    Text,
    JSON,
    Float,
    DateTime,
    ForeignKey,
)

from models.base import Base


class WarehouseItem(Base):
    __tablename__ = 'warehouse_items'
    
    id: Mapped[int] = mapped_column(primary_key=True)
    material_id: Mapped[int] = mapped_column(
        ForeignKey('materials.id'),
        unique=True
    )
    
    name: Mapped[str | None] = mapped_column(String(150))
    description: Mapped[str | None] = mapped_column(Text)
    
    properties: Mapped[dict | None] = mapped_column(JSON)
    
    quantity: Mapped[float] = mapped_column(Float)
        
    material: Mapped['Material'] = relationship(back_populates='warehouse_item')

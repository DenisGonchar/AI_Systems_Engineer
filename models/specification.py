
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import (
    JSON,
    ForeignKey,
)
from models.base import Base


class MaterialSpecification(Base):
    __tablename__ = 'material_specifications'
    
    id: Mapped[int] = mapped_column(primary_key=True)
    
    material_id: Mapped[int] = mapped_column(
        ForeignKey('materials.id'),
        unique=True
    )
    
    properties: Mapped[dict | None] = mapped_column(JSON)
    
    material: Mapped['Material'] = relationship(back_populates='specification')
        
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import (
    String,
    Float,
    ForeignKey,
    DateTime,
)

from models.base import Base
from models.work_type import WorkType

class Material(Base):
    __tablename__ = 'materials'
    
    id: Mapped[int] = mapped_column(primary_key=True)
    
    work_type_id: Mapped[int] = mapped_column(ForeignKey('work_types.id'))
    
    name: Mapped[str] = mapped_column(String(150), index=True)
    brand: Mapped[str | None] = mapped_column(String(100))
    
    unit: Mapped[str | None] = mapped_column(String(20))
    package_size: Mapped[float | None] = mapped_column(Float, default=0.0)
    price_pre_package: Mapped[float | None] = mapped_column(Float, default=0.0)
        
    work_type: Mapped['WorkType'] = relationship(back_populates='materials')
    specification: Mapped['MaterialSpecification'] = relationship(
        back_populates='material',
        uselist=False
    )
    
    warehouse_item: Mapped['WarehouseItem'] = relationship(
        back_populates='material',
        uselist=False
    )

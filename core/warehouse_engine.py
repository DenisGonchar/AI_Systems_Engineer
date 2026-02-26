import math
from dataclasses import dataclass
#from db.models import Material

@dataclass
class WarehouseCheckResult:
    material_id: int
    work_type_name: str
    required: float
    in_stock: float
    shortage: float
    enough: bool
    packages_to_buy: int
    package_size: float
    unit: str
    
    
class WarehouseEngine:
    def check(self, material, in_stock: float, required_qty: float):
         
        package_size = material.package_size or 1
        unit = material.unit
        
        shortage = max(required_qty - in_stock, 0)
        enough = shortage == 0
        
        packages_to_buy = (
            math.ceil(shortage / package_size)
            if shortage > 0 else 0
        )
        
        return WarehouseCheckResult(
            material_id=material.id,
            work_type_name= None,
            required=required_qty,
            in_stock=in_stock,
            shortage=shortage,
            enough=enough,
            packages_to_buy=packages_to_buy,
            package_size=package_size,
            unit=unit
        )
        
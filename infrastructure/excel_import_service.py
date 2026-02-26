import os
import json
import pandas as pd
from sqlalchemy import select

from db.database import AsyncSessionLocal

from models.work_type import WorkType
from models.formula import Formula
from models.material import Material
from models.specification import MaterialSpecification
from models.warehouse import WarehouseItem
import ast

class ExcelImportService:

    async def import_folder(self, folder_path: str):

        priority = [
            "work_types",
            "formulas",
            "materials",
            "material_specifications",
            "warehouse"
        ]

        files = os.listdir(folder_path)

        async with AsyncSessionLocal() as session:

            for name in priority:
                for file in files:
                    if name in file.lower():

                        path = os.path.join(folder_path, file)
                        df = pd.read_excel(path)

                        if name == "work_types":
                            await self._upsert_work_types(session, df)

                        elif name == "formulas":
                            await self._upsert_formulas(session, df)

                        elif name == "materials":
                            await self._upsert_materials(session, df)

                        elif name == "material_specifications":
                            await self._upsert_specifications(session, df)

                        elif name == "warehouse":
                            await self._upsert_warehouse(session, df)

            await session.commit()


    async def _upsert_work_types(self, session, df):
        for _, row in df.iterrows():

            result = await session.execute(
                select(WorkType).where(WorkType.name == row["name"])
            )
            obj = result.scalar_one_or_none()

            if obj:
                obj.description = row.get("description")
            else:
                session.add(
                    WorkType(
                        name=row["name"],
                        description=row.get("description")
                    )
                )


    async def _upsert_materials(self, session, df):
        for _, row in df.iterrows():

            result = await session.execute(
                select(Material).where(Material.name == row["name"])
            )
            obj = result.scalar_one_or_none()

            work_type = await session.execute(
                select(WorkType).where(
                    WorkType.name == row["work_type_name"]
                )
            )
            work_type = work_type.scalar_one_or_none()
            if not work_type:
                continue

            if obj:
                obj.work_type_id = work_type.id
                obj.brand = row.get("brand")
                obj.unit = row.get("unit")
                obj.package_size = row.get("package_size", 0)
                obj.price_pre_package = row.get("price_pre_package", 0)
            else:
                session.add(
                    Material(
                        work_type_id=work_type.id,
                        name=row["name"],
                        brand=row.get("brand"),
                        unit=row.get("unit"),
                        package_size=row.get("package_size", 0),
                        price_pre_package=row.get("price_pre_package", 0),
                    )
                )


    async def _upsert_formulas(self, session, df):
        for _, row in df.iterrows():

            work_type = await session.execute(
                select(WorkType).where(
                    WorkType.name == row["work_type_name"]
                )
            )
            work_type = work_type.scalar_one_or_none()
            if not work_type:
                continue

            result = await session.execute(
                select(Formula).where(
                    Formula.work_type_id == work_type.id,
                    Formula.name == row["name"]
                )
            )
            obj = result.scalar_one_or_none()

            required_params = {}
            if pd.notna(row.get("required_params")):
                a = row['required_params']
                required_params = json.loads(row['required_params'].replace("'",'"'))

            if obj:
                obj.expression = row["expression"]
                obj.description = row.get("description")
                obj.required_params = required_params
            else:
                session.add(
                    Formula(
                        work_type_id=work_type.id,
                        name=row["name"],
                        expression=row["expression"],
                        description=row.get("description"),
                        required_params=required_params
                    )
                )


    async def _upsert_specifications(self, session, df):
        for _, row in df.iterrows():

            material = await session.execute(
                select(Material).where(
                    Material.name == row["material_name"]
                )
            )
            material = material.scalar_one_or_none()
            if not material:
                continue

            result = await session.execute(
                select(MaterialSpecification).where(
                    MaterialSpecification.material_id == material.id
                )
            )
            obj = result.scalar_one_or_none()

            properties = {}
            if pd.notna(row.get("properties")):
                properties = json.loads(row["properties"].replace("'",'"'))

            if obj:
                obj.properties = properties
            else:
                session.add(
                    MaterialSpecification(
                        material_id=material.id,
                        properties=properties
                    )
                )


    async def _upsert_warehouse(self, session, df):
        for _, row in df.iterrows():

            material = await session.execute(
                select(Material).where(
                    Material.name == row["material_name"]
                )
            )
            material = material.scalar_one_or_none()
            if not material:
                continue

            result = await session.execute(
                select(WarehouseItem).where(
                    WarehouseItem.material_id == material.id
                )
            )
            obj = result.scalar_one_or_none()

            if obj:
                obj.quantity = row.get("quantity", 0)
                obj.description = row.get("description")
            else:
                session.add(
                    WarehouseItem(
                        material_id=material.id,
                        name=row.get("name"),
                        description=row.get("description"),
                        quantity=row.get("quantity", 0)
                    )
                )
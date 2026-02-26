import asyncio
from api.telegram.bot import bot, dp
from api.telegram.handlers import router

from db.database import create_tables
from infrastructure.excel_import_service import ExcelImportService

async def main():
    await create_tables()
    
    service = ExcelImportService()
    await service.import_folder('knowledge/excel_data/')
    
    dp.include_router(router)
    await dp.start_polling(bot)

    
if __name__ == "__main__":
    asyncio.run(main())
    
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, DeclarativeBase
from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker
from sqlalchemy.dialects.sqlite import aiosqlite
from models import (
    base,
    formula,
    material,
    history,
    specification,
    warehouse,
    work_type,
)


#DATABASE_URL = "postgresql+asyncpg://postgres:2402@localhost:65432/build_assistant"
#DATABASE_URL = "sqlite+aiosglite:///./build_assistant.db"
DATABASE_URL = "sqlite+aiosqlite:///./build_assistant.db"

engine = create_async_engine(DATABASE_URL, echo=False)

AsyncSessionLocal = async_sessionmaker(
    bind=engine,
    expire_on_commit=False
)

async def create_tables():
    async with engine.begin() as conn:
        await conn.run_sync(base.Base.metadata.create_all)


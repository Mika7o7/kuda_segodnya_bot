from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession
from sqlalchemy.orm import sessionmaker, declarative_base
from sqlalchemy import create_engine
from app.config import DATABASE_URL

Base = declarative_base()

# Асинхронный движок (для FastAPI и бота)
async_engine = create_async_engine(
    DATABASE_URL, echo=True, future=True
)

# Синхронный движок (для SQLAdmin)
sync_engine = create_engine(
    DATABASE_URL.replace("postgresql+asyncpg", "postgresql+psycopg2"),
    echo=False,
    future=True,
)

# Асинхронная сессия (бот)
async_session = sessionmaker(
    bind=async_engine, class_=AsyncSession, expire_on_commit=False
)

# Псевдоним для совместимости
AsyncSessionLocal = async_session
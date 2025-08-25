from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession
import os

# Database URLs from environment
DATABASE_URL = os.getenv("DATABASE_URL", "postgresql+asyncpg://aeishwary@localhost:5432/atrisi_pp")
DATABASE_URL_SYNC = os.getenv("DATABASE_URL_SYNC", "postgresql://aeishwary@localhost:5432/atrisi_pp")

# Async engine for FastAPI
async_engine = create_async_engine(
    DATABASE_URL,
    echo=True,  # Set to False in production
    pool_pre_ping=True,
    pool_recycle=300,
)

# Sync engine for migrations
sync_engine = create_engine(
    DATABASE_URL_SYNC,
    echo=True,  # Set to False in production
    pool_pre_ping=True,
    pool_recycle=300,
)

# Session factories
AsyncSessionLocal = sessionmaker(
    async_engine, class_=AsyncSession, expire_on_commit=False
)

SyncSessionLocal = sessionmaker(
    sync_engine, expire_on_commit=False
)

# Base class for models
Base = declarative_base()

# Dependency to get database session
async def get_async_db():
    async with AsyncSessionLocal() as session:
        try:
            yield session
        finally:
            await session.close()

def get_sync_db():
    db = SyncSessionLocal()
    try:
        yield db
    finally:
        db.close()

# Create tables function
def create_tables():
    Base.metadata.create_all(bind=sync_engine)

# Drop tables function (for testing)
def drop_tables():
    Base.metadata.drop_all(bind=sync_engine)

from sqlalchemy import create_engine, text
from sqlalchemy.orm import DeclarativeBase, sessionmaker

DATABASE_URL = "postgresql+psycopg://postgres:admin@localhost:5432/fastapi_db"

engine = create_engine(DATABASE_URL)


SessionLocal = sessionmaker(
    bind=engine,
    autoflush=False,
    autocommit=False,
)


class Base(DeclarativeBase):
    pass


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


def check_database():
    with engine.connect() as connection:
        result = connection.execute(text("SELECT 1"))
        return result.scalar()


# Разберём:
# - sessionmaker — фабрика для создания сессий.
# - bind=engine — связывает сессии с нашей базой.
# - autoflush=False — отключает автоматическую отправку изменений перед некоторыми запросами.
# - autocommit=False — изменения не сохраняются автоматически, нужен commit().

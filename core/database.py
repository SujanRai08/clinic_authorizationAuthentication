from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, sessionmaker

class Base(DeclarativeBase):
    pass

DATABASE_URL = "sqlite:///./app.db"

engine = create_engine(
    DATABASE_URL,
    echo=True,
    future=True
)

sessionLocal = sessionmaker(
    bind=engine,
    autoflush=False,
    autocommit = False
)
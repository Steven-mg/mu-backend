from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
import os
from dotenv import load_dotenv

load_dotenv()

DATABASE_URI = os.getenv("DATABASE_URI", "mysql+pymysql://steven:stevenc@admin.enlinea.sbs/f58_steven")

if DATABASE_URI.startswith("sqlite"):
    engine = create_engine(DATABASE_URI, connect_args={"check_same_thread": False})
else:
    engine = create_engine(
        DATABASE_URI,
        pool_pre_ping=True,
        pool_recycle=280,
        pool_timeout=60,
        connect_args={
            "charset": "utf8mb4",
            "connect_timeout": 20,
            "read_timeout": 60,
            "write_timeout": 60,
        },
    )

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
import os
from dotenv import load_dotenv
import logging  # ✨ Импортируем logging

load_dotenv()

# Настройка логирования
logging.basicConfig(level=logging.INFO)

# Чтение переменных окружения
DB_HOST = os.getenv("FSTR_DB_HOST")
DB_PORT = os.getenv("FSTR_DB_PORT")
DB_NAME = os.getenv("FSTR_DB_NAME")
DB_USER = os.getenv("FSTR_LOGIN")
DB_PASS = os.getenv("FSTR_PASS")

# Проверка наличия всех переменных окружения
if not all([DB_HOST, DB_PORT, DB_NAME, DB_USER, DB_PASS]):
    logging.error("Не все необходимые переменные окружения установлены!")
    raise ValueError("Необходимо установить все переменные окружения для подключения к базе данных.")

DATABASE_URL = f"postgresql://{DB_USER}:{DB_PASS}@{DB_HOST}:{DB_PORT}/{DB_NAME}"

try:
    engine = create_engine(DATABASE_URL)
except Exception as e:
    logging.error(f"Ошибка подключения к базе данных: {e}")
    raise  # Или обработайте ошибку более подходящим способом

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
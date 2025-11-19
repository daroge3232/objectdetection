from sqlalchemy import create_engine, Column, Integer, String, DateTime, Text
from sqlalchemy.orm import declarative_base, sessionmaker
from datetime import datetime

# --- CONFIGURACIÓN DE CONEXIÓN ---
# Usa tus datos reales: usuario, password, servidor, base de datos
DATABASE_URL = "mssql+pyodbc://usuario:password@SERVIDOR/NOMBRE_BD?driver=ODBC+Driver+17+for+SQL+Server"

# Crear motor y sesión
engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False)

Base = declarative_base()

# --- MODELO DE TABLA ---
class DetectionResult(Base):
    __tablename__ = "detections"

    id = Column(Integer, primary_key=True, index=True)
    original_filename = Column(String(255))
    processed_filename = Column(String(255))
    timestamp = Column(DateTime, default=datetime.utcnow)
    json_data = Column(Text)

# Crear tablas (solo si no existen)
def init_db():
    Base.metadata.create_all(bind=engine)

from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship
from src.connection import Base

class TipoGasto(Base):
    __tablename__ = "Tipo_Gasto"

    id = Column(Integer, primary_key=True, autoincrement=True)
    descricao = Column(String(50), nullable=False)

    registro = relationship("Registro", back_populates="tipo_gasto", cascade="all, delete-orphan")
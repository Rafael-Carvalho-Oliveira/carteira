from sqlalchemy import Column, Integer, Float, Text, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from datetime import datetime
from src.connection import Base

class Registro(Base):
    __tablename__ = "Registro"

    id = Column(Integer, primary_key=True, autoincrement=True)
    dt_hr_gasto = Column(DateTime, default=datetime.now)
    vlr_gasto = Column(Float, nullable=False)
    observacao = Column(Text)

    fk_tipo_gasto = Column(Integer, ForeignKey("Tipo_Gasto.id"))

    tipo_gasto = relationship("TipoGasto", back_populates="registros")
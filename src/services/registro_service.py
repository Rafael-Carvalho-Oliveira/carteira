from sqlalchemy.orm import Session
from src.models.registro_model import Registro
from src.schemas.schema import RegistroCreate


def create(db:Session, registro: RegistroCreate):
    db_registro= Registro(**registro.model_dump())
    db.add(db_registro)
    db.commit()
    db.refresh(db_registro)
    return db_registro

def lista_registro(db:Session):
    return db.query(Registro).all()
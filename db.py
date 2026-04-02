from typing import Optional
from sqlmodel import SQLModel, Field, create_engine, Session

# 🔁 CAMBIA ESTO CUANDO USES RDS
DATABASE_URL = "sqlite:///database.db"
# DATABASE_URL = "postgresql://user:password@host:5432/db"

engine = create_engine(DATABASE_URL, echo=True)


# ===== MODELOS =====

class Usuario(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    nombre: str
    email: str


class Libro(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    titulo: str
    autor: str
    usuario_id: Optional[int] = Field(default=None, foreign_key="usuario.id")


# ===== DB =====

def create_db_and_tables():
    SQLModel.metadata.create_all(engine)


def get_session():
    with Session(engine) as session:
        yield session
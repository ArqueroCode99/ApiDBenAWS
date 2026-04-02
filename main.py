from fastapi import FastAPI, Depends, HTTPException
from sqlmodel import Session, select

from db import create_db_and_tables, get_session, Usuario, Libro

app = FastAPI()


# Crear DB automáticamente
@app.on_event("startup")
def on_startup():
    create_db_and_tables()


@app.get("/")
def root():
    return {"mensaje": "API funcionando 🚀"}


# ===== USUARIOS =====

@app.post("/usuarios")
def crear_usuario(usuario: Usuario, session: Session = Depends(get_session)):
    session.add(usuario)
    session.commit()
    session.refresh(usuario)
    return usuario


@app.get("/usuarios")
def listar_usuarios(session: Session = Depends(get_session)):
    return session.exec(select(Usuario)).all()


# ===== LIBROS =====

@app.post("/libros")
def crear_libro(libro: Libro, session: Session = Depends(get_session)):
    session.add(libro)
    session.commit()
    session.refresh(libro)
    return libro


@app.get("/libros")
def listar_libros(session: Session = Depends(get_session)):
    return session.exec(select(Libro)).all()
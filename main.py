import sqlite3
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class Tarea(BaseModel):
    titulo: str
    completada: bool = False

DB = "tareas.db"

def conectar():
    return sqlite3.connect(DB)

def crear_tabla():
    conexion = conectar()
    conexion.execute("""
        CREATE TABLE IF NOT EXISTS tareas (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            titulo TEXT NOT NULL,
            completada INTEGER NOT NULL
        )
    """)
    conexion.commit()
    conexion.close()

crear_tabla()

@app.get("/tareas")
def listar_tareas():
    conexion = conectar()
    filas = conexion.execute("SELECT id, titulo, completada FROM tareas").fetchall()
    conexion.close()
    return [{"id": f[0], "titulo": f[1], "completada": bool(f[2])} for f in filas]

@app.post("/tareas")
def crear_tarea(tarea: Tarea):
    conexion = conectar()
    cursor = conexion.execute(
        "INSERT INTO tareas (titulo, completada) VALUES (?, ?)",
        (tarea.titulo, tarea.completada),
    )
    conexion.commit()
    conexion.close()
    return {"id": cursor.lastrowid, "titulo": tarea.titulo, "completada": tarea.completada}

@app.get("/")
def inicio():
    return {"mensaje": "Hola, mi API funciona"}
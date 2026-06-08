from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import sqlite3
from typing import Optional, List

app = FastAPI()

# Modelo de dados para validação (Pydantic)
class Item(BaseModel):
    name: str
    date_of_birth: str
    phone: Optional[str] = None
    work: Optional[str] = None

def get_db():
    conn = sqlite3.connect('meu_banco.db')
    conn.row_factory = sqlite3.Row
    return conn

# 1. Listar (Read)
@app.get("/dados", response_model=List[dict])
def get_all():
    conn = get_db()
    data = conn.execute('SELECT * FROM dados_gerais').fetchall()
    conn.close()
    return [dict(row) for row in data]

# 2. Inserir (Create)
@app.post("/dados", status_code=201)
def add(item: Item):
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute(
        'INSERT INTO dados_gerais (name, date_of_birth, phone, work) VALUES (?, ?, ?, ?)',
        (item.name, item.date_of_birth, item.phone, item.work)
    )
    conn.commit()
    conn.close()
    return {"message": "Criado com sucesso"}

# 3. Editar (Update)
@app.put("/dados/{id}")
def update(id: int, item: Item):
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute(
        'UPDATE dados_gerais SET name=?, date_of_birth=?, phone=?, work=? WHERE id=?',
        (item.name, item.date_of_birth, item.phone, item.work, id)
    )
    if cursor.rowcount == 0:
        conn.close()
        raise HTTPException(status_code=404, detail="Item não encontrado")
    conn.commit()
    conn.close()
    return {"message": "Atualizado com sucesso"}

# 4. Excluir (Delete)
@app.delete("/dados/{id}")
def delete(id: int):
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute('DELETE FROM dados_gerais WHERE id=?', (id,))
    if cursor.rowcount == 0:
        conn.close()
        raise HTTPException(status_code=404, detail="Item não encontrado")
    conn.commit()
    conn.close()
    return {"message": "Excluído com sucesso"}

# Para rodar: uvicorn main:app --reload
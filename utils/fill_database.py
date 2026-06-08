import sqlite3
import random
from datetime import datetime, timedelta

# Conexão com o banco
conn = sqlite3.connect("database.db")
cursor = conn.cursor()

# Cria a tabela caso não exista
cursor.execute("""
CREATE TABLE IF NOT EXISTS general_data (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    date_of_birth TEXT NOT NULL,
    phone TEXT,
    work TEXT
)
""")

names = [
    "João Silva", "Maria Oliveira", "Pedro Santos", "Ana Costa",
    "Carlos Souza", "Fernanda Lima", "Lucas Pereira", "Juliana Alves",
    "Rafael Gomes", "Patrícia Rocha", "Bruno Martins", "Camila Ferreira",
    "Eduardo Carvalho", "Larissa Mendes", "Thiago Ribeiro"
]

jobs = [
    "Engenheiro", "Professor", "Médico", "Advogado",
    "Desenvolvedor", "Analista de Sistemas", "Designer",
    "Contador", "Arquiteto", "Eletricista",
    "Mecânico", "Técnico Agrícola", "Administrador"
]

def random_birth_date():
    start_date = datetime(1960, 1, 1)
    end_date = datetime(2005, 12, 31)

    days_between = (end_date - start_date).days
    random_days = random.randint(0, days_between)

    birth_date = start_date + timedelta(days=random_days)

    return birth_date.strftime("%Y-%m-%d")

def random_phone():
    ddd = random.randint(11, 99)
    first = random.randint(90000, 99999)
    second = random.randint(1000, 9999)

    return f"({ddd}) {first}-{second}"

# Quantidade de registros fictícios
for _ in range(100):
    cursor.execute("""
        INSERT INTO general_data (
            name,
            date_of_birth,
            phone,
            work
        )
        VALUES (?, ?, ?, ?)
    """, (
        random.choice(names),
        random_birth_date(),
        random_phone(),
        random.choice(jobs)
    ))

conn.commit()
conn.close()

print("100 registros inseridos com sucesso!")
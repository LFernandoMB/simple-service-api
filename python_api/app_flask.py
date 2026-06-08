from flask import Flask, request, jsonify
import sqlite3

app = Flask(__name__)

def get_db_connection():
    conn = sqlite3.connect('database.db')
    conn.row_factory = sqlite3.Row # Permite acessar colunas pelo nome
    return conn

# 1. Listar (Read)
@app.route('/dados', methods=['GET'])
def get_all():
    conn = get_db_connection()
    data = conn.execute('SELECT * FROM general_data').fetchall()
    conn.close()
    return jsonify([dict(row) for row in data])

# 2. Inserir (Create)
@app.route('/dados', methods=['POST'])
def add():
    new_data = request.json
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('INSERT INTO general_data (name, date_of_birth, phone, work) VALUES (?, ?, ?, ?)',
                   (new_data['name'], new_data['date_of_birth'], new_data['phone'], new_data['work']))
    conn.commit()
    conn.close()
    return jsonify({"message": "Criado com sucesso"}), 201

# 3. Editar (Update)
@app.route('/dados/<int:id>', methods=['PUT'])
def update(id):
    data = request.json
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('UPDATE general_data SET name=?, date_of_birth=?, phone=?, work=? WHERE id=?',
                   (data['name'], data['date_of_birth'], data['phone'], data['work'], id))
    conn.commit()
    conn.close()
    return jsonify({"message": "Atualizado com sucesso"})

# 4. Excluir (Delete)
@app.route('/dados/<int:id>', methods=['DELETE'])
def delete(id):
    conn = get_db_connection()
    conn.execute('DELETE FROM general_data WHERE id=?', (id,))
    conn.commit()
    conn.close()
    return jsonify({"message": "Excluído com sucesso"})

if __name__ == '__main__':
    app.run(debug=True)
    
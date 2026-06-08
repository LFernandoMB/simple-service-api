import sqlite3

def init_db():
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS general_data (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            date_of_birth TEXT NOT NULL,
            phone TEXT,
            work TEXT
        )
    ''')
    conn.commit()
    conn.close()
    print("The 'general_data' table was created successfully.")

if __name__ == "__main__":
    init_db()
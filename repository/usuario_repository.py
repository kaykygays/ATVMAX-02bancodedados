import sqlite3

class UsuarioRepository:
    def __init__(self, db_name="dados_academia.db"):
        self.db_name = db_name
        self._preparar_banco()

    def _preparar_banco(self):
        with sqlite3.connect(self.db_name) as conn:
            cursor = conn.cursor()
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS usuarios (
                    id INTEGER PRIMARY KEY,
                    nome TEXT NOT NULL,
                    email TEXT NOT NULL
                )
            ''')
            # Insere dados se estiver vazio
            cursor.execute('SELECT COUNT(*) FROM usuarios')
            if cursor.fetchone()[0] == 0:
                cursor.execute("INSERT INTO usuarios (id, nome, email) VALUES (1, 'Pedro Henrique', 'pedro@email.com')")
                cursor.execute("INSERT INTO usuarios (id, nome, email) VALUES (2, 'Juliana Costa', 'juliana@email.com')")
            conn.commit()

    def buscar_por_id(self, usuario_id):
        with sqlite3.connect(self.db_name) as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT id, nome, email FROM usuarios WHERE id = ?", (usuario_id,))
            row = cursor.fetchone()
            if row:
                return {"id": row[0], "nome": row[1], "email": row[2]}
        return None
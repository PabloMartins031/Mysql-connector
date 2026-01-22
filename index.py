import sqlite3

#criando banco de dados
conexao =sqlite3.conector("teste.db")

cursor = conexao.cursor()

# cria uma tabela
cursor.execute("""
CREATE TABLE IF NOT EXISTS usuarios (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nome TEXT NOT NULL,
    idade INTEGER
)
""")

# inserir dados
cursor.execute("INSERT INTO usuarios (nome, idade) VALUES (?, ?)", ("Pablo", 30))

conexao.commit()


# consultar dados
cursor.execute("SELECT * FROM usuarios")
print(cursor.fetchall())

conexao.close()
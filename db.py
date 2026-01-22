import mysql.connector

conexao = mysql.connector.connect(
    host="localhost",
    user="root",
    password="sua_senha",
    database="meubanco"
)

cursor = conexao.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS usuarios (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nome VARCHAR(100) NOT NULL,
    idade INT
)
""")

cursor.execute("INSERT INTO usuarios (nome, idade) VALUES (%s, %s)", ("Pablo", 30))

conexao.commit()

cursor.execute("SELECT * FROM usuarios")
print(cursor.fetchall())

conexao.close()

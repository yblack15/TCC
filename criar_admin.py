
import sqlite3
from werkzeug.security import generate_password_hash

conexao = sqlite3.connect('livros.db')

usuario = "admin"
senha = generate_password_hash("123456")

conexao.execute(
    "INSERT INTO usuarios (usuario, senha) VALUES (?, ?)",
    (usuario, senha)
)

conexao.commit()
conexao.close()

print("Administrador cadastrado com sucesso!")

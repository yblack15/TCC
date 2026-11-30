
import sqlite3
from werkzeug.security import generate_password_hash

conexao = sqlite3.connect('livros.db')

usuario = "admin"
senha = generate_password_hash("123456")

conexao.execute(
    "UPDATE usuarios SET senha = ? WHERE usuario = ?",
    (senha, usuario)
)

conexao.commit()
conexao.close()

print("Senha do administrador atualizada!")

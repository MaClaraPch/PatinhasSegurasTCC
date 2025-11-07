# import sqlite3
# conexao = sqlite3.connect('bancoOngAnimais.db')
# cursor = conexao.cursor()
# cursor.execute(''' CREATE TABLE (
#                id_usuario INTEGER PRIMARY KEY AUTOINCREMENT,
#                nome_usuario VARCHAR(100) NOT NULL,
#                data_nascimento_usuario DATE NOT NULL,
#                telefone_usuario VARCHAR(20) NOT NULL,
#                cpf_usuario VARCHAR(20) NOT NULL,
#                email_usuario VARCHAR(120) UNIQUE NOT NULL,
#                senha_usuario VARCHAR(12) NOT NULL
#                )''')
# conexao.commit()
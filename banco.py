import sqlite3

conexao = sqlite3.connect("estoque.db")
cursor = conexao.cursor()

cursor.execute("""
               CREATE TABLE IF NOT EXISTS produto (
               id_produto INTEGER PRIMARY KEY,
               codigo TEXT UNIQUE,
               nome TEXT,
               descricao TEXT,
               preco REAL,
               quantidade_estoque INTEGER
               )
  """)

cursor.execute("""
               CREATE TABLE IF NOT EXISTS usuario(
               id_usuario INTEGER PRIMARY KEY AUTOINCREMENT,
               nome VARCHAR(100),
               login VARCHAR(50) UNIQUE,
               senha_hash VARCHAR(255),
               perfil VARCHAR(20),
               ativo BOOLEAN
              )
  """)

cursor.execute("""
               CREATE TABLE IF NOT EXISTS movimentacao(
               id_movimentacao INTEGER PRIMARY KEY AUTOINCREMENT,
               tipo VARCHAR(10),
               quantidade INTEGER,
               data_hora DATETIME,
               id_usuario INTEGER,
               id_produto INTEGER,
               FOREIGN KEY (id_usuario) REFERENCES usuario(id_usuario),
               FOREIGN KEY (id_produto) REFERENCES produto(id_produto)
              )
  """)

conexao.commit()
conexao.close()
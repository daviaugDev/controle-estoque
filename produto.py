import sqlite3

def  cadastrar_produto():
        conexao = sqlite3.connect("estoque.db")
        cursor = conexao.cursor()

        codigo = input("Código do produto = ")
        nome = input("Nome do produto = ")
        descricao = input("Descrição do produto = ")
        preco = float(input("Preço do produto = "))
        quantidade = int(input("Quantidade em estoque = "))

        cursor.execute("""
                       INSERT INTO produto(
                       codigo,
                       nome,
                       descricao,
                       preco,
                       quantidade_estoque)
                       VALUES(?,?,?,?,?)
                    """, (codigo, nome, descricao, preco, quantidade))
        
        conexao.commit()
        conexao.close()
        print("Produto cadastrado com sucesso!")

def  excluir_produto():
        conexao = sqlite3.connect("estoque.db")
        cursor = conexao.cursor()

        id_produto = input("Qual o id do produto = ")


        cursor.execute("""
                       DELETE FROM produto
                       WHERE id_produto = ?
                       """, (id_produto,))
        
        conexao.commit()
        conexao.close()
        print("Produto excluído com sucesso!")
               


def listar_produto():
        conexao = sqlite3.connect("estoque.db")
        cursor = conexao.cursor()
        
        cursor.execute("SELECT * FROM produto")
        produtos = cursor.fetchall()
        if not produtos:
                print("Nenhum produto cadastrado no estoque")
        for produto in produtos:
                print(produto)

        conexao.close()

#excluir_produto()
#listar_produto()
#cadastrar_produto()
 # Enzo Leonardo Ferreira Gonçalves / Maria Luiza Espigiorin de Oliveira

import sqlite3

conn = sqlite3.connect('loja.db')
cursor = conn.cursor()


class Cliente:
    def __init__(self, id, nome, email):
        self.id = id
        self.nome = nome
        self.email = email

    def __str__(self):
        return f"ID: {self.id} | Nome: {self.nome} | Email: {self.email}"

    def salvar(self, confirmar=True):
        cursor.execute(
            'UPDATE clientes SET nome = ?, email = ? WHERE id = ?',
            (self.nome, self.email, self.id)
        )
        if confirmar:
            conn.commit()


class Produto:
    def __init__(self, id, descricao, preco, quantidade):
        self.id = id
        self.descricao = descricao
        self.preco = preco
        self.quantidade = quantidade

    def __str__(self):
        return (f'ID: {self.id} | Descrição: {self.descricao} | '
                f'Preço: R$ {self.preco:.2f} | Quantidade: {self.quantidade}')

    def salvar(self, confirmar=True):
        cursor.execute(
            'UPDATE produtos SET descricao = ?, preco = ?, quantidade = ? WHERE id = ?',
            (self.descricao, self.preco, self.quantidade, self.id)
        )
        if confirmar:
            conn.commit()


class Venda:
    def __init__(self, id_venda, id_produto, id_cliente, quantidade):
        self.id_venda = id_venda
        self.id_produto = id_produto
        self.id_cliente = id_cliente
        self.quantidade = quantidade

    def __str__(self):
        return (f'ID da venda: {self.id_venda} | Produto: {self.id_produto} | '
                f'Cliente: {self.id_cliente} | Quantidade: {self.quantidade}')

    def salvar(self, confirmar=True):
        cursor.execute(
            'UPDATE vendas SET id_produto = ?, id_cliente = ?, quantidade = ? WHERE id_venda = ?',
            (self.id_produto, self.id_cliente, self.quantidade, self.id_venda)
        )
        if confirmar:
            conn.commit()


def carregar_clientes(cursor):
    cursor.execute("SELECT * FROM clientes")
    clientes = []

    for row in cursor.fetchall():
        cliente = Cliente(row[0], row[1], row[2])
        clientes.append(cliente)

    return clientes


def carregar_produtos(cursor):
    cursor.execute("SELECT * FROM produtos")
    produtos = []

    for row in cursor.fetchall():
        produto = Produto(row[0], row[1], row[2], row[3])
        produtos.append(produto)

    return produtos


def carregar_vendas(cursor):
    cursor.execute("SELECT * FROM vendas")
    vendas = []

    for row in cursor.fetchall():
        venda = Venda(row[0], row[1], row[2], row[3])
        vendas.append(venda)

    return vendas


def registrar_venda(clientes, produtos, vendas):
    id_produto = int(input("Digite o ID do produto: "))
    id_cliente = int(input("Digite o ID do cliente: "))
    quantidade = int(input("Digite a quantidade vendida: "))

    cursor.execute(
        "SELECT * FROM produtos WHERE id = ?",
        (id_produto,)
    )

    produto_encontrado = cursor.fetchone()

    if produto_encontrado is None:
        print("Produto não encontrado.")
        return

    cursor.execute(
        "SELECT * FROM clientes WHERE id = ?",
        (id_cliente,)
    )

    cliente_encontrado = cursor.fetchone()

    if cliente_encontrado is None:
        print("Cliente não encontrado.")
        return

    if quantidade <= 0:
        print("A quantidade deve ser maior que zero.")
        return

    if quantidade > produto_encontrado[3]:
        print("Estoque insuficiente.")
        return

    try:
        cursor.execute(
            "INSERT INTO vendas (id_produto, id_cliente, quantidade) VALUES (?, ?, ?)",
            (id_produto, id_cliente, quantidade)
        )

        id_venda = cursor.lastrowid

        cursor.execute(
            "UPDATE produtos SET quantidade = quantidade - ? WHERE id = ?",
            (quantidade, id_produto)
        )

        conn.commit()

    except sqlite3.Error:
        conn.rollback()
        print("Erro ao registrar a venda.")
        return

    for produto in produtos:
        if produto.id == id_produto:
            produto.quantidade = produto_encontrado[3] - quantidade
            break

    venda = Venda(id_venda, id_produto, id_cliente, quantidade)
    vendas.append(venda)

    print("Venda registrada com sucesso!")


def main():
    clientes = carregar_clientes(cursor)
    produtos = carregar_produtos(cursor)
    vendas = carregar_vendas(cursor)

    while True:
        print('\n=== Menu Principal ===')
        print('1 - Listar todos os produtos')
        print('2 - Listar todos os clientes')
        print('3 - Listar todas as vendas')
        print('4 - Registrar uma venda')
        print('0 - Sair')

        opcao = input('Escolha uma opção: ')

        try:
            if opcao == '1':
                if not produtos:
                    print("Nenhum produto cadastrado.")
                else:
                    print("\nProdutos cadastrados:")
                    print("ID | Descrição | Preço | Quantidade")

                    for produto in produtos:
                        print(produto)

            elif opcao == '2':
                if not clientes:
                    print("Nenhum cliente cadastrado.")
                else:
                    print("\nClientes cadastrados:")
                    print("ID | Nome | Email")

                    for cliente in clientes:
                        print(cliente)

            elif opcao == '3':
                if not vendas:
                    print("Nenhuma venda registrada.")
                else:
                    print("\nVendas registradas:")
                    print("ID da venda | Produto | Cliente | Quantidade")

                    for venda in vendas:
                        print(venda)

            elif opcao == '4':
                registrar_venda(clientes, produtos, vendas)

            elif opcao == '0':
                print("Saindo do programa...")
                break

            else:
                print("Opção inválida. Tente novamente.")

        except ValueError:
            print("Entrada inválida. Certifique-se de digitar números inteiros para IDs e quantidade.")

    conn.close()


if __name__ == '__main__':
    main()

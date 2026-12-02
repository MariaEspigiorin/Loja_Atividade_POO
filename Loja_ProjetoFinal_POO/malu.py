import sqlite3

class Produtos:
    def __init__(self, id, descricao, preco, quantidade):
        self.id = id
        self.descricao = descricao
        self.preco = preco
        self.quantidade = quantidade
    
    def __str__(self):
        return (f'ID: {self.id} | Descrição: {self.descricao} | '
                f'Preço: R$ {self.preco:.2f} | Quantidade: {self.quantidade}')
        
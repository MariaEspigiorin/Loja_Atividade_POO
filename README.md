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
        return f"ID: {self.id} | Nome: {self.nome}, | Email: {self.email}"
    
class Produtos:
    def __init__(self, id, descricao, preco, quantidade):
        self.id = id
        self.descricao = descricao
        self.preco = preco
        self.quantidade = quantidade
    
    def __str__(self):
        return (f'ID: {self.id} | Descrição: {self.descricao} | '
                f'Preço: R$ {self.preco:.2f} | Quantidade: {self.quantidade}')
        
class Venda:
    def __init__(self, id_venda, id_produto, id_cliente, quantidade):
        self.id_venda = id_venda
        self.id_produto = id_produto
        self.id_cliente = id_cliente
        self.quantidade = quantidade

    def __str__(self):
        return (f'ID da venda: {self.id_venda} | Produto: {self.id_produto} | '
                f'Cliente: {self.id_cliente} | Quantidade: {self.quantidade}')

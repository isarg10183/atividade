import pyodbc

def main():
  descricaoproduto = input("descricao do produto: ")
  categoria = input("categoria: ")
  valorcompra = float(input("valor de compra: "))
  valorvenda = float(input("valor de venda: "))
  lucroobtido = valorvenda * 0.20
  print(descricaoproduto)
  print(categoria)
  print(valorcompra)
  print(valorvenda)
  print(lucroobtido)
  conexao = pyodbc.connect('driver={sql server};server=localhost\\sqlexpress;database=banco;trusted_connection=yes;trustservercertificate=yes')
  cursor = conexao.cursor()
  sql = 'insert into tb_produtos (descricao_produto, categoria, valor_compra, lucro_obtido, valor_venda) values (?, ?, ?, ?, ?)'
  cursor.execute(sql, (descricaoproduto, categoria, valorcompra, lucroobtido, valorvenda))
  conexao.commit()
  cursor.close()
  conexao.close()

if __name__ == '__main__':
  main()
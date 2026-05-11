create database banco;
use banco;
create table tb_produtos (
  id_produto int,
  descricao_produto varchar(60),
  categoria varchar(25),
  valor_compra decimal(10,2),
  lucro_obtido decimal(10,2),
  valor_venda decimal(10,2)
)
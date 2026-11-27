-- Criar o banco de dados e a tabela
create database if not exists ecommerce_db;
use ecommerce_db;
create table if not exists usuarios(
	id_usuario int auto_increment primary key,
    visitas int not null,
    tempo_NO_SITE decimal(10, 2) not null,
    itens_no_carrinho int not null,
    valor_compra decimal(10, 2) not null,
    data_registro timestamp default current_timestamp
);
truncate table usuarios;

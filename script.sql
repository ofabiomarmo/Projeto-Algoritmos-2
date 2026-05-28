-- =============================================================
-- Projeto N2 - Banco de Dados, SQL e Menu Interativo
-- Sistema de Controle de Estoque - Casa do Norte
-- Disciplina: Algoritmos e Programação II
-- =============================================================

-- Habilita suporte a chaves estrangeiras no SQLite
PRAGMA foreign_keys = ON;

-- Remove as tabelas se já existirem (facilita reexecução)
DROP TABLE IF EXISTS Produtos;
DROP TABLE IF EXISTS Fornecedores;

-- =============================================================
-- TABELA: Fornecedores
-- Armazena os dados dos fornecedores de produtos da loja
-- =============================================================
CREATE TABLE Fornecedores (
    id_fornecedor INTEGER PRIMARY KEY AUTOINCREMENT,
    nome          TEXT    NOT NULL,
    cidade        TEXT    NOT NULL,
    contato       TEXT    NOT NULL
);

-- =============================================================
-- TABELA: Produtos
-- Armazena os produtos do estoque com referência ao fornecedor
-- =============================================================
CREATE TABLE Produtos (
    id_produto    INTEGER PRIMARY KEY AUTOINCREMENT,
    nome          TEXT    NOT NULL,
    categoria     TEXT    NOT NULL,
    quantidade    INTEGER NOT NULL DEFAULT 0,
    preco_unit    REAL    NOT NULL,
    id_fornecedor INTEGER NOT NULL,
    FOREIGN KEY (id_fornecedor) REFERENCES Fornecedores(id_fornecedor)
);

-- =============================================================
-- INSERÇÃO: Fornecedores (mínimo 5 registros)
-- =============================================================
INSERT INTO Fornecedores (nome, cidade, contato) VALUES
    ('Nordeste Alimentos Ltda',    'Fortaleza - CE',   '(85) 99100-2233'),
    ('Sertão Seco Distribuidora',  'Mossoró - RN',     '(84) 98800-4455'),
    ('Sabor do Agreste ME',        'Caruaru - PE',     '(81) 97700-6677'),
    ('Tradições do Norte EIRELI',  'Teresina - PI',    '(86) 96600-8899'),
    ('Casa Grande Importados',     'São Luís - MA',    '(98) 95500-1122');

-- =============================================================
-- INSERÇÃO: Produtos (mínimo 5 registros)
-- =============================================================
INSERT INTO Produtos (nome, categoria, quantidade, preco_unit, id_fornecedor) VALUES
    ('Carne de Sol',          'Carnes',      50,  28.90, 1),
    ('Feijão Verde',          'Grãos',      120,   7.50, 2),
    ('Paçoca de Amendoim',    'Doces',      200,   3.20, 3),
    ('Rapadura',              'Doces',       80,   5.00, 4),
    ('Queijo Coalho (kg)',    'Laticínios',  40,  45.00, 1),
    ('Tapioca (500g)',        'Farináceos',  90,   8.75, 2),
    ('Cachaça Artesanal',     'Bebidas',     30,  35.00, 5),
    ('Milho Verde em Lata',   'Conservas',  150,   4.50, 3),
    ('Pimenta de Cheiro',     'Temperos',   200,   2.80, 4),
    ('Baião de Dois (kg)',    'Pratos',      25,  22.00, 5);

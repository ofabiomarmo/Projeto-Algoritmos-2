-- ============================================================
-- PROJETO N2 - Sistema de Controle de Estoque - Loja de Roupas
-- Disciplina: Algoritmos e Programação II
-- Banco de Dados: SQLite
-- ============================================================

-- Remove as tabelas caso já existam (para recriar limpo)
DROP TABLE IF EXISTS Produtos;
DROP TABLE IF EXISTS Marcas;

-- ============================================================
-- TABELA 1: Marcas
-- Armazena as marcas dos produtos disponíveis na loja
-- ============================================================
CREATE TABLE Marcas (
    id_marca    INTEGER PRIMARY KEY AUTOINCREMENT,
    nome        TEXT    NOT NULL,
    pais_origem TEXT    NOT NULL,
    segmento    TEXT    NOT NULL  -- Ex: Streetwear, Casual, Premium
);

-- ============================================================
-- TABELA 2: Produtos
-- Armazena as peças do estoque com FK para Marcas
-- ============================================================
CREATE TABLE Produtos (
    id_produto   INTEGER PRIMARY KEY AUTOINCREMENT,
    nome         TEXT    NOT NULL,
    categoria    TEXT    NOT NULL,  -- Ex: Camiseta, Calça, Moletom
    cor          TEXT    NOT NULL,
    modelagem    TEXT    NOT NULL,  -- Ex: Oversized, Slim, Boxy Fit
    gramatura    INTEGER,           -- Gramatura do tecido em g/m²
    tamanho      TEXT    NOT NULL,
    preco        REAL    NOT NULL,
    quantidade   INTEGER NOT NULL DEFAULT 0,
    id_marca     INTEGER NOT NULL,
    FOREIGN KEY (id_marca) REFERENCES Marcas(id_marca)
);

-- ============================================================
-- INSERÇÃO DE DADOS - Marcas (mínimo 5 registros)
-- ============================================================
INSERT INTO Marcas (nome, pais_origem, segmento) VALUES
    ('Vesta Branding',  'Brasil',        'Streetwear Premium'),
    ('Miranty',         'Brasil',        'Casual Contemporâneo'),
    ('Urban Draft',     'Brasil',        'Streetwear'),
    ('Corten Co.',      'Estados Unidos','Premium Basics'),
    ('Haugen',          'Noruega',       'Minimal Escandinavo'),
    ('Alto Giro',       'Brasil',        'Athleisure');

-- ============================================================
-- INSERÇÃO DE DADOS - Produtos (mínimo 5 registros)
-- ============================================================
INSERT INTO Produtos (nome, categoria, cor, modelagem, gramatura, tamanho, preco, quantidade, id_marca) VALUES
    ('Camiseta Oversized Preta',        'Camiseta', 'Preta',    'Oversized',  320, 'G',  129.90, 15, 1),
    ('Camiseta Boxy Fit Cinza Mescla',  'Camiseta', 'Cinza',    'Boxy Fit',   280, 'M',  119.90, 22, 1),
    ('Camiseta Oversized Off-White',    'Camiseta', 'Off-White','Oversized',  300, 'GG', 124.90,  8, 2),
    ('Calça Cargo Verde Militar',       'Calça',    'Verde',    'Cargo',        0, 'M',  259.90, 10, 2),
    ('Moletom Canguru Preto',           'Moletom',  'Preto',    'Regular',    450, 'G',  289.90, 12, 3),
    ('Camiseta Slim Branca',            'Camiseta', 'Branca',   'Slim',       200, 'P',   89.90, 30, 4),
    ('Jaqueta Coach Bege',              'Jaqueta',  'Bege',     'Regular',      0, 'M',  399.90,  6, 4),
    ('Camiseta Minimal Logo Cinza',     'Camiseta', 'Cinza',    'Regular',    260, 'GG',  99.90, 18, 5),
    ('Shorts Moletom Preto',            'Shorts',   'Preto',    'Regular',    380, 'M',  159.90, 14, 5),
    ('Top Cropped Fitness Verde',       'Top',      'Verde',    'Cropped',      0, 'P',   79.90, 25, 6),
    ('Legging Compressão Preta',        'Calça',    'Preta',    'Slim',         0, 'M',  169.90, 20, 6),
    ('Camiseta Boxy Fit Azul Marinho',  'Camiseta', 'Azul',     'Boxy Fit',   300, 'G',  114.90,  9, 3);

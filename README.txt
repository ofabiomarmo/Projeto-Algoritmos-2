================================================================
  PROJETO N2 - BANCO DE DADOS, SQL E MENU INTERATIVO
  Disciplina: Algoritmos e Programação II
================================================================

INTEGRANTES
-----------
  - Fabio
  - Eduardo
  - Heitor

TURMA
-----
  [                    ]

TEMA ESCOLHIDO
--------------
  Sistema de Controle de Estoque para Casa do Norte

LINGUAGEM UTILIZADA
-------------------
  Python (versão recomendada: 3.8 ou superior)

BANCO DE DADOS UTILIZADO
------------------------
  SQLite (biblioteca nativa do Python — não requer instalação)

----------------------------------------------------------------
DESCRIÇÃO DAS TABELAS
----------------------------------------------------------------

  FORNECEDORES
    Armazena os dados dos fornecedores de produtos da loja.
    Campos: id_fornecedor, nome, cidade, contato.

  PRODUTOS
    Armazena todos os produtos do estoque.
    Possui chave estrangeira (id_fornecedor) referenciando a
    tabela Fornecedores, criando o relacionamento entre elas.
    Campos: id_produto, nome, categoria, quantidade,
            preco_unit, id_fornecedor.

----------------------------------------------------------------
DESCRIÇÃO DAS OPÇÕES DO MENU
----------------------------------------------------------------

  [1] Listar todos os produtos e fornecedores
      Exibe uma tabela com todos os produtos cadastrados,
      incluindo categoria, quantidade, preço e fornecedor.
      Utiliza JOIN entre as tabelas Produtos e Fornecedores.

  [2] Buscar produto por nome
      Permite pesquisar um produto digitando o nome ou parte
      dele. Utiliza o comando SQL LIKE para busca parcial e
      exibe também os dados do fornecedor relacionado.

  [3] Mostrar valor total do estoque
      Calcula o valor total em estoque (quantidade x preço)
      agrupado por categoria, além do total geral.
      Utiliza os comandos SQL SUM e GROUP BY.

  [4] Inserir novo produto
      Permite cadastrar um novo produto informando nome,
      categoria, quantidade, preço e fornecedor.
      Utiliza o comando SQL INSERT INTO.

  [0] Sair
      Encerra o sistema.

----------------------------------------------------------------
INSTRUÇÕES PARA EXECUTAR O PROGRAMA
----------------------------------------------------------------

  PRÉ-REQUISITOS:
    - Python 3.8 ou superior instalado na máquina.
    - Os arquivos main.py e script.sql devem estar
      na MESMA pasta.

  PASSO A PASSO:

    1. Abra o terminal (Prompt de Comando, PowerShell ou
       terminal do Linux/Mac).

    2. Navegue até a pasta do projeto:
         cd caminho/para/a/pasta/ProjetoN2

    3. Execute o programa:
         python main.py

    4. Na primeira execução, o sistema criará automaticamente
       o arquivo "estoque.db" com as tabelas e dados de teste.

    5. Nas execuções seguintes, o banco já existirá e será
       usado normalmente.

  OBSERVAÇÃO:
    Caso queira resetar o banco de dados (apagar tudo e
    recomeçar), basta deletar o arquivo "estoque.db" e
    executar o programa novamente.

================================================================
  ESTRUTURA DE ARQUIVOS DO PROJETO
================================================================

  ProjetoN2/
  ├── main.py        -> Aplicação principal com menu interativo
  ├── script.sql     -> Script de criação e população do banco
  ├── README.txt     -> Este arquivo
  └── estoque.db     -> Gerado automaticamente na 1ª execução

================================================================

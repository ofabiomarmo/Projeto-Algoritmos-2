============================================================
  PROJETO N2 - Banco de Dados, SQL e Menu Interativo
  Sistema de Controle de Estoque para Loja de Roupas
============================================================

INTEGRANTES
-----------
  - Fabio de Marmo Silva Filho - 10742615
  - Eduardo Evangelista Covolo - 10738325
  - Heitor Zanelato Almeida - 10741743

TURMA
-----
  - 02G
  _______________________

TEMA ESCOLHIDO
--------------
  Sistema de Controle de Estoque para Loja de Roupas

LINGUAGEM UTILIZADA
-------------------
  Python (versão 3.x)

BANCO DE DADOS UTILIZADO
------------------------
  SQLite (via módulo sqlite3 — já incluso no Python)

------------------------------------------------------------
ESTRUTURA DO BANCO DE DADOS — TABELAS
------------------------------------------------------------

  TABELA: Marcas
  --------------
  Armazena as marcas dos produtos cadastrados na loja.
  Campos: id_marca, nome, pais_origem, segmento.
  Exemplos de registros: Vesta Branding, Miranty, Urban Draft,
  Corten Co., Haugen, Alto Giro.

  TABELA: Produtos
  ----------------
  Armazena as peças disponíveis no estoque.
  Campos: id_produto, nome, categoria, cor, modelagem,
  gramatura, tamanho, preco, quantidade, id_marca.
  A coluna id_marca é uma chave estrangeira que referencia
  a tabela Marcas, criando o relacionamento entre as duas tabelas.
  Exemplos de registros: Camiseta Oversized Preta (320g),
  Camiseta Boxy Fit Cinza Mescla, Calça Cargo Verde Militar.

------------------------------------------------------------
OPÇÕES DO MENU INTERATIVO
------------------------------------------------------------

  [1] Listar todas as roupas e suas marcas
      Exibe todos os produtos cadastrados no estoque em uma
      tabela organizada, mostrando nome, marca, cor, tamanho,
      gramatura, quantidade e preço de cada peça.

  [2] Buscar produto por cor ou modelagem
      Permite ao usuário digitar uma cor (ex: Preta, Cinza)
      ou uma modelagem (ex: Oversized, Boxy Fit) para filtrar
      os produtos correspondentes no banco de dados.

  [3] Mostrar o valor total do estoque
      Calcula e exibe o valor total do estoque agrupado por
      marca (quantidade de modelos, total de peças e valor
      financeiro), além do total geral consolidado.

  [4] Inserir uma nova peça no estoque
      Permite cadastrar um novo produto informando todos os
      dados necessários: nome, categoria, cor, modelagem,
      gramatura, tamanho, preço, quantidade e ID da marca.

  [0] Sair
      Encerra o programa e fecha a conexão com o banco.

------------------------------------------------------------
INSTRUÇÕES PARA EXECUTAR O PROGRAMA
------------------------------------------------------------

  PRÉ-REQUISITO
  -------------
  Ter o Python 3 instalado. Para verificar, abra o terminal
  e execute:
      python --version
  ou
      python3 --version

  ARQUIVOS NECESSÁRIOS
  --------------------
  Mantenha os três arquivos na MESMA pasta:
      main.py
      script.sql
      README.txt

  COMO EXECUTAR
  -------------
  1. Abra o terminal (Prompt de Comando ou PowerShell no
     Windows; Terminal no Linux/macOS).

  2. Navegue até a pasta do projeto. Exemplo:
         cd C:\Users\SeuNome\Downloads\ProjetoN2

  3. Execute o programa com o comando:
         python main.py
     ou, em sistemas que exigem:
         python3 main.py

  4. Na PRIMEIRA execução, o sistema criará automaticamente
     o arquivo "estoque.db" com todas as tabelas e dados
     iniciais a partir do script.sql.

  5. Use os números do menu para navegar entre as opções.

  OBSERVAÇÃO
  ----------
  O arquivo "estoque.db" é gerado automaticamente e não
  precisa ser criado manualmente. Para redefinir o banco
  de dados do zero, basta apagar o arquivo estoque.db e
  executar o programa novamente.

============================================================

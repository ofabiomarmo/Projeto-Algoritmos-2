# =============================================================
# Projeto N2 - Banco de Dados, SQL e Menu Interativo
# Sistema de Controle de Estoque - Casa do Norte
# Disciplina: Algoritmos e Programação II
# Integrantes: Fabio, Eduardo e Heitor
# =============================================================

import sqlite3
import os

# ---------------------------------------------------------------
# CONFIGURAÇÕES
# ---------------------------------------------------------------
NOME_BANCO = "estoque.db"
SCRIPT_SQL = "script.sql"


# ---------------------------------------------------------------
# FUNÇÕES AUXILIARES
# ---------------------------------------------------------------

def limpar_tela():
    """Limpa o terminal para melhorar a visualização do menu."""
    os.system('cls' if os.name == 'nt' else 'clear')


def conectar():
    """Cria e retorna uma conexão com o banco de dados SQLite."""
    conn = sqlite3.connect(NOME_BANCO)
    conn.execute("PRAGMA foreign_keys = ON")
    return conn


def inicializar_banco():
    """
    Cria o banco de dados e executa o script SQL de criação/população
    das tabelas, caso o banco ainda não exista.
    """
    if not os.path.exists(NOME_BANCO):
        print("  [INFO] Banco de dados não encontrado. Criando e populando...")
        try:
            with open(SCRIPT_SQL, "r", encoding="utf-8") as f:
                sql = f.read()
            conn = conectar()
            conn.executescript(sql)
            conn.commit()
            conn.close()
            print("  [OK] Banco de dados criado com sucesso!\n")
        except FileNotFoundError:
            print(f"  [ERRO] Arquivo '{SCRIPT_SQL}' não encontrado.")
            print("  Certifique-se de que script.sql está na mesma pasta que main.py.")
            input("  Pressione ENTER para sair...")
            exit(1)
    else:
        print("  [OK] Banco de dados encontrado.\n")


def cabecalho(titulo):
    """Exibe um cabeçalho padronizado para cada tela."""
    print("=" * 60)
    print(f"  CASA DO NORTE - {titulo.upper()}")
    print("=" * 60)


def pausar():
    """Pausa a execução aguardando o usuário pressionar ENTER."""
    input("\n  Pressione ENTER para voltar ao menu...")


# ---------------------------------------------------------------
# OPÇÃO 1 - Listar todos os produtos com seus fornecedores
# ---------------------------------------------------------------

def listar_produtos():
    """Exibe todos os produtos cadastrados com informações do fornecedor."""
    limpar_tela()
    cabecalho("Lista de Produtos")

    conn = conectar()
    cursor = conn.cursor()

    # JOIN entre Produtos e Fornecedores para trazer o nome do fornecedor
    cursor.execute("""
        SELECT
            p.id_produto,
            p.nome,
            p.categoria,
            p.quantidade,
            p.preco_unit,
            f.nome AS fornecedor
        FROM Produtos p
        INNER JOIN Fornecedores f ON p.id_fornecedor = f.id_fornecedor
        ORDER BY p.categoria, p.nome
    """)
    produtos = cursor.fetchall()
    conn.close()

    if not produtos:
        print("\n  Nenhum produto cadastrado.")
    else:
        # Cabeçalho da tabela
        print(f"\n  {'ID':<4} {'PRODUTO':<24} {'CATEGORIA':<14} {'QTD':>5} {'PREÇO':>9}  {'FORNECEDOR'}")
        print("  " + "-" * 74)
        for p in produtos:
            print(f"  {p[0]:<4} {p[1]:<24} {p[2]:<14} {p[3]:>5} R${p[4]:>8.2f}  {p[5]}")
        print(f"\n  Total de produtos cadastrados: {len(produtos)}")

    pausar()


# ---------------------------------------------------------------
# OPÇÃO 2 - Buscar produto por nome
# ---------------------------------------------------------------

def buscar_produto():
    """Permite buscar produtos pelo nome (busca parcial com LIKE)."""
    limpar_tela()
    cabecalho("Buscar Produto por Nome")

    termo = input("\n  Digite o nome (ou parte) do produto: ").strip()

    if not termo:
        print("\n  [AVISO] Nenhum termo informado.")
        pausar()
        return

    conn = conectar()
    cursor = conn.cursor()

    # Busca parcial usando LIKE — '%termo%' localiza em qualquer posição
    cursor.execute("""
        SELECT
            p.id_produto,
            p.nome,
            p.categoria,
            p.quantidade,
            p.preco_unit,
            f.nome AS fornecedor,
            f.cidade
        FROM Produtos p
        INNER JOIN Fornecedores f ON p.id_fornecedor = f.id_fornecedor
        WHERE p.nome LIKE ?
        ORDER BY p.nome
    """, (f"%{termo}%",))

    resultados = cursor.fetchall()
    conn.close()

    print()
    if not resultados:
        print(f"  Nenhum produto encontrado com o termo '{termo}'.")
    else:
        print(f"  Resultados para '{termo}':\n")
        for r in resultados:
            print(f"  ID         : {r[0]}")
            print(f"  Produto    : {r[1]}")
            print(f"  Categoria  : {r[2]}")
            print(f"  Quantidade : {r[3]} unidades")
            print(f"  Preço Unit.: R$ {r[4]:.2f}")
            print(f"  Fornecedor : {r[5]} ({r[6]})")
            print("  " + "-" * 40)

    pausar()


# ---------------------------------------------------------------
# OPÇÃO 3 - Mostrar o valor total do estoque
# ---------------------------------------------------------------

def valor_total_estoque():
    """Calcula e exibe o valor total do estoque, agrupado por categoria."""
    limpar_tela()
    cabecalho("Valor Total do Estoque")

    conn = conectar()
    cursor = conn.cursor()

    # Valor total por categoria: quantidade * preco_unit
    cursor.execute("""
        SELECT
            categoria,
            SUM(quantidade)                  AS total_itens,
            SUM(quantidade * preco_unit)     AS valor_categoria
        FROM Produtos
        GROUP BY categoria
        ORDER BY valor_categoria DESC
    """)
    por_categoria = cursor.fetchall()

    # Valor total geral do estoque
    cursor.execute("""
        SELECT
            SUM(quantidade)              AS total_itens,
            SUM(quantidade * preco_unit) AS valor_total
        FROM Produtos
    """)
    totais = cursor.fetchone()
    conn.close()

    if not por_categoria:
        print("\n  Nenhum produto no estoque.")
    else:
        print(f"\n  {'CATEGORIA':<20} {'QTD TOTAL':>10}  {'VALOR (R$)':>12}")
        print("  " + "-" * 46)
        for cat in por_categoria:
            print(f"  {cat[0]:<20} {cat[1]:>10}  R$ {cat[2]:>9.2f}")
        print("  " + "=" * 46)
        print(f"  {'TOTAL GERAL':<20} {totais[0]:>10}  R$ {totais[1]:>9.2f}")

    pausar()


# ---------------------------------------------------------------
# OPÇÃO 4 - Inserir um novo produto
# ---------------------------------------------------------------

def inserir_produto():
    """Permite cadastrar um novo produto no estoque."""
    limpar_tela()
    cabecalho("Inserir Novo Produto")

    # Lista os fornecedores disponíveis para o usuário escolher
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("SELECT id_fornecedor, nome, cidade FROM Fornecedores ORDER BY nome")
    fornecedores = cursor.fetchall()

    if not fornecedores:
        print("\n  Nenhum fornecedor cadastrado. Impossível inserir produto.")
        conn.close()
        pausar()
        return

    print("\n  Fornecedores disponíveis:")
    for f in fornecedores:
        print(f"    [{f[0]}] {f[1]} - {f[2]}")

    print()

    try:
        nome       = input("  Nome do produto    : ").strip()
        categoria  = input("  Categoria          : ").strip()
        quantidade = int(input("  Quantidade em estoque: "))
        preco      = float(input("  Preço unitário (R$): ").replace(",", "."))
        id_forn    = int(input("  ID do Fornecedor   : "))

        # Valida se o fornecedor informado existe
        cursor.execute("SELECT id_fornecedor FROM Fornecedores WHERE id_fornecedor = ?", (id_forn,))
        if not cursor.fetchone():
            print(f"\n  [ERRO] Fornecedor com ID {id_forn} não encontrado.")
            conn.close()
            pausar()
            return

        # Insere o novo produto no banco
        cursor.execute("""
            INSERT INTO Produtos (nome, categoria, quantidade, preco_unit, id_fornecedor)
            VALUES (?, ?, ?, ?, ?)
        """, (nome, categoria, quantidade, preco, id_forn))

        conn.commit()
        print(f"\n  [OK] Produto '{nome}' inserido com sucesso! (ID: {cursor.lastrowid})")

    except ValueError:
        print("\n  [ERRO] Valor inválido. Quantidade deve ser inteiro e preço deve ser número.")
    finally:
        conn.close()

    pausar()


# ---------------------------------------------------------------
# MENU PRINCIPAL
# ---------------------------------------------------------------

def menu():
    """Exibe o menu principal em loop até o usuário escolher Sair."""
    while True:
        limpar_tela()
        print("=" * 60)
        print("       CASA DO NORTE - SISTEMA DE CONTROLE DE ESTOQUE")
        print("=" * 60)
        print()
        print("  [1] Listar todos os produtos e fornecedores")
        print("  [2] Buscar produto por nome")
        print("  [3] Mostrar valor total do estoque")
        print("  [4] Inserir novo produto")
        print("  [0] Sair")
        print()
        print("-" * 60)

        opcao = input("  Escolha uma opção: ").strip()

        if opcao == "1":
            listar_produtos()
        elif opcao == "2":
            buscar_produto()
        elif opcao == "3":
            valor_total_estoque()
        elif opcao == "4":
            inserir_produto()
        elif opcao == "0":
            limpar_tela()
            print("\n  Encerrando o sistema... Até logo!\n")
            break
        else:
            print("\n  [AVISO] Opção inválida. Tente novamente.")
            pausar()


# ---------------------------------------------------------------
# PONTO DE ENTRADA
# ---------------------------------------------------------------

if __name__ == "__main__":
    limpar_tela()
    print("=" * 60)
    print("       CASA DO NORTE - INICIALIZANDO SISTEMA...")
    print("=" * 60)
    print()
    inicializar_banco()
    menu()

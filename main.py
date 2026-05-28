# ============================================================
# PROJETO N2 - Sistema de Controle de Estoque - Loja de Roupas
# Disciplina: Algoritmos e Programação II
# Linguagem: Python | Banco de Dados: SQLite
# Integrantes: Fabio, Eduardo e Heitor
# ============================================================

import sqlite3
import os

# ── Constantes ──────────────────────────────────────────────
DB_FILE  = "estoque.db"
SQL_FILE = "script.sql"

LINHA  = "=" * 62
LINHA2 = "-" * 62


# ── Utilitários de exibição ──────────────────────────────────
def cabecalho(titulo: str) -> None:
    """Imprime um cabeçalho formatado para cada seção."""
    print(f"\n{LINHA}")
    print(f"  {titulo}")
    print(LINHA)


def pausar() -> None:
    """Aguarda o usuário pressionar Enter antes de voltar ao menu."""
    print(f"\n{LINHA2}")
    input("  Pressione Enter para voltar ao menu...")


# ── Inicialização do Banco de Dados ──────────────────────────
def inicializar_banco() -> sqlite3.Connection:
    """
    Conecta ao banco SQLite.
    Se o arquivo não existir, executa o script.sql para criar
    as tabelas e inserir os dados iniciais.
    """
    banco_novo = not os.path.exists(DB_FILE)
    conn = sqlite3.connect(DB_FILE)
    conn.row_factory = sqlite3.Row  # permite acessar colunas pelo nome

    if banco_novo:
        print("  [INFO] Banco de dados não encontrado. Criando e populando...")
        try:
            with open(SQL_FILE, "r", encoding="utf-8") as f:
                sql = f.read()
            conn.executescript(sql)
            conn.commit()
            print("  [OK]   Banco de dados criado com sucesso!\n")
        except FileNotFoundError:
            print(f"  [ERRO] Arquivo '{SQL_FILE}' não encontrado!")
            print("         Certifique-se de que script.sql está na mesma pasta.\n")

    return conn


# ════════════════════════════════════════════════════════════
# OPÇÃO 1 — Listar todas as roupas e suas marcas
# ════════════════════════════════════════════════════════════
def listar_produtos(conn: sqlite3.Connection) -> None:
    cabecalho("OPÇÃO 1 — Todos os Produtos em Estoque")

    query = """
        SELECT
            p.id_produto,
            p.nome          AS produto,
            m.nome          AS marca,
            p.categoria,
            p.cor,
            p.modelagem,
            p.tamanho,
            p.gramatura,
            p.preco,
            p.quantidade
        FROM Produtos p
        JOIN Marcas m ON p.id_marca = m.id_marca
        ORDER BY m.nome, p.nome;
    """
    rows = conn.execute(query).fetchall()

    if not rows:
        print("  Nenhum produto cadastrado.")
        pausar()
        return

    # Cabeçalho da tabela
    print(f"  {'ID':<4} {'Produto':<36} {'Marca':<18} {'Cor':<10} "
          f"{'Tam':<5} {'Qtd':>5} {'Preço':>9}")
    print(f"  {LINHA2}")

    for r in rows:
        gram = f" ({r['gramatura']}g)" if r['gramatura'] else ""
        nome_exib = f"{r['produto']}{gram}"
        print(f"  {r['id_produto']:<4} {nome_exib:<36} {r['marca']:<18} "
              f"{r['cor']:<10} {r['tamanho']:<5} {r['quantidade']:>5} "
              f"R$ {r['preco']:>7.2f}")

    print(f"  {LINHA2}")
    print(f"  Total de produtos cadastrados: {len(rows)}")
    pausar()


# ════════════════════════════════════════════════════════════
# OPÇÃO 2 — Buscar produto por cor ou modelagem
# ════════════════════════════════════════════════════════════
def buscar_produto(conn: sqlite3.Connection) -> None:
    cabecalho("OPÇÃO 2 — Buscar Produto por Cor ou Modelagem")

    print("  Exemplos de cores:     Preta, Cinza, Branca, Verde, Azul, Bege")
    print("  Exemplos de modelagem: Oversized, Boxy Fit, Slim, Cargo, Regular")
    print()
    termo = input("  Digite a cor ou modelagem desejada: ").strip()

    if not termo:
        print("  [AVISO] Nenhum termo informado.")
        pausar()
        return

    query = """
        SELECT
            p.nome      AS produto,
            m.nome      AS marca,
            p.cor,
            p.modelagem,
            p.tamanho,
            p.preco,
            p.quantidade
        FROM Produtos p
        JOIN Marcas m ON p.id_marca = m.id_marca
        WHERE p.cor      LIKE ? 
           OR p.modelagem LIKE ?
        ORDER BY p.nome;
    """
    param = f"%{termo}%"
    rows = conn.execute(query, (param, param)).fetchall()

    print(f"\n  Resultados para '{termo}':")
    print(f"  {LINHA2}")

    if not rows:
        print("  Nenhum produto encontrado com esse critério.")
    else:
        print(f"  {'Produto':<36} {'Marca':<18} {'Cor':<10} "
              f"{'Modelagem':<12} {'Tam':<5} {'Qtd':>5} {'Preço':>9}")
        print(f"  {LINHA2}")
        for r in rows:
            print(f"  {r['produto']:<36} {r['marca']:<18} {r['cor']:<10} "
                  f"{r['modelagem']:<12} {r['tamanho']:<5} "
                  f"{r['quantidade']:>5} R$ {r['preco']:>7.2f}")

        print(f"  {LINHA2}")
        print(f"  {len(rows)} produto(s) encontrado(s).")

    pausar()


# ════════════════════════════════════════════════════════════
# OPÇÃO 3 — Mostrar o valor total do estoque
# ════════════════════════════════════════════════════════════
def valor_estoque(conn: sqlite3.Connection) -> None:
    cabecalho("OPÇÃO 3 — Valor Total do Estoque")

    # Resumo por marca
    query_marca = """
        SELECT
            m.nome          AS marca,
            COUNT(p.id_produto)           AS qtd_itens,
            SUM(p.quantidade)             AS total_pecas,
            SUM(p.preco * p.quantidade)   AS valor_total
        FROM Produtos p
        JOIN Marcas m ON p.id_marca = m.id_marca
        GROUP BY m.id_marca
        ORDER BY valor_total DESC;
    """

    # Total geral
    query_total = """
        SELECT
            COUNT(id_produto)             AS total_modelos,
            SUM(quantidade)               AS total_pecas,
            SUM(preco * quantidade)       AS valor_total
        FROM Produtos;
    """

    rows  = conn.execute(query_marca).fetchall()
    total = conn.execute(query_total).fetchone()

    if not rows:
        print("  Nenhum produto cadastrado.")
        pausar()
        return

    print(f"  {'Marca':<22} {'Modelos':>8} {'Peças':>7} {'Valor Total':>14}")
    print(f"  {LINHA2}")

    for r in rows:
        print(f"  {r['marca']:<22} {r['qtd_itens']:>8} "
              f"{r['total_pecas']:>7} R$ {r['valor_total']:>11.2f}")

    print(f"  {LINHA2}")
    print(f"  {'TOTAL GERAL':<22} {total['total_modelos']:>8} "
          f"{total['total_pecas']:>7} R$ {total['valor_total']:>11.2f}")

    pausar()


# ════════════════════════════════════════════════════════════
# OPÇÃO 4 — Inserir uma nova peça no estoque
# ════════════════════════════════════════════════════════════
def inserir_produto(conn: sqlite3.Connection) -> None:
    cabecalho("OPÇÃO 4 — Inserir Nova Peça no Estoque")

    # Exibe marcas disponíveis para o usuário escolher
    marcas = conn.execute("SELECT id_marca, nome FROM Marcas ORDER BY nome;").fetchall()
    print("  Marcas disponíveis:")
    for m in marcas:
        print(f"    [{m['id_marca']}] {m['nome']}")
    print()

    try:
        # Coleta os dados via input com validação básica
        nome      = input("  Nome do produto         : ").strip()
        categoria = input("  Categoria (ex: Camiseta): ").strip()
        cor       = input("  Cor                     : ").strip()
        modelagem = input("  Modelagem (ex: Oversized): ").strip()
        gram_str  = input("  Gramatura em g/m² (0 p/ N/A): ").strip()
        tamanho   = input("  Tamanho (P/M/G/GG)      : ").strip().upper()
        preco_str = input("  Preço (ex: 129.90)      : ").strip().replace(",", ".")
        qtd_str   = input("  Quantidade em estoque   : ").strip()
        marca_str = input("  ID da marca             : ").strip()

        # Validações de tipo numérico
        gramatura  = int(gram_str)   if gram_str  else 0
        preco      = float(preco_str)
        quantidade = int(qtd_str)
        id_marca   = int(marca_str)

        # Verifica se a marca informada existe
        marca_existe = conn.execute(
            "SELECT 1 FROM Marcas WHERE id_marca = ?;", (id_marca,)
        ).fetchone()

        if not marca_existe:
            print(f"\n  [ERRO] Marca com ID {id_marca} não encontrada.")
            pausar()
            return

        if not nome or not categoria or not cor or not modelagem or not tamanho:
            print("\n  [ERRO] Campos de texto não podem estar vazios.")
            pausar()
            return

        if preco <= 0 or quantidade < 0:
            print("\n  [ERRO] Preço deve ser positivo e quantidade não pode ser negativa.")
            pausar()
            return

        # Insere o novo produto
        conn.execute("""
            INSERT INTO Produtos
                (nome, categoria, cor, modelagem, gramatura, tamanho, preco, quantidade, id_marca)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?);
        """, (nome, categoria, cor, modelagem, gramatura, tamanho, preco, quantidade, id_marca))
        conn.commit()

        print(f"\n  [OK] Produto '{nome}' cadastrado com sucesso!")

    except ValueError:
        print("\n  [ERRO] Valor inválido informado. Verifique números e tente novamente.")

    pausar()


# ════════════════════════════════════════════════════════════
# MENU PRINCIPAL
# ════════════════════════════════════════════════════════════
def exibir_menu() -> None:
    """Exibe o menu principal no terminal."""
    print(f"\n{LINHA}")
    print("    SISTEMA DE CONTROLE DE ESTOQUE — LOJA DE ROUPAS")
    print(LINHA)
    print("    [1]  Listar todas as roupas e suas marcas")
    print("    [2]  Buscar produto por cor ou modelagem")
    print("    [3]  Mostrar o valor total do estoque")
    print("    [4]  Inserir uma nova peça no estoque")
    print(f"    {LINHA2}")
    print("    [0]  Sair")
    print(LINHA)


def main() -> None:
    """Função principal: inicializa o banco e executa o loop do menu."""
    os.system("cls" if os.name == "nt" else "clear")
    print(LINHA)
    print("  Inicializando sistema...")

    conn = inicializar_banco()

    # ── Loop principal do menu interativo ──
    while True:
        exibir_menu()
        opcao = input("  Escolha uma opção: ").strip()

        if opcao == "1":
            listar_produtos(conn)
        elif opcao == "2":
            buscar_produto(conn)
        elif opcao == "3":
            valor_estoque(conn)
        elif opcao == "4":
            inserir_produto(conn)
        elif opcao == "0":
            print(f"\n{LINHA}")
            print("  Encerrando o sistema. Até logo!")
            print(LINHA)
            conn.close()
            break
        else:
            print("\n  [AVISO] Opção inválida. Digite um número de 0 a 4.")


# ── Ponto de entrada ─────────────────────────────────────────
if __name__ == "__main__":
    main()

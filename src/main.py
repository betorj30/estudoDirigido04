"""
Módulo de execução principal com menu interativo para operações CRUD em
Equipamentos/Garantias e Lojas.
"""
from database import Database
from models.equipamento import Equipamento
from models.garantia import Garantia
from models.loja import Loja
from datetime import date, datetime
from typing import List, Tuple
from dateutil.relativedelta import relativedelta
import sys

# Definindo um ID de usuário padrão para todas as operações
# Em um sistema real, este ID viria de um login.
ID_USUARIO_PADRAO = 1 

# --- FUNÇÕES AUXILIARES DE LEITURA (READ) ---

def listar_lojas(db: Database, exibir_apenas_ids=False) -> List[Tuple]:
    """ Retorna e lista todas as lojas cadastradas. """
    query = "SELECT id_loja, nome_loja, cnpj_loja, email_loja FROM lojas ORDER BY nome_loja;"
    lojas = db.executar_consulta(query)
    
    if not lojas:
        print("Nenhuma loja cadastrada.")
        return []
    
    if not exibir_apenas_ids:
        print("\n\n-- LISTA DE LOJAS --")
        for id_loja, nome, cnpj, email in lojas:
            print(f"[ID: {id_loja}] {nome} | CNPJ: {cnpj} | Email: {email}")
    
    return lojas

def listar_equipamentos(db: Database) -> List[Tuple]:
    """ Lista todos os equipamentos com suas garantias. """
    query = """
    SELECT 
        e.id_equipamento, e.produto, e.dt_compra, e.numero_serie,
        g.dt_final, l.nome_loja
    FROM equipamentos e
    JOIN garantias g ON e.id_equipamento = g.id_equipamento
    JOIN lojas l ON e.id_loja = l.id_loja
    ORDER BY e.dt_compra DESC;
    """
    resultados = db.executar_consulta(query)
    
    print("\n\n-- LISTA DE EQUIPAMENTOS --")
    if not resultados:
        print("Nenhum equipamento cadastrado.")
        return []
        
    for i, row in enumerate(resultados, 1):
        id_equipamento, produto, dt_compra, serie, dt_final, loja = row
        # Cria um objeto Garantia temporário para usar a lógica de status
        garantia_temp = Garantia(0, dt_compra, dt_final, '', 0) 
        status = garantia_temp.get_status()
        
        print(f"{i}. [ID: {id_equipamento}] {produto} (S/N: {serie})")
        print(f"   Loja: {loja} | Compra: {dt_compra.strftime('%d/%m/%Y')} | Vencimento: {dt_final.strftime('%d/%m/%Y')} | Status: {status}")
    
    return resultados

# --- CRUD LOJAS ---

def criar_loja(db: Database):
    """ CREATE: Solicita dados e insere uma nova loja. """
    print("\n\n-- CADASTRO DE NOVA LOJA --")
    try:
        nome = input("Nome da Loja: ")
        cnpj = input("CNPJ da Loja (Único): ")
        email = input("Email da Loja: ")
        endereco = input("Endereço da Loja: ")

    except Exception as e:
        print(f"❌ Erro ao processar dados de entrada: {e}")
        return

    query = """
    INSERT INTO lojas (nome_loja, cnpj_loja, email_loja, endereco_loja, id_usuario)
    VALUES (%s, %s, %s, %s, %s);
    """
    
    if db.executar_modificacao(query, (nome, cnpj, email, endereco, ID_USUARIO_PADRAO)):
        print(f"✅ Sucesso! Loja '{nome}' cadastrada.")
    else:
        print("❌ Falha ao cadastrar a loja (Verifique a unicidade do CNPJ).")

def atualizar_loja(db: Database):
    """ UPDATE: Atualiza os dados de uma loja existente. """
    print("\n\n-- ATUALIZAR DADOS DA LOJA --")
    listar_lojas(db)
    
    try:
        id_loja = int(input("\nDigite o ID da LOJA a ser atualizada: "))
        novo_email = input("Novo Email da Loja: ")
        novo_endereco = input("Novo Endereço da Loja: ")
    except ValueError:
        print("❌ Entrada inválida. ID deve ser um número inteiro.")
        return

    query = """
    UPDATE lojas 
    SET email_loja = %s, endereco_loja = %s
    WHERE id_loja = %s;
    """
    if db.executar_modificacao(query, (novo_email, novo_endereco, id_loja)):
        print(f"✅ Sucesso! Dados da Loja ID {id_loja} atualizados.")
    else:
        print(f"❌ Falha ao atualizar a loja. O ID {id_loja} existe?")

def deletar_loja(db: Database):
    """ DELETE: Deleta uma loja. Restringido por FK se houver equipamentos. """
    print("\n\n-- DELETAR LOJA --")
    listar_lojas(db)
    
    try:
        id_loja = int(input("\nDigite o ID da LOJA que deseja DELETAR: "))
    except ValueError:
        print("❌ Entrada inválida. ID deve ser um número inteiro.")
        return

    query = "DELETE FROM lojas WHERE id_loja = %s;"
    
    if db.executar_modificacao(query, (id_loja,)):
        print(f"✅ Sucesso! Loja ID {id_loja} deletada.")
    else:
        print(f"❌ Falha ao deletar a loja ID {id_loja}. Provavelmente, há EQUIPAMENTOS vinculados a esta loja (Restrição ON DELETE RESTRICT).")
        print("   Apague os equipamentos primeiro.")

# --- CRUD EQUIPAMENTO/GARANTIA (Reutilizado do passo anterior) ---

def criar_equipamento_e_garantia(db: Database):
    """ CREATE: Insere um novo equipamento e sua garantia, exigindo um ID de loja válido. """
    print("\n\n-- CADASTRO DE NOVO EQUIPAMENTO --")
    
    lojas = listar_lojas(db, exibir_apenas_ids=True)
    if not lojas:
        print("❌ É necessário cadastrar pelo menos uma loja primeiro.")
        return

    print("\nLojas disponíveis:")
    for id_loja, nome, _, _ in lojas:
        print(f"  [ID: {id_loja}] {nome}")
    
    try:
        produto = input("Nome do Produto: ")
        serie = input("Número de Série (Único): ")
        preco = float(input("Preço de Compra: "))
        id_loja = int(input("ID da Loja onde foi comprado: "))
        data_compra_str = input("Data de Compra (AAAA-MM-DD): ")
        data_compra = datetime.strptime(data_compra_str, '%Y-%m-%d').date()
        
        tempo_garantia = int(input("Duração da Garantia (meses, ex: 12): "))
        # Lógica de negócio: Cálculo da Data Final usando relativedelta
        data_final = data_compra + relativedelta(months=tempo_garantia)

    except (ValueError, IndexError):
        print("❌ Entrada inválida. Verifique o formato do preço, datas e IDs.")
        return
    except Exception as e:
        print(f"❌ Erro ao processar dados de entrada: {e}")
        return

    # A transação é gerenciada pelo cursor para garantir atomicidade de Equipamento + Garantia
    cur = db.conn.cursor()
    try:
        # 1. Inserir Equipamento
        eq_query = """
        INSERT INTO equipamentos (produto, dt_compra, preco, id_loja, id_usuario, numero_serie)
        VALUES (%s, %s, %s, %s, %s, %s) RETURNING id_equipamento;
        """
        cur.execute(eq_query, (produto, data_compra, preco, id_loja, ID_USUARIO_PADRAO, serie))
        id_novo_equipamento = cur.fetchone()[0]
        
        # 2. Inserir Garantia
        gar_query = """
        INSERT INTO garantias (id_equipamento, dt_inicio, dt_final, tipo_garantia, id_usuario)
        VALUES (%s, %s, %s, %s, %s);
        """
        cur.execute(gar_query, (id_novo_equipamento, data_compra, data_final, 'NORMAL', ID_USUARIO_PADRAO))
        db.conn.commit()
        print(f"✅ Sucesso! Equipamento ID {id_novo_equipamento} e Garantia cadastrados. Vence em: {data_final.strftime('%d/%m/%Y')}")

    except Exception as e:
        db.conn.rollback()
        print(f"❌ Erro ao tentar inserir no banco (Verifique a unicidade ou ID de Loja): {e}")
    finally:
        cur.close()

def atualizar_garantia(db: Database):
    """ UPDATE: Atualiza a data de vencimento de uma garantia existente. """
    print("\n\n-- ATUALIZAR GARANTIA --")
    listar_equipamentos(db)
    
    try:
        id_equipamento = int(input("\nDigite o ID do EQUIPAMENTO cuja garantia será atualizada: "))
        nova_data_final_str = input("Nova Data Final da Garantia (AAAA-MM-DD): ")
        nova_data_final = datetime.strptime(nova_data_final_str, '%Y-%m-%d').date()

    except ValueError:
        print("❌ Entrada inválida.")
        return
    
    query = """
    UPDATE garantias 
    SET dt_final = %s
    WHERE id_equipamento = %s;
    """
    if db.executar_modificacao(query, (nova_data_final, id_equipamento)):
        print(f"✅ Sucesso! Garantia do Equipamento ID {id_equipamento} atualizada para {nova_data_final.strftime('%d/%m/%Y')}.")
    else:
        print("❌ Falha ao atualizar a garantia. O ID do equipamento existe?")


def deletar_equipamento(db: Database):
    """ DELETE: Deleta um equipamento e a garantia associada (CASCADE). """
    print("\n\n-- DELETAR EQUIPAMENTO --")
    listar_equipamentos(db)
    
    try:
        id_equipamento = int(input("\nDigite o ID do EQUIPAMENTO que deseja DELETAR: "))
    except ValueError:
        print("❌ Entrada inválida. ID deve ser um número inteiro.")
        return

    query = "DELETE FROM equipamentos WHERE id_equipamento = %s;"
    
    # A Garantia e Documentos têm ON DELETE CASCADE e serão deletados automaticamente.
    if db.executar_modificacao(query, (id_equipamento,)):
        print(f"✅ Sucesso! Equipamento ID {id_equipamento} deletado (Garantia e Documentos associados também foram excluídos via CASCADE).")
    else:
        print(f"❌ Falha ao deletar o equipamento ID {id_equipamento}.")


# --- FUNÇÃO PRINCIPAL DE EXECUÇÃO ---

def exibir_menu():
    """ Exibe o menu principal de operações. """
    print("\n" + "="*60)
    print("      SISTEMA DE GESTÃO DE GARANTIAS (CRUD COMPLETO)")
    print("="*60)
    print("--- Operações de Equipamento/Garantia ---")
    print("1. [CREATE] Cadastrar Novo Equipamento e Garantia")
    print("2. [READ] Listar Todos os Equipamentos e Status")
    print("3. [UPDATE] Atualizar Data de Vencimento da Garantia")
    print("4. [DELETE] Deletar Equipamento")
    print("\n--- Operações de Loja ---")
    print("5. [CREATE] Cadastrar Nova Loja")
    print("6. [READ] Listar Todas as Lojas")
    print("7. [UPDATE] Atualizar Dados da Loja")
    print("8. [DELETE] Deletar Loja (Restrito por Equipamentos)")
    print("\n9. Sair")
    print("-" * 60)


if __name__ == "__main__":
    
    db = Database()
    if not db.conn:
        print("Saindo da aplicação.")
        sys.exit(1)
    
    while True:
        exibir_menu()
        escolha = input("Escolha uma opção: ")
        
        if escolha == '1':
            criar_equipamento_e_garantia(db)
        elif escolha == '2':
            listar_equipamentos(db)
        elif escolha == '3':
            atualizar_garantia(db)
        elif escolha == '4':
            deletar_equipamento(db)
        elif escolha == '5':
            criar_loja(db)
        elif escolha == '6':
            listar_lojas(db)
        elif escolha == '7':
            atualizar_loja(db)
        elif escolha == '8':
            deletar_loja(db)
        elif escolha == '9':
            break
        else:
            print("Opção inválida. Tente novamente.")
    
    # Teste de Software Simples (Assert - Leitura)
    print("\n🔬 Teste de Software Simples (Assert):")
    resultados_eq = db.executar_consulta("SELECT id_equipamento FROM equipamentos;")
    resultados_lj = db.executar_consulta("SELECT id_loja FROM lojas;")
    try:
        assert len(resultados_eq) > 0 and len(resultados_lj) > 0, "As consultas não retornaram resultados válidos (tabelas vazias)."
        print(f"Sucesso! Tabelas de equipamentos ({len(resultados_eq)} regs.) e lojas ({len(resultados_lj)} regs.) não estão vazias.")
    except AssertionError as e:
        print(f"❌ Falha no Teste: {e}")

    db.fechar_conexao()
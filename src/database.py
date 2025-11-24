"""
Módulo para a classe Database.
Responsável pela conexão com o PostgreSQL e execução de consultas (Camada de Persistência).
"""
import psycopg2
from typing import List, Tuple
from dotenv import load_dotenv 
import os 

# Carrega as variáveis de ambiente do arquivo .env
load_dotenv()

class Database:
    """
    Gerencia a conexão e as operações com o banco de dados PostgreSQL, 
    suportando consultas de leitura (SELECT) e modificação (INSERT, UPDATE, DELETE).
    """
    def __init__(self):
        """
        Estabelece a conexão com o banco de dados 'app_garantia'.
        """
        try:
            self.conn = psycopg2.connect(
                dbname=os.getenv("DB_NAME", "app_garantia"),
                user=os.getenv("DB_USER", "postgres"),
                password=os.getenv("DB_PASSWORD", "sua_senha_secreta_aqui"),
                host=os.getenv("DB_HOST", "localhost"),
                port=os.getenv("DB_PORT", "5432")
            )
            # Desabilitar autocommit para que as modificações sejam confirmadas explicitamente
            self.conn.autocommit = False 
        except Exception as e:
            print("❌ Erro ao conectar ao banco de dados. Verifique o .env e o servidor PostgreSQL.")
            print(e)
            self.conn = None

    def executar_consulta(self, query: str, params: Tuple = None) -> List[Tuple]:
        """
        Executa uma consulta SQL (SELECT) e retorna os resultados.
        :return: Lista de tuplas com os resultados.
        """
        if not self.conn: return []

        cur = None
        try:
            cur = self.conn.cursor()
            cur.execute(query, params)
            return cur.fetchall()
        except Exception as e:
            print(f"❌ Erro na consulta de leitura: {e}")
            return []
        finally:
            if cur: cur.close()
    
    def executar_modificacao(self, query: str, params: Tuple = None) -> bool:
        """
        Executa uma consulta SQL de modificação (INSERT, UPDATE, DELETE).
        :return: True se a operação foi bem-sucedida, False caso contrário.
        """
        if not self.conn: return False

        cur = None
        try:
            cur = self.conn.cursor()
            cur.execute(query, params)
            self.conn.commit() # Confirma a transação
            return True
        except Exception as e:
            print(f"❌ Erro na modificação: {e}")
            self.conn.rollback() # Desfaz em caso de erro
            return False
        finally:
            if cur: cur.close()

    def fechar_conexao(self):
        """
        Fecha a conexão com o banco de dados.
        """
        if self.conn:
            self.conn.close()
            print("\nConexão com o banco fechada.")
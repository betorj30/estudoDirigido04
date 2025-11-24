# 🛡️ Sistema de Controle de Garantia de Equipamentos (ED005)

## Contexto
[cite_start]Este projeto visa construir um módulo de gestão de garantias de equipamentos, resolvendo o problema da perda de notas fiscais e certificados[cite: 8, 9]. [cite_start]O foco é o domínio da **Camada de Dados (PostgreSQL)** e da **Camada de Lógica de Negócio (POO)**[cite: 10], preparando o terreno para uma futura aplicação web.

| Detalhe | Valor |
| :--- | :--- |
| **Banco de Dados** | [cite_start]PostgreSQL (Manipulado via DBeaver) [cite: 5] |
| **Linguagem** | [cite_start]Python 3.x [cite: 5] com `psycopg2` e `python-dateutil` |
| **Padrão** | [cite_start]Base para o Modelo-View-Controller (MVC) [cite: 126, 127, 128, 129] |
| **Funcionalidade** | [cite_start]CRUD completo em Loja e Equipamento/Garantia  |

---

## [cite_start]💻 Estrutura do Repositório (ed005_garantia_nomeAluno) [cite: 22]

[cite_start]O projeto segue a estrutura recomendada pelo Estudo Dirigido[cite: 23]:

---

## 4.1 Modelo Lógico - Concepção e Justificativa [cite: 42]

O modelo implementado é uma expansão do requisito mínimo, focando na rastreabilidade e integridade dos dados, conforme o diagrama lógico anexado (modelo_logico.png).

### 1. Entidades Principais e Atributos [cite: 43, 44]

| Entidade | Atributo Chave | Restrições Relevantes |
| :--- | :--- | :--- |
| **USUARIOS** | `id_usuario` (PK) | `email` e `cpf` UNIQUE [cite: 167] |
| **LOJAS** | `id_loja` (PK) | `cnpj_loja` UNIQUE [cite: 158, 160] |
| **EQUIPAMENTOS** | `id_equipamento` (PK) | `numero_serie` UNIQUE, `dt_compra` e `preco` NOT NULL [cite: 171, 173, 177] |
| **GARANTIAS** | `id_garantia` (PK) | `dt_inicio`, `dt_final` NOT NULL [cite: 190, 191, 192] |
| **DOCUMENTOS** | `id_documento` (PK) | `url` NOT NULL [cite: 198, 199] |

### 3. Relações Criadas (Justificativa Técnica) [cite: 47]

* **USUARIOS 1:N (TODAS AS OUTRAS):** O `id_usuario` é uma FK em todas as tabelas, garantindo a **rastreabilidade** de quem criou cada registro[cite: 164, 181, 195, 203].
* **LOJAS 1:N EQUIPAMENTOS:** Uma **Loja** pode vender **vários Equipamentos**, mas cada Equipamento é comprado em uma Loja[cite: 47, 179].
* **EQUIPAMENTOS 1:1 GARANTIAS:** Um **Equipamento** possui **uma única Garantia** principal. O `id_equipamento` na tabela `garantias` possui restrição `UNIQUE`[cite: 194].

### Reflexão: Diferença entre Modelos [cite: 48]

* **Conceitual:** Visão de alto nível, focada nos conceitos e relacionamentos do mundo real (Ex: Diagrama de Entidade-Relacionamento).
* **Lógico:** Tradução do Conceitual para um modelo suportado por um SGBD (Relacional), definindo entidades, atributos e chaves, **independente da tecnologia**.
* **Físico:** A implementação concreta no SGBD específico (**PostgreSQL**), definindo tipos de dados (`VARCHAR(255)`), tabelas e restrições de integridade (`ON DELETE CASCADE`).

---

## 4.2 Modelo Físico - Implementação e Integridade [cite: 50]

O script `schema.sql` implementa o modelo físico, utilizando as seguintes restrições: [cite: 56]

* **`NOT NULL` e `CHECK (preco > 0)`:** Garantem que os dados críticos sejam preenchidos e válidos.
* **`UNIQUE`:** Usado em `cnpj_loja` e `numero_serie` para evitar duplicidade.

### Atividade Investigativa: Uso de ON DELETE CASCADE [cite: 59]

* **ON DELETE CASCADE:** Se o registro pai for deletado, os registros filhos são excluídos automaticamente[cite: 59].
    * **Onde é útil:** Na relação **Equipamentos $\rightarrow$ Garantias** e **Equipamentos $\rightarrow$ Documentos**, pois a garantia e os documentos perdem o sentido se o equipamento não existir.
* **ON DELETE RESTRICT (ou NO ACTION):** Impede a exclusão do registro pai se ainda existirem registros filhos relacionados.
    * **Onde é útil:** Na relação **Lojas $\rightarrow$ Equipamentos** e **Usuarios $\rightarrow$ Lojas/Equipamentos**. Isso é vital para **rastreabilidade**, pois impede que se apague uma Loja ou um Usuário que ainda tenha Equipamentos vinculados.

---

## 4.3 Consultas SQL Analíticas [cite: 60, 61]

As consultas foram construídas para rodarem no PostgreSQL e seriam usadas para relatórios ou alertas na aplicação[cite: 66].

### 1. Equipamentos Vinculados a Cada Loja [cite: 62]

```sql
SELECT
    l.nome_loja, e.produto, e.numero_serie, e.dt_compra
FROM
    lojas l
JOIN
    equipamentos e ON l.id_loja = e.id_loja
ORDER BY l.nome_loja, e.dt_compra;
-- Uso: Relatório de patrimônio categorizado por fornecedor.

### Garantias Vencidas nos Próximos 30 Dias

SELECT
    e.produto, l.nome_loja, g.dt_final AS data_vencimento
FROM
    equipamentos e
JOIN
    garantias g ON e.id_equipamento = g.id_equipamento
JOIN
    lojas l ON e.id_loja = l.id_loja
WHERE
    g.dt_final BETWEEN CURRENT_DATE AND CURRENT_DATE + INTERVAL '30 days'
ORDER BY data_vencimento;
-- Uso: Geração de alertas automáticos para o usuário.

### Loja com o Maior Número de Garantias Vencidas

SELECT
    l.nome_loja, COUNT(g.id_garantia) AS garantias_vencidas_count
FROM
    lojas l
JOIN
    equipamentos e ON l.id_loja = e.id_loja
JOIN
    garantias g ON e.id_equipamento = g.id_equipamento
WHERE
    g.dt_final < CURRENT_DATE
GROUP BY l.nome_loja
ORDER BY garantias_vencidas_count DESC
LIMIT 1;
-- Uso: Relatório gerencial para identificar fornecedores com equipamentos de menor durabilidade de garantia.

### Tempo Médio de Garantia por Loja (Dias)

SELECT
    l.nome_loja,
    ROUND(AVG(EXTRACT(DAY FROM (g.dt_final - g.dt_inicio)))) AS tempo_medio_garantia_dias
FROM
    lojas l
JOIN
    equipamentos e ON l.id_loja = e.id_loja
JOIN
    garantias g ON e.id_equipamento = g.id_equipamento
GROUP BY l.nome_loja
ORDER BY tempo_medio_garantia_dias DESC;
-- Uso: Análise comparativa para auxiliar na decisão de compra futura.

4.4 POO - Representação das Entidades em Python 🐍 

Esta seção descreve a Camada de Lógica de Negócio do projeto, implementada em Python na pasta src/models/. As classes realizam o Mapeamento Objeto-Relacional (MOR), traduzindo as entidades do banco de dados (Modelo Relacional) para objetos Python (Programação Orientada a Objetos - POO).

O src/main.py utiliza essas classes para transformar as tuplas retornadas pelo banco em objetos, permitindo a execução de lógica de negócio e o gerenciamento do CRUD completo.

Estrutura das Classes: 

Cada classe modela uma tabela do banco, contendo:

O Construtor (__init__): Para receber e inicializar os atributos correspondentes às colunas.

O Método de Exibição (__str__): Para retornar uma representação do objeto em formato legível no console.

Classes Implementadas e Lógica de Negócio:
Usuario (src/models/usuario.py)

Objetivo: Rastreia o usuário responsável pelo cadastro de outros registros na aplicação (Lojas, Equipamentos, etc.).

Loja (src/models/loja.py)

Objetivo: Representa a entidade de fornecimento, crucial para o relacionamento 1:N com Equipamento.

Funcionalidade CRUD: Possui operações dedicadas no main.py para Cadastrar, Listar, Atualizar e Deletar.

Equipamento (src/models/equipamento.py)

Objetivo: Representa o item físico cujo controle de garantia é o foco do sistema.

Relação: Vinculado à Loja (FK) e à Garantia (1:1).

Garantia (src/models/garantia.py)

Objetivo: Contém os termos e datas de início/fim da cobertura.

Lógica de Negócio Central: Implementa o método get_status(). Este método calcula o status da garantia em relação à data atual (date.today()) e retorna: 

VENCIDA: Se a data final (dt_final) for passada.

ALERTA: Se o vencimento ocorrer nos próximos 30 dias.

ATIVA: Se estiver dentro do período de cobertura.

Documento (src/models/documento.py)

Objetivo: Armazena referências aos documentos de suporte (Nota Fiscal, Termo PDF).

4.5 Camada de Persistência - Conexão e CRUD Completo 

O projeto implementa uma camada de persistência robusta através do src/database.py , que utiliza a biblioteca psycopg2  e variáveis de ambiente (.env).


O src/main.py funciona como o Controller da aplicação, apresentando um menu interativo que permite ao usuário realizar o CRUD completo (Create, Read, Update, Delete) sobre as entidades Equipamentos/Garantias e Lojas.

O método executar_modificacao() no database.py é crucial, pois:

Executa comandos de modificação (INSERT, UPDATE, DELETE).

Garante a integridade transacional utilizando conn.commit() (em caso de sucesso) e conn.rollback() (em caso de erro), evitando dados inconsistentes.

Testes de Software 

Ao final da execução do main.py, um teste simples com assert  verifica se as tabelas principais (equipamentos e lojas) possuem registros, garantindo que a conexão e a consulta inicial funcionam corretamente.

4.6 Reflexão Pessoal (Resumo) 

O que aprendi neste estudo?  Aprofundei o uso de restrições de integridade no PostgreSQL e a implementação do CRUD com gerenciamento transacional (commit/rollback) no Python, um conceito fundamental para segurança de dados.

Que erros enfrentei e como resolvi?  O desafio foi garantir a atomicidade do cadastro de Equipamento + Garantia. Resolvi isso utilizando um cursor com a cláusula RETURNING id_equipamento na inserção do equipamento para recuperar a PK e usá-la imediatamente na inserção da garantia, tudo dentro de uma única transação de commit/rollback.

Como este exercício se conecta ao projeto integrador? Este exercício construiu a Camada de Dados (Model) e a Camada de Lógica de Negócio (Controller/Model Lógico). As funções de CRUD no main.py são candidatas ideais para se tornarem endpoints de uma API REST (ex: POST /lojas), formando o backend essencial para a aplicação web futura.

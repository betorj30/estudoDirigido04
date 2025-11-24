-- Criação do banco de dados (Apenas se o DBeaver não o fizer automaticamente)
CREATE DATABASE app_garantia
    WITH OWNER = postgres
    ENCODING = 'UTF8';

-- Conectar ao banco 'app_garantia' antes de executar as tabelas.

-- Tabela USUARIO (Pai de todos)
CREATE TABLE IF NOT EXISTS usuarios (
    id_usuario SERIAL PRIMARY KEY,
    nome VARCHAR(200) NOT NULL,
    email VARCHAR(200) UNIQUE NOT NULL, -- Email deve ser único
    cpf VARCHAR(14) UNIQUE NOT NULL,
    telefone VARCHAR(25),
    senha TEXT NOT NULL,
    status SMALLINT DEFAULT 1
);

-- Tabela LOJAS
CREATE TABLE IF NOT EXISTS lojas (
    id_loja SERIAL PRIMARY KEY,
    nome_loja VARCHAR(255) NOT NULL,
    cnpj_loja VARCHAR(20) UNIQUE NOT NULL,
    endereco_loja VARCHAR(255),
    telefone_loja VARCHAR(25),
    email_loja VARCHAR(255),
    id_usuario INTEGER NOT NULL,
    status_loja SMALLINT DEFAULT 1,
    -- Restrição: Não pode deletar usuário que cadastrou lojas.
    FOREIGN KEY (id_usuario) REFERENCES usuarios (id_usuario) ON DELETE RESTRICT
);

-- Tabela EQUIPAMENTOS
CREATE TABLE IF NOT EXISTS equipamentos (
    id_equipamento SERIAL PRIMARY KEY,
    produto VARCHAR(150) NOT NULL,
    marca VARCHAR(100),
    modelo VARCHAR(100),
    numero_serie VARCHAR(100) UNIQUE, -- Número de série único
    dt_compra DATE NOT NULL,
    preco NUMERIC(10, 2) NOT NULL CHECK (preco > 0),
    id_loja INTEGER NOT NULL,
    id_usuario INTEGER NOT NULL,
    status SMALLINT DEFAULT 1,
    -- Restrições:
    FOREIGN KEY (id_loja) REFERENCES lojas (id_loja) ON DELETE RESTRICT, -- Não deleta loja se tiver equipamento
    FOREIGN KEY (id_usuario) REFERENCES usuarios (id_usuario) ON DELETE RESTRICT
);

-- Tabela GARANTIAS
CREATE TABLE IF NOT EXISTS garantias (
    id_garantia SERIAL PRIMARY KEY,
    dt_inicio DATE NOT NULL,
    dt_final DATE NOT NULL,
    tipo_garantia VARCHAR(20) NOT NULL CHECK (tipo_garantia IN ('NORMAL', 'ESTENDIDA')),
    id_equipamento INTEGER NOT NULL UNIQUE, -- 1:1 com Equipamento
    id_usuario INTEGER NOT NULL,
    status SMALLINT DEFAULT 1,
    -- Restrições:
    FOREIGN KEY (id_equipamento) REFERENCES equipamentos (id_equipamento) ON DELETE CASCADE, -- Se o equipamento for deletado, a garantia morre. (CASCADE)
    FOREIGN KEY (id_usuario) REFERENCES usuarios (id_usuario) ON DELETE RESTRICT
);

-- Tabela DOCUMENTOS
CREATE TABLE IF NOT EXISTS documentos (
    id_documento SERIAL PRIMARY KEY,
    url TEXT NOT NULL,
    tipo_doc VARCHAR(10) NOT NULL CHECK (tipo_doc IN ('NF', 'TERMO', 'OUTRO')),
    num_doc VARCHAR(255),
    dt_emissao DATE,
    id_usuario INTEGER NOT NULL,
    id_equipamento INTEGER,
    id_garantia INTEGER,
    status SMALLINT DEFAULT 1,
    -- Restrições:
    FOREIGN KEY (id_usuario) REFERENCES usuarios (id_usuario) ON DELETE RESTRICT,
    FOREIGN KEY (id_equipamento) REFERENCES equipamentos (id_equipamento) ON DELETE CASCADE, -- Documento morre com o Equipamento. (CASCADE)
    FOREIGN KEY (id_garantia) REFERENCES garantias (id_garantia) ON DELETE CASCADE -- Documento morre com a Garantia. (CASCADE)
);
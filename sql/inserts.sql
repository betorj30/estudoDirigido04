-- Inserção na tabela USUARIOS
INSERT INTO usuarios (nome, email, cpf, telefone, senha) VALUES
('Admin', 'admin@sistema.com', '11111111111', '11987654321', 'senha_hash_123');

-- Inserção na tabela LOJAS
INSERT INTO lojas (nome_loja, cnpj_loja, id_usuario) VALUES
('Tecno Mundo', '00000000000001', 1),
('Casa do Eletro', '00000000000002', 1),
('Loja Z', '00000000000003', 1);

-- Inserção na tabela EQUIPAMENTOS
-- Equipamento 1: Smart TV (Comprado há 1 ano)
INSERT INTO equipamentos (produto, dt_compra, preco, id_loja, id_usuario, numero_serie) VALUES
('Smart TV 50 pol.', '2024-11-20', 2500.00, 1, 1, 'TV50-SN-001');

-- Equipamento 2: Batedeira (Comprado há 5 meses)
INSERT INTO equipamentos (produto, dt_compra, preco, id_loja, id_usuario, numero_serie) VALUES
('Batedeira Profissional', '2025-06-23', 450.50, 2, 1, 'BATE-SN-002');

-- Equipamento 3: Notebook (Comprado há 2 anos, garantia vencida)
INSERT INTO equipamentos (produto, dt_compra, preco, id_loja, id_usuario, numero_serie) VALUES
('Notebook Essencial', '2023-11-20', 3200.00, 1, 1, 'NOTE-SN-003');

-- Inserção na tabela GARANTIAS
-- Equipamento 1 (12 meses de garantia - Vence em 20/11/2025) - Próxima de vencer!
INSERT INTO garantias (id_equipamento, dt_inicio, dt_final, tipo_garantia, id_usuario) VALUES
(1, '2024-11-20', '2025-11-20', 'NORMAL', 1);

-- Equipamento 2 (6 meses de garantia - Vence em 23/12/2025) - Próxima de vencer!
INSERT INTO garantias (id_equipamento, dt_inicio, dt_final, tipo_garantia, id_usuario) VALUES
(2, '2025-06-23', '2025-12-23', 'NORMAL', 1);

-- Equipamento 3 (12 meses de garantia - Venceu em 20/11/2024) - Vencida!
INSERT INTO garantias (id_equipamento, dt_inicio, dt_final, tipo_garantia, id_usuario) VALUES
(3, '2023-11-20', '2024-11-20', 'NORMAL', 1);

-- Inserção na tabela DOCUMENTOS
INSERT INTO documentos (url, tipo_doc, num_doc, dt_emissao, id_usuario, id_equipamento, id_garantia) VALUES
('http://servidor/nf/tv50_001.pdf', 'NF', '123456', '2024-11-20', 1, 1, 1),
('http://servidor/termo/tv50_001.pdf', 'TERMO', NULL, '2024-11-20', 1, 1, 1);
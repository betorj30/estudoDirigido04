-- Database: estudodirigido05

-- DROP DATABASE IF EXISTS estudodirigido05;

CREATE DATABASE estudodirigido05
    WITH
    OWNER = postgres
    ENCODING = 'UTF8'
    LC_COLLATE = 'Portuguese_Brazil.1252'
    LC_CTYPE = 'Portuguese_Brazil.1252'
    LOCALE_PROVIDER = 'libc'
    TABLESPACE = pg_default
    CONNECTION LIMIT = -1
    IS_TEMPLATE = False;


-- Table: public.usuarios

-- DROP TABLE IF EXISTS public.usuarios;

CREATE TABLE IF NOT EXISTS public.usuarios
(
    nome character varying(200) COLLATE pg_catalog."default",
    email character varying(200) COLLATE pg_catalog."default",
    cpf character varying(18) COLLATE pg_catalog."default",
    telefone character varying(25) COLLATE pg_catalog."default",
    senha text COLLATE pg_catalog."default",
    status smallint DEFAULT 1,
    id_usuario integer NOT NULL DEFAULT nextval('usuarios_id_usuario_seq'::regclass),
    CONSTRAINT usuarios_pkey PRIMARY KEY (id_usuario)
)

TABLESPACE pg_default;

ALTER TABLE IF EXISTS public.usuarios
    OWNER to postgres;
	
	
	
-- Table: public.lojas

-- DROP TABLE IF EXISTS public.lojas;

CREATE TABLE IF NOT EXISTS public.lojas
(
    nome_loja character varying(255) COLLATE pg_catalog."default",
    cnpj_loja character varying(20) COLLATE pg_catalog."default",
    endereco_loja character varying(255) COLLATE pg_catalog."default",
    telefone_loja character varying(25) COLLATE pg_catalog."default",
    email_loja character varying(255) COLLATE pg_catalog."default",
    id_usuario integer NOT NULL,
    status_loja smallint DEFAULT 1,
    id_loja integer NOT NULL DEFAULT nextval('lojas_ind_loja_seq'::regclass),
    CONSTRAINT lojas_pkey PRIMARY KEY (id_loja)
)

TABLESPACE pg_default;

ALTER TABLE IF EXISTS public.lojas
    OWNER to postgres;
	
	
-- Table: public.garantias

-- DROP TABLE IF EXISTS public.garantias;

CREATE TABLE IF NOT EXISTS public.garantias
(
    id_garantia integer NOT NULL DEFAULT nextval('garantias_id_garantia_seq'::regclass),
    dt_inicio date,
    dt_final date,
    tipo_garantia character varying(20) COLLATE pg_catalog."default",
    id_equipamento integer,
    id_usuario integer,
    status smallint DEFAULT 1,
    CONSTRAINT garantias_pkey PRIMARY KEY (id_garantia)
)

TABLESPACE pg_default;

ALTER TABLE IF EXISTS public.garantias
    OWNER to postgres;

COMMENT ON COLUMN public.garantias.tipo_garantia
    IS E'NORMAL \\ EXTENDIDA';
	
	
-- Table: public.documentos

-- DROP TABLE IF EXISTS public.documentos;

CREATE TABLE IF NOT EXISTS public.documentos
(
    url text COLLATE pg_catalog."default",
    tipo_doc character varying(10) COLLATE pg_catalog."default",
    num_doc character varying(255) COLLATE pg_catalog."default",
    dt_emaissao date,
    id_usuario integer,
    id_equipamento integer,
    id_garantia integer,
    status smallint DEFAULT 1,
    id_documento integer NOT NULL DEFAULT nextval('documentos_id_documento_seq'::regclass),
    CONSTRAINT documentos_pkey PRIMARY KEY (id_documento)
)

TABLESPACE pg_default;

ALTER TABLE IF EXISTS public.documentos
    OWNER to postgres;

COMMENT ON COLUMN public.documentos.tipo_doc
    IS 'normal | extendida';
create database if not exists AGENDA;
use AGENDA;
create table if not exists Ag_Arthur(
    N int not NULL,
    nome VARCHAR(50) NOT NULL,
    Relacao VARCHAR(20) NOT NULL,
    status_amigo BIT(1) NOT NULL,
    Frequencia VARCHAR(20) NOT NULL,
    telefone VARCHAR(14),
    Redes_Sociais VARCHAR(50),
    Cidade_estado_pais VARCHAR (60) NOT NULL,
    Ultima_conversa date not NULL
);
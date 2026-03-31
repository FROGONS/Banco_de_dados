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

INSERT INTO Ag_Arthur (N, nome, Relacao, status_amigo, Frequencia, telefone, Redes_Sociais, Cidade_estado_pais, Ultima_conversa)  
VALUES  
(1, 'João Silva', 'Amigo', b'1', 'Semanal', '11987654321', '@joaosilva', 'São Paulo, SP, Brasil', '2025-04-01'),  
(2, 'Maria Souza', 'Parente', b'1', 'Mensal', '21987654321', '@mari_souza', 'Rio de Janeiro, RJ, Brasil', '2025-03-25'),  
(3, 'Carlos Mendes', 'Comercial', b'0', 'Raramente', '31987654321', '@carlosmendes', 'Belo Horizonte, MG, Brasil', '2024-12-10'),  
(4, 'Ana Pereira', 'Amiga', b'1', 'Diário', '41987654321', '@ana_p', 'Curitiba, PR, Brasil', '2025-04-07'),  
(5, 'Pedro Santos', 'Conjuge', b'1', 'Diário', '51987654321', '@pedrosan', 'Porto Alegre, RS, Brasil', '2025-04-08');  


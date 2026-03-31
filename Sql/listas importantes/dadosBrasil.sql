create database if not exists Brasil;
use Brasil;
create table if not exists estados( id int(1) not NULL,
    nome VARCHAR(50) NOT NULL,
    sigla VARCHAR(3) NOT NULL,
    capital int(1) not null
);

create table if not exists cidades( id int(1) not NULL,
    nome VARCHAR(50) NOT NULL,
    estado VARCHAR(50) NOT NULL
);

--INCREMENTA AUTOMATICAMENTE--
ALTER TABLE cidades 
MODIFY COLUMN id INT NOT NULL,
ADD PRIMARY KEY (id),
AUTO_INCREMENT=1;

-- Inserindo estados brasileiros e suas capitais
INSERT INTO estados (id, nome, sigla, capital) VALUES
(1, 'Acre', 'AC', 1),
(2, 'Alagoas', 'AL', 2),
(3, 'Amapá', 'AP', 3),
(4, 'Amazonas', 'AM', 4),
(5, 'Bahia', 'BA', 5),
(6, 'Ceará', 'CE', 6),
(7, 'Distrito Federal', 'DF', 7),
(8, 'Espírito Santo', 'ES', 8),
(9, 'Goiás', 'GO', 9),
(10, 'Maranhão', 'MA', 10),
(11, 'Mato Grosso', 'MT', 11),
(12, 'Mato Grosso do Sul', 'MS', 12),
(13, 'Minas Gerais', 'MG', 13),
(14, 'Pará', 'PA', 14),
(15, 'Paraíba', 'PB', 15),
(16, 'Paraná', 'PR', 16),
(17, 'Pernambuco', 'PE', 17),
(18, 'Piauí', 'PI', 18),
(19, 'Rio de Janeiro', 'RJ', 19),
(20, 'Rio Grande do Norte', 'RN', 20),
(21, 'Rio Grande do Sul', 'RS', 21),
(22, 'Rondônia', 'RO', 22),
(23, 'Roraima', 'RR', 23),
(24, 'Santa Catarina', 'SC', 24),
(25, 'São Paulo', 'SP', 25),
(26, 'Sergipe', 'SE', 26),
(27, 'Tocantins', 'TO', 27);

-- Inserindo as capitais como primeiras cidades (ids 1-27)
INSERT INTO cidades (id, nome, estado) VALUES
(1, 'Rio Branco', 'Acre'),
(2, 'Maceió', 'Alagoas'),
(3, 'Macapá', 'Amapá'),
(4, 'Manaus', 'Amazonas'),
(5, 'Salvador', 'Bahia'),
(6, 'Fortaleza', 'Ceará'),
(7, 'Brasília', 'Distrito Federal'),
(8, 'Vitória', 'Espírito Santo'),
(9, 'Goiânia', 'Goiás'),
(10, 'São Luís', 'Maranhão'),
(11, 'Cuiabá', 'Mato Grosso'),
(12, 'Campo Grande', 'Mato Grosso do Sul'),
(13, 'Belo Horizonte', 'Minas Gerais'),
(14, 'Belém', 'Pará'),
(15, 'João Pessoa', 'Paraíba'),
(16, 'Curitiba', 'Paraná'),
(17, 'Recife', 'Pernambuco'),
(18, 'Teresina', 'Piauí'),
(19, 'Rio de Janeiro', 'Rio de Janeiro'),
(20, 'Natal', 'Rio Grande do Norte'),
(21, 'Porto Alegre', 'Rio Grande do Sul'),
(22, 'Porto Velho', 'Rondônia'),
(23, 'Boa Vista', 'Roraima'),
(24, 'Florianópolis', 'Santa Catarina'),
(25, 'São Paulo', 'São Paulo'),
(26, 'Aracaju', 'Sergipe'),
(27, 'Palmas', 'Tocantins');

-- Confira se a tabela 'cidades' tem AUTO_INCREMENT habilitado
SHOW CREATE TABLE cidades;
ALTER TABLE cidades MODIFY COLUMN id INT NOT NULL AUTO_INCREMENT;
-- Inserindo outras cidades importantes (ids a partir de 28)
INSERT INTO cidades (nome, estado) VALUES
('Guarulhos', 'São Paulo'),
('Campinas', 'São Paulo'),
('São Bernardo do Campo', 'São Paulo'),
('São José dos Campos', 'São Paulo'),
('Santos', 'São Paulo'),
('Osasco', 'São Paulo'),
('Ribeirão Preto', 'São Paulo'),
('Sorocaba', 'São Paulo'),
('Niterói', 'Rio de Janeiro'),
('São Gonçalo', 'Rio de Janeiro'),
('Duque de Caxias', 'Rio de Janeiro'),
('Nova Iguaçu', 'Rio de Janeiro'),
('Belford Roxo', 'Rio de Janeiro'),
('Uberlândia', 'Minas Gerais'),
('Contagem', 'Minas Gerais'),
('Juiz de Fora', 'Minas Gerais'),
('Betim', 'Minas Gerais'),
('Montes Claros', 'Minas Gerais'),
('Londrina', 'Paraná'),
('Maringá', 'Paraná'),
('Cascavel', 'Paraná'),
('Joinville', 'Santa Catarina'),
('Blumenau', 'Santa Catarina'),
('São José', 'Santa Catarina'),
('Caxias do Sul', 'Rio Grande do Sul'),
('Pelotas', 'Rio Grande do Sul'),
('Canoas', 'Rio Grande do Sul'),
('Porto Alegre', 'Rio Grande do Sul'),
('Anápolis', 'Goiás'),
('Rio Verde', 'Goiás'),
('Feira de Santana', 'Bahia'),
('Vitória da Conquista', 'Bahia'),
('Juazeiro', 'Bahia'),
('Ilhéus', 'Bahia'),
('Jequié', 'Bahia');

update cidades set estado = 'Sao Paulo' where estado = 'So Paulo';


--PARA A CONVERSAO DO .ODS PARA . CSV
--# Instale o LibreOffice se não tiver (Linux/macOS)
--sudo apt-get install libreoffice  # Debian/Ubuntu

--# Converta o arquivo
--libreoffice --headless --convert-to csv arquivo.ods


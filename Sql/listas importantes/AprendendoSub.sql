-- Criar a tabela A
CREATE TABLE TabelaA (
    Nome VARCHAR(50),
    Chave INT
);

-- Inserir dados na TabelaA
INSERT INTO TabelaA (Nome, Chave) VALUES
('José', 1),
('Maria', 3),
('Renata', 4),
('Roberto', 8);

-- Criar a tabela B
CREATE TABLE TabelaB (
    Profissao VARCHAR(50),
    Chave INT
);

-- Inserir dados na TabelaB
INSERT INTO TabelaB (Profissao, Chave) VALUES
('Estivador', 1),
('Gerente', 3),
('Porteiro', 5),
('Engenheiro', 8);

--exemplo de FULL join
(select TabelaA.*, TabelaB.* from TabelaA right outer join TabelaB on TabelaA.chave = TabelaB.chave)  UNION (select TabelaA.*, TabelaB.* from TabelaA left outer join TabelaB on TabelaA.chave = TabelaB.chave);

-- exemplo de Outer Excluding Join (Junção de Exclusão)
 (select TabelaA.*, TabelaB.* from TabelaA left outer join TabelaB on TabelaA.chave = TabelaB.chave where TabelaA.chave is NULL or TabelaB.chave is null) union (select TabelaA.*, TabelaB.* from TabelaA right outer join TabelaB on TabelaA.chave = TabelaB.chave where TabelaA.chave is NULL or TabelaB.chave is null);
 
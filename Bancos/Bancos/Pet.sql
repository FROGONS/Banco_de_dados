-- MySQL Workbench Forward Engineering

SET @OLD_UNIQUE_CHECKS=@@UNIQUE_CHECKS, UNIQUE_CHECKS=0;
SET @OLD_FOREIGN_KEY_CHECKS=@@FOREIGN_KEY_CHECKS, FOREIGN_KEY_CHECKS=0;
SET @OLD_SQL_MODE=@@SQL_MODE, SQL_MODE='ONLY_FULL_GROUP_BY,STRICT_TRANS_TABLES,NO_ZERO_IN_DATE,NO_ZERO_DATE,ERROR_FOR_DIVISION_BY_ZERO,NO_ENGINE_SUBSTITUTION';

-- -----------------------------------------------------
-- Schema mydb
-- -----------------------------------------------------

-- -----------------------------------------------------
-- Schema mydb
-- -----------------------------------------------------
CREATE SCHEMA IF NOT EXISTS `mydb` ;
USE `mydb` ;

-- -----------------------------------------------------
-- Table `mydb`.`Clientes`
-- -----------------------------------------------------
DROP TABLE IF EXISTS `mydb`.`Clientes` ;

CREATE TABLE IF NOT EXISTS `mydb`.`Clientes` (
  `idClientes` INT NOT NULL AUTO_INCREMENT,
  `Nome` VARCHAR(45) NOT NULL,
  `CEP` VARCHAR(45) NOT NULL,
  `CPF` VARCHAR(45) NOT NULL,
  `Nascimento` DATE NOT NULL,
  PRIMARY KEY (`idClientes`))
ENGINE = InnoDB;


-- -----------------------------------------------------
-- Table `mydb`.`Animais`
-- -----------------------------------------------------
DROP TABLE IF EXISTS `mydb`.`Animais` ;

CREATE TABLE IF NOT EXISTS `mydb`.`Animais` (
  `idAnimal` INT NOT NULL AUTO_INCREMENT,
  `Nome` VARCHAR(45) NOT NULL,
  `IdadeEstimada` INT NOT NULL,
  `Especie` VARCHAR(45) NOT NULL,
  `Sexo` VARCHAR(45) NOT NULL,
  `Clientes_id` INT NOT NULL,
  PRIMARY KEY (`idAnimal`),
  INDEX `fk_Animais_Clientes_idx` (`Clientes_id` ASC) VISIBLE,
  CONSTRAINT `fk_Animais_Clientes`
    FOREIGN KEY (`Clientes_id`)
    REFERENCES `mydb`.`Clientes` (`idClientes`)
    ON DELETE NO ACTION
    ON UPDATE NO ACTION)
ENGINE = InnoDB;


-- -----------------------------------------------------
-- Table `mydb`.`Caracteristicas`
-- -----------------------------------------------------
DROP TABLE IF EXISTS `mydb`.`Caracteristicas` ;

CREATE TABLE IF NOT EXISTS `mydb`.`Caracteristicas` (
  `raca` VARCHAR(45) NULL,
  `Situacao` VARCHAR(45) NOT NULL,
  `idAnimal` INT NOT NULL,
  `Vacinado` VARCHAR(45) NULL,
  INDEX `fk_Caracteristicas_Animais1_idx` (`idAnimal` ASC) VISIBLE,
  PRIMARY KEY (`idAnimal`),
  CONSTRAINT `fk_Caracteristicas_Animais1`
    FOREIGN KEY (`idAnimal`)
    REFERENCES `mydb`.`Animais` (`idAnimal`)
    ON DELETE NO ACTION
    ON UPDATE NO ACTION)
ENGINE = InnoDB;


-- -----------------------------------------------------
-- Table `mydb`.`Telefones`
-- -----------------------------------------------------
DROP TABLE IF EXISTS `mydb`.`Telefones` ;

CREATE TABLE IF NOT EXISTS `mydb`.`Telefones` (
  `IdTelefone` INT NOT NULL AUTO_INCREMENT,
  `Clientes_idClientes` INT NOT NULL,
  `Celular` VARCHAR(45) NULL,
  `Fixo` VARCHAR(45) NULL,
  PRIMARY KEY (`IdTelefone`),
  INDEX `fk_table1_Clientes1_idx` (`Clientes_idClientes` ASC) VISIBLE,
  CONSTRAINT `fk_table1_Clientes1`
    FOREIGN KEY (`Clientes_idClientes`)
    REFERENCES `mydb`.`Clientes` (`idClientes`)
    ON DELETE NO ACTION
    ON UPDATE NO ACTION)
ENGINE = InnoDB;


SET SQL_MODE=@OLD_SQL_MODE;
SET FOREIGN_KEY_CHECKS=@OLD_FOREIGN_KEY_CHECKS;
SET UNIQUE_CHECKS=@OLD_UNIQUE_CHECKS;

-- -----------------------------------------------------
-- Data for table `mydb`.`Clientes`
-- -----------------------------------------------------
START TRANSACTION;
USE `mydb`;
INSERT INTO `mydb`.`Clientes` (`idClientes`, `Nome`, `CEP`, `CPF`, `Nascimento`) VALUES (1, 'veronica', '31560-112', '123.796.657-00', '28/11/2007');
INSERT INTO `mydb`.`Clientes` (`idClientes`, `Nome`, `CEP`, `CPF`, `Nascimento`) VALUES (2, 'arthur', '30610-170', '021.258.876-76', '01/04/2007');
INSERT INTO `mydb`.`Clientes` (`idClientes`, `Nome`, `CEP`, `CPF`, `Nascimento`) VALUES (3, 'drummond', '32837-316', '792.292.901-67', '06/05/2008');
INSERT INTO `mydb`.`Clientes` (`idClientes`, `Nome`, `CEP`, `CPF`, `Nascimento`) VALUES (4, 'fred', '45673-901', '741.782.693-97', '29/05/1960');
INSERT INTO `mydb`.`Clientes` (`idClientes`, `Nome`, `CEP`, `CPF`, `Nascimento`) VALUES (5, 'iara', '34544-701', '109.809.789-67', '31/07/2008');

COMMIT;


-- -----------------------------------------------------
-- Data for table `mydb`.`Animais`
-- -----------------------------------------------------
START TRANSACTION;
USE `mydb`;
INSERT INTO `mydb`.`Animais` (`idAnimal`, `Nome`, `IdadeEstimada`, `Especie`, `Sexo`, `Clientes_id`) VALUES (1, 'Robert', 13, 'peixe', 'F', 3);
INSERT INTO `mydb`.`Animais` (`idAnimal`, `Nome`, `IdadeEstimada`, `Especie`, `Sexo`, `Clientes_id`) VALUES (2, 'belezinha', 5, 'cachorro', 'M', 1);
INSERT INTO `mydb`.`Animais` (`idAnimal`, `Nome`, `IdadeEstimada`, `Especie`, `Sexo`, `Clientes_id`) VALUES (3, 'maevys', 7, 'cachorro', 'F', 5);
INSERT INTO `mydb`.`Animais` (`idAnimal`, `Nome`, `IdadeEstimada`, `Especie`, `Sexo`, `Clientes_id`) VALUES (4, 'leonardo', 75, 'tartaruga', 'M', 4);
INSERT INTO `mydb`.`Animais` (`idAnimal`, `Nome`, `IdadeEstimada`, `Especie`, `Sexo`, `Clientes_id`) VALUES (5, 'kratos', 8, 'cachorro', 'M', 2);
INSERT INTO `mydb`.`Animais` (`idAnimal`, `Nome`, `IdadeEstimada`, `Especie`, `Sexo`, `Clientes_id`) VALUES (6, 'basraba', 4, 'gato', 'NB', 1);
INSERT INTO `mydb`.`Animais` (`idAnimal`, `Nome`, `IdadeEstimada`, `Especie`, `Sexo`, `Clientes_id`) VALUES (7, 'patricia', 5, 'passaro', 'NB', DEFAULT);
INSERT INTO `mydb`.`Animais` (`idAnimal`, `Nome`, `IdadeEstimada`, `Especie`, `Sexo`, `Clientes_id`) VALUES (8, 'jare', 35, 'crocodilo', 'NB', DEFAULT);
INSERT INTO `mydb`.`Animais` (`idAnimal`, `Nome`, `IdadeEstimada`, `Especie`, `Sexo`, `Clientes_id`) VALUES (9, 'bob', 10, 'cachorro', 'M', DEFAULT);
INSERT INTO `mydb`.`Animais` (`idAnimal`, `Nome`, `IdadeEstimada`, `Especie`, `Sexo`, `Clientes_id`) VALUES (10, 'morguins', 3, 'cobra', 'NB', 2);
INSERT INTO `mydb`.`Animais` (`idAnimal`, `Nome`, `IdadeEstimada`, `Especie`, `Sexo`, `Clientes_id`) VALUES (11, 'sorocaba', 2, 'coelho', 'NB', DEFAULT);
INSERT INTO `mydb`.`Animais` (`idAnimal`, `Nome`, `IdadeEstimada`, `Especie`, `Sexo`, `Clientes_id`) VALUES (12, 'david', 1, 'borboleta', 'NB', DEFAULT);

COMMIT;


-- -----------------------------------------------------
-- Data for table `mydb`.`Caracteristicas`
-- -----------------------------------------------------
START TRANSACTION;
USE `mydb`;
INSERT INTO `mydb`.`Caracteristicas` (`raca`, `Situacao`, `idAnimal`, `Vacinado`) VALUES ('Beta', 'rua', 1, 'N');
INSERT INTO `mydb`.`Caracteristicas` (`raca`, `Situacao`, `idAnimal`, `Vacinado`) VALUES ('Westiepoo', 'rua', 2, 'S');
INSERT INTO `mydb`.`Caracteristicas` (`raca`, `Situacao`, `idAnimal`, `Vacinado`) VALUES ('Cane corso', 'casa', 3, 'S');
INSERT INTO `mydb`.`Caracteristicas` (`raca`, `Situacao`, `idAnimal`, `Vacinado`) VALUES ('Tartaruga Ninja', 'esgoto', 4, 'N');
INSERT INTO `mydb`.`Caracteristicas` (`raca`, `Situacao`, `idAnimal`, `Vacinado`) VALUES ('Rottweiler', 'casa', 5, 'S');
INSERT INTO `mydb`.`Caracteristicas` (`raca`, `Situacao`, `idAnimal`, `Vacinado`) VALUES ('Korat', 'casa', 6, 'S');
INSERT INTO `mydb`.`Caracteristicas` (`raca`, `Situacao`, `idAnimal`, `Vacinado`) VALUES ('Calopsita', 'arvore', 7, 'S');
INSERT INTO `mydb`.`Caracteristicas` (`raca`, `Situacao`, `idAnimal`, `Vacinado`) VALUES ('Butantan', 'corrego', 8, 'S');
INSERT INTO `mydb`.`Caracteristicas` (`raca`, `Situacao`, `idAnimal`, `Vacinado`) VALUES ('Pastor Alemao', 'casa', 9, 'S');
INSERT INTO `mydb`.`Caracteristicas` (`raca`, `Situacao`, `idAnimal`, `Vacinado`) VALUES ('jiboia arco iris', 'casa', 10, 'S');
INSERT INTO `mydb`.`Caracteristicas` (`raca`, `Situacao`, `idAnimal`, `Vacinado`) VALUES ('Butantan', 'floresta', 11, 'N');
INSERT INTO `mydb`.`Caracteristicas` (`raca`, `Situacao`, `idAnimal`, `Vacinado`) VALUES ('rei', 'casa', 12, 'N');

COMMIT;


-- -----------------------------------------------------
-- Data for table `mydb`.`Telefones`
-- -----------------------------------------------------
START TRANSACTION;
USE `mydb`;
INSERT INTO `mydb`.`Telefones` (`IdTelefone`, `Clientes_idClientes`, `Celular`, `Fixo`) VALUES (1, 1, '(31) 3243-4234', NULL);
INSERT INTO `mydb`.`Telefones` (`IdTelefone`, `Clientes_idClientes`, `Celular`, `Fixo`) VALUES (2, 3, '(31) 2432-3423', NULL);
INSERT INTO `mydb`.`Telefones` (`IdTelefone`, `Clientes_idClientes`, `Celular`, `Fixo`) VALUES (3, 5, '(31) 1231-2958', NULL);
INSERT INTO `mydb`.`Telefones` (`IdTelefone`, `Clientes_idClientes`, `Celular`, `Fixo`) VALUES (4, 2, '(31) 9765-3264', NULL);
INSERT INTO `mydb`.`Telefones` (`IdTelefone`, `Clientes_idClientes`, `Celular`, `Fixo`) VALUES (5, 4, '(31) 1847-9124', NULL);

COMMIT;


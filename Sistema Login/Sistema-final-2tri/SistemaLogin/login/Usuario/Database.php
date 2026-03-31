<?php
    class Database{
        private $db = 'a2024951931@teiacoltec.org';
        private $host = 'localhost';
        private $charset = 'utf8mb4';
        private $user = "a2024951931@teiacoltec.org";
        private $pass = "a2024951931";
        private $pdo;

		private $dsn;


		public function __construct(){

			$this->dsn = "mysql:host={$this->host};port=3307;dbname={$this->user};charset=utf8mb4";
			
			//conecta no mysql
			try {
				$this->pdo = new PDO($this->dsn, $this->user, $this->pass);
			} catch (PDOException $e) {
				echo "Erro ao conectar com BD: " . $e->getMessage();
				exit;
			}
		}

        public function insertUser($nome, $email, $senha) {
            // cria banco e tabela se não existir
            $this->CreateDatabase();

            // prepara a query com PDO
            $stmt = $this->pdo->prepare("INSERT INTO usuarios (nome, email, senha) VALUES (:nome, :email, :senha)");
            
            // vincula os parâmetros
            $stmt->bindParam(':nome', $nome);
            $stmt->bindParam(':email', $email);
            $stmt->bindParam(':senha', $senha);

            // executa e retorna true/false
            return $stmt->execute();
        }
        
        public function getUser($email) {
            // garante que o banco e tabela existam
            $this->CreateDatabase();

            // prepara a query PDO
            $stmt = $this->pdo->prepare("SELECT * FROM usuarios WHERE email = :email;");

            // vincula o parâmetro
            $stmt->bindParam(':email', $email);

            // executa a query
            $stmt->execute();

            // retorna o resultado como array associativo ou false se não houver
            return $stmt->fetch(PDO::FETCH_ASSOC);
        }

        public function getAllUser(){
            $this->CreateDatabase();
            $stmt = $this->pdo->prepare("SELECT * FROM usuarios;");
            $stmt->execute();

            return $stmt->fetchAll(PDO::FETCH_ASSOC);
        }

        public function CreateDatabase() {
            try {

                // Cria a tabela usuarios caso não exista
                $sql = "CREATE TABLE IF NOT EXISTS usuarios (
                            id INT AUTO_INCREMENT PRIMARY KEY,
                            nome VARCHAR(100) NOT NULL,
                            email VARCHAR(150) NOT NULL UNIQUE,
                            senha VARCHAR(255) NOT NULL
                        );";
                $this->pdo->exec($sql);
            } catch (PDOException $e) {
                echo "Erro ao criar banco ou tabela: " . $e->getMessage();
                exit;
            }
        }

        // Fecha a conexão PDO
        public function close() {
            $this->pdo = null;
        }

    }
?>

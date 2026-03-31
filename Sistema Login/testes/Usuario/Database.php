<?php
    class Database{
        private $db = 'Sistema';
        private $host = 'localhost';
        private $charset = 'utf8mb4';
        private $dsn;
        private $user = 'root'; // Substitua pelo seu usuário
        private $pass = 'frog';   // Substitua pela sua senha
        private $pdo;

        //funcao de conexao com o bd do fantas
        public function __construct(){
            
            $this->dsn = "mysql:host={$this->host};dbname={$this->db};charset={$this->charset}";
            //conecta no mysql
            try {
                $this->pdo = new PDO($this->dsn, $this->user, $this->pass);
                $this->pdo->setAttribute(PDO::ATTR_ERRMODE, PDO::ERRMODE_EXCEPTION);
                echo "Conexão com o banco " . $this->db . " feita com sucesso!";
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
            $stmt = $this->pdo->prepare("SELECT * FROM usuarios WHERE email = :email");

            // vincula o parâmetro
            $stmt->bindParam(':email', $email);

            // executa a query
            $stmt->execute();

            // retorna o resultado como array associativo ou false se não houver
            return $stmt->fetch(PDO::FETCH_ASSOC);
        }

        public function CreateDatabase() {
            try {
                // Cria o banco caso não exista
                $this->pdo->exec("CREATE DATABASE IF NOT EXISTS {$this->db} CHARACTER SET {$this->charset} COLLATE utf8mb4_general_ci;");
                $this->pdo->exec("USE {$this->db};");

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
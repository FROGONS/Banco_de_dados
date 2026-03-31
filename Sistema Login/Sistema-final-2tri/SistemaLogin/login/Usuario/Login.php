<?php 
    require 'Database.php';
    $email = $_POST["email"];
    $senha = $_POST["senha"];
    $banco = new Database();

    if ($email && $senha) {
        $banco = new Database();
        $usuarioExistente = $banco->getUser($email);

        if ($usuarioExistente !== false) {
            // Compara email ignorando maiúsculas/minúsculas e senha exata
            if (strcasecmp($email, $usuarioExistente["email"]) === 0 &&
                strcmp($senha, $usuarioExistente["senha"]) === 0) {
                
                header("Location: ./../Pagina/Pagina.php");
				exit(); 
            } else if (strcmp($senha, $usuarioExistente["senha"]) !== 0) {
                echo "Senha errada!";
            }
        } else {
            echo "Email errado!";
        }

        $banco->close();

    } else {
        echo "Preencha email e senha!";
    }
?>

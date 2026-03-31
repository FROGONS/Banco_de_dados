<html lang="pt-br">
    <head>
        <title> Cadastro</title>
    </head>
    <body>
        <p>Olá! Seja muito bem vindo ao meu sistema de login!</p><br>
        <form method="post" action="">
            <ol>
                <li>Digite seu nome: <input type="text" name="nome" required></li>
                <li>Digite seu email: <input type="email" name="email" required></li>
                <li>Digite sua senha: <input type="text" name="senha" required></li>
            </ol>
            <input type="submit" value="Enviar">
        </form>
    </body>
</html>

<?php
    require 'Database.php';
    
    $banco = new Database();
    //cria database se não tiver
    $banco->CreateDatabase();

    if(isset($_POST["email"]) && $banco->getUser($_POST["email"]) !== null){    
        echo "Email já em uso!";
    } 

    if(isset($_POST["email"]) && $banco->getUser($_POST["email"]) === null){
        
        $banco->insertUser($_POST["nome"], $_POST["email"], $_POST["senha"]);
        echo "Cadastro realizado com sucesso!";
    }

    $banco->close();

?>

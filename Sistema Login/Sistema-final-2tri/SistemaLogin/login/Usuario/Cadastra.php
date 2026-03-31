<!DOCTYPE html>
<html lang="pt-br">
<head>
    <meta charset="UTF-8">
    <title>Cadastro</title>
    <style>
        /* Reset básico */
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
            font-family: 'Poppins', sans-serif;
        }

        body {
            height: 100vh;
            display: flex;
            flex-direction: column;
            justify-content: center;
            align-items: center;
            background: linear-gradient(135deg, #ff9966, #ff5e62);
            padding: 20px;
        }

        .cadastro-card {
            background: #fff;
            padding: 40px 30px;
            border-radius: 15px;
            box-shadow: 0 15px 35px rgba(0,0,0,0.3);
            width: 400px;
            text-align: center;
            transition: transform 0.3s;
            margin-bottom: 20px;
        }

        .cadastro-card:hover {
            transform: translateY(-5px);
        }

        .cadastro-card h2 {
            margin-bottom: 25px;
            color: #333;
        }

        .cadastro-card input[type="text"],
        .cadastro-card input[type="email"],
        .cadastro-card input[type="password"] {
            width: 100%;
            padding: 12px 15px;
            margin: 10px 0;
            border-radius: 10px;
            border: 1px solid #ccc;
            font-size: 14px;
            transition: border-color 0.3s;
        }

        .cadastro-card input:focus {
            border-color: #ff5e62;
            outline: none;
        }

        .cadastro-card input[type="submit"] {
            width: 100%;
            padding: 12px;
            margin-top: 15px;
            border: none;
            border-radius: 10px;
            font-size: 16px;
            cursor: pointer;
            background: #ff5e62;
            color: #fff;
            transition: all 0.3s;
        }

        .cadastro-card input[type="submit"]:hover {
            background: #ff9966;
        }

        .cadastro-card p {
            margin-bottom: 20px;
            font-size: 16px;
            color: #555;
        }

        /* Estilo para o botão de voltar */
        .btn-voltar {
            display: block;
            width: 100%;
            padding: 12px;
            margin-top: 10px;
            border: none;
            border-radius: 10px;
            font-size: 16px;
            cursor: pointer;
            background: #6c757d;
            color: #fff;
            text-decoration: none;
            text-align: center;
            transition: all 0.3s;
        }

        .btn-voltar:hover {
            background: #5a6268;
        }
    </style>
</head>
<body>
    <div class="cadastro-card">
        <h2>Cadastro de Usuário</h2>
        <p>Preencha os dados para criar sua conta</p>
        <form method="post" action="">
            <input type="text" name="nome" placeholder="Digite seu nome" required>
            <input type="email" name="email" placeholder="Digite seu email" required>
            <input type="password" name="senha" placeholder="Digite sua senha" required>
            <input type="submit" value="Cadastrar">
            
            <!-- Botão de voltar adicionado abaixo do submit -->
            <a href="./../index.html" class="btn-voltar">Voltar para a página inicial</a>
        </form>
    </div>
</body>
</html>

<?php
    require 'Database.php';
    
    $banco = new Database();
    //cria database se não tiver
    $banco->CreateDatabase();
    if(isset($_POST["email"])) {
        $usuarioExistente = $banco->getUser($_POST["email"]);

        if($usuarioExistente !== false) {
            echo "Email já em uso!";
        } else {
            $banco->insertUser($_POST["nome"], $_POST["email"], $_POST["senha"]);
            echo "Cadastro realizado com sucesso!";
        }
    }

    $banco->close();

?>

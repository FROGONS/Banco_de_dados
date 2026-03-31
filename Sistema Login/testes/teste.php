<html lang="pt-br">
    <head>
        <meta charset="UTF-8">
        <script src="https://cdnjs.cloudflare.com/ajax/libs/crypto-js/4.1.1/crypto-js.min.js"></script> <!-- hash da senha-->
        <title>Sistema de Login</title>
        <p>Olá! Bem vindo ao meu sistema de login! </p>
    </head>

    <body>
            <form method ="post" action="./Usuario/Login.php";>
                Email: <input type="email" name = "email" required><br>
                Senha: <input type="text" name = "senha" required><br>
                <input type="submit" value="Enviar" onclick="window.location.href='Usuario/Login.php'">
            </form>

            <button onclick="window.location.href='Usuario/Cadastra.php'">
                Novo usuario?
            </button>
    </body>
</html>

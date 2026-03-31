def teste():
    continua = True
    funcionarios = {}
    while(continua):
        funcionarios[input('digite o nome do funcionario: ')] = float(input('digite seu salario: '))
        teste = input('deseja continuar[S/N]: ')
        if (teste == 'S' or teste == 's'):
            continue
        else:
            continua = False
    for i in funcionarios:
        print("\n", i, " : ", funcionarios.get(i))

def main():
    teste()

main()

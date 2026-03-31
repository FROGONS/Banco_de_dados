import mat as mt
import numpy as np
import matplotlib.pyplot as plt

def Q1():
    #Letra A
    dados = np.loadtxt('/home/frog/programacao/python/populacao.txt')

    #Letra B
    X = dados[:,0]
    Y = dados[:,1]

    plt.scatter(X, Y, color = 'Black', marker = 'o', s=10)
    plt.show()

    #letra C
    plt.scatter(X, Y, color = 'Black', marker = 'o', s=10)
    P1 = mt.Regressao_linear(X, Y, 1)
    print(P1)

    Y1 = X*(P1[1]) + P1[0]
    plt.plot(X, Y1, '-', color='Black')
    plt.show()

    #letra D
    plt.scatter(X, Y, color = 'Black', marker = 'o', s=10)
    P2 = mt.Regressao_linear(X, Y, 2)
    print(P2)

    Y2 = (P2[2])*(X**2) + (P2[1])*X + P2[0]
    plt.plot(X, Y2, '-', color='Black')
    plt.show()

    #Letra E
    Anos = np.array([2000, 2005, 2016, 2025])
    print(P1)
    
    AnosGrau1 = Anos*(P1[1]) + P1[0]
    print("Previsões para grau 1:", AnosGrau1)

    AnosGrau2 = ((P2[2]) * (Anos**2)) + (Anos*P2[1]) + P2[0]
    print("Previsões para grau 2:", AnosGrau2)

    print("As previsões do grau 2 são  mais confiaveis pois elas se mostram mais proximas a realidade dada no arquivo.")


def Q2():
    dados = np.loadtxt('/home/frog/programacao/python/vi.dat')
    print(dados)
    Corrente = dados[:,1]
    Tensao = dados[:,0]
    plt.scatter(Corrente, Tensao, color = 'Black', marker = 'o', s=10)
    plt.show()

    #nao existe ln(0) (DA PROBLEMA DPS)
    Corrente = np.array(Corrente[1:])
    Tensao = np.array(Tensao[1:])
    
    print("Encontrar uma funcao do tipo y = Ae^bx que se encaixe nesse problema")
    #primeiro encontramos uma funcao do tipo y = ax +b
    Lm_Tensao = np.log(Tensao)
    print(Lm_Tensao)
    # lm(y) = lm(K) + mx
    P1 = mt.Regressao_linear(Corrente, Lm_Tensao, 1)
    print(P1)
    #encontra o K
    K = np.exp(P1[0])
    #agora é so fazer a lei da fuuncao
    Y = K * np.exp(P1[1]*Corrente)

    plt.scatter(Corrente, Tensao, color = 'Black', marker = 'o', s=10)
    plt.plot(Corrente, Y, '-', color = 'Blue')
    plt.show()
    
    #nao ficou legal, vamos ver com outros polinomios
    P2 = mt.Regressao_linear(Tensao, Corrente, 2)

    #por que fazendo cx^2 + bx + a fica melhor que ax^2 + bx + c?
    Y = ( P2[0]*(Tensao**2) ) + P2[1]*Tensao + P2[2]
    print(P2)
    print(np.polyfit(Tensao, Corrente, 2))

    #uma parabola encaixou melhor
    plt.scatter(Corrente, Tensao, color = 'Black', marker = 'o', s=10)
    plt.plot(Corrente, Y, '-', color = 'Blue')
    plt.show()

def Q3():
    #letra A 
    dados = np.loadtxt('/home/frog/programacao/python/termistor1.dat')
    #-5 volts? mais facil ser temepratura
    print(dados)
    volts = dados[:,1]
    temperatura = dados[:,0]
    print(volts)
    
    plt.scatter(volts, temperatura, color = 'Black', marker='o', s=10)
    plt.show()

    pol1 = mt.Regressao_linear(volts, temperatura, 1)
    plt.scatter(volts, temperatura, color = 'Black', marker='o', s=10)
    Y = volts*pol1[1] + pol1[0]
    plt.plot(volts, Y, '-', color = 'red')
    plt.show()

    pol2 = mt.Regressao_linear(volts, temperatura, 2)
    Y = pol2[2]*(volts**2) + volts*pol2[1] + pol2[0]
    plt.scatter(volts, temperatura, color = 'Black', marker='o', s=10)
    plt.plot(volts, Y, '-', color = 'red')
    plt.show()

    pol3 = mt.Regressao_linear(volts, temperatura, 3)
    Y = pol3[3]*(volts**3) + pol3[2]*(volts**2) + volts*pol3[1] + pol3[0]
    plt.scatter(volts, temperatura, color = 'Black', marker='o', s=10)
    plt.plot(volts, Y, '-', color = 'red')
    plt.show()

    pol4 = mt.Regressao_linear(volts, temperatura, 4)
    Y = pol4[4]*(volts**4) + pol4[3]*(volts**3) + pol4[2]*(volts**2) + volts*pol4[1] + pol4[0]
    plt.scatter(volts, temperatura, color = 'Black', marker='o', s=10)
    plt.plot(volts, Y, '-', color = 'red')
    plt.show()

    #A funcao do grau 4 foi a que melhor relacionou os valores de X e Y

def Q4():
    #letra A
    vy = np.array([246.65996631, 210.72802683, 181.02127318, 148.34234454, 130.7382252,
    128.5600246, 106.30085882, 92.41477109, 86.5911274, 75.44131736,
    60.96171999, 62.01368886])
    vx = np.array([1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12])

    plt.scatter(vx, vy, color = 'Black', marker='o', s=10)
    plt.show()

    #letra B
    #primeiro uma funcao do tipo ln(y) = ln(k) + mx
    ln_vy = np.log(vy)
    Pe = mt.Regressao_linear(vx, ln_vy, 1)

    #agora encontra o K, K= e^ln(k)
    K = np.exp(Pe[0])

    Y = K*np.exp(Pe[1]*vx)
    plt.scatter(vx, vy, color = 'Black', marker='o', s=10)
    plt.plot(vx, Y, '-', color = 'red')
    plt.show()


def main():
    menu = 1
    while menu != 0:
        print('0 - sair')
        for i in range(5):
            if(i == 0):
                continue
            print('Q',i, '-',i)
        menu = int(input('>'))
        match menu:
            case 1:
                Q1()
            case 2:
                Q2()
            case 3:
                Q3()
            case 4:
                Q4()
main()




import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import mat as mt
import numpy as np


ClimaBH = {
    'Meses': ['jan', 'fev', 'mar', 'abr', 'mai', 'jun', 'jul', 'ago', 'set', 'out', 'nov', 'dez'],
    'Tempmax' : [27.8, 28.4, 28, 27.2, 25.7, 24.8, 24.9, 26.5, 27.5, 28.2, 27.5, 27.5],
    'Tempmin' : [20, 20.2, 19.9, 19.1, 16.8, 15.5, 15.2, 16.4, 17.4, 19, 19, 19.5],
    'URA' : [71, 67, 69, 66, 62, 61, 57, 53, 55, 59, 68, 72],
    'Numdiascomchuva' : [18, 12, 16, 8, 3, 2, 2,1, 5, 10, 15, 21],
    'pmt' : [353, 187, 216, 83, 20, 10, 6, 11, 59, 116, 250, 430],
}

#copia para as funcoes
ClimaBH1 = ClimaBH

ClimaBH = pd.DataFrame(ClimaBH)
print(ClimaBH)

def Q1():
    print("-------------1----------------")
    media = ClimaBH.Tempmax.mean()
    print(f"a media da temperura maxima é: {media}")
    
    print("-------------2----------------")
    media = ClimaBH.Tempmin.mean()
    print(f"a media da temperura minima é: {media}")
    
    print("-------------3----------------")
    maior = ClimaBH.loc[ClimaBH['Tempmax'] == ClimaBH.Tempmax.max()]
    print(f"o mes em que houve a maior temperatura {maior['Meses']}")
    
    print("-------------4----------------")
    diasChuva = ClimaBH.Numdiascomchuva.sum()
    print(f"o numero de dias com chuva em media é {diasChuva}")
    
    print("-------------5----------------")
    meses_verao = ClimaBH[ClimaBH['Meses'].isin(['dez', 'jan', 'fev', 'mar'])]
    print(f"URA dos meses no verao[Dezembro, Março]: {meses_verao['URA']}")

    meses_verao['TempMedia'] = (meses_verao['Tempmax'] + meses_verao['Tempmin']) / 2
    print(f"A temperatura media é: {meses_verao['TempMedia']}")

    print("-------------6----------------")
    tempmedia = ((ClimaBH['Tempmax'] + ClimaBH['Tempmin']) / 2).mean()
    print(f"A temperatura media anual é: {tempmedia}")

    print("-------------7----------------")
    ClimaBH['TempMedia'] = ((ClimaBH['Tempmax'] + ClimaBH['Tempmin']) / 2)
    print(f"os meses que possuem temperatura média acima da média são: \n{ClimaBH.loc[ClimaBH['TempMedia'] > tempmedia]}")
    
    print("-------------8----------------")
    print(f"A precipitacao anual total é {ClimaBH.pmt.sum()}")
    
    print("-------------9----------------")
    print(f"os meses que tiveram mais de 50% de dias de chuva foram: \n{ClimaBH[ClimaBH['Numdiascomchuva'] > 15]}")
    
    print("-------------10----------------")
    print(f"o mes mais frio do ano foi: \n {ClimaBH[ClimaBH['TempMedia'] == ClimaBH.TempMedia.min()]}")

    print("-------------11----------------")
    print(f"o mes mais umido do ano foi: \n {ClimaBH[ClimaBH['URA'] == ClimaBH.URA.max()]}")

    print("-------------12----------------")
    print(f"os meses que chove mais de 200mm são: \n{ClimaBH[ClimaBH['pmt'] > 200]}")
    
    print("-------------13----------------")
    #Pra plotar os dois ao mesmo tempo
    sns.lineplot(x='Meses', y='Tempmax', data=ClimaBH, marker='o', label='Temp Máx', color='red')
    sns.lineplot(x='Meses', y='Tempmin', data=ClimaBH, marker='o', label='Temp Mín', color='blue')
    plt.show()

    #plot temp media
    sns.lineplot(x='Meses', y='TempMedia', data=ClimaBH, marker='o', label='Temp Med', color='red')
    plt.show()

    #Da umidade relativa do ar mensal.
    sns.lineplot(x='Meses', y='URA', data=ClimaBH, marker='o', label='URA', color='blue')
    plt.show()

    #Do número de dias com chuva
    sns.lineplot(x='Meses', y='Numdiascomchuva', data=ClimaBH, marker='o', label='URA', color='blue')
    plt.show()

    print("-------------14----------------")
    #Para as leis de funcoes
    X = np.array([1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12])
    xPLot = np.arange(1, 12, 0.5)

    print("-------------14.a)----------------")
    #Para a 1
    Y1 = np.array(ClimaBH1['Tempmax'])
    Y2 = np.array(ClimaBH1['Tempmin'])

    leiTempMax = mt.Regressao_linear(X, Y1, 4)
    leiTempMin = mt.Regressao_linear(X, Y2, 4)

    #plot do primeiro grafico
    #era melhor uma funcao cosseno
    yplot = leiTempMax[4]*(xPLot**4) + leiTempMax[3]*(xPLot**3) + leiTempMax[2]*(xPLot**2) + leiTempMax[1]*xPLot + leiTempMax[0]
    plt.plot(xPLot, yplot, '-', color='Red')
    plt.scatter(X, Y1, marker='o', color='Black', s= 10)
    
    yplot = leiTempMin[4]*(xPLot**4) + leiTempMin[3]*(xPLot**3) + leiTempMin[2]*(xPLot**2) + leiTempMin[1]*xPLot + leiTempMin[0]
    plt.plot(xPLot, yplot, '-', color='Blue')
    plt.scatter(X, Y2, marker='o', color='Green', s= 10)
    
    plt.show()

    print("-------------14.b)----------------")
    
    #outro que podia ser uma funcao cosseno
    #Mas encaixei um grau 4 e deu bom
    Y1 = np.array(ClimaBH['TempMedia'])

    leiTempMed = mt.Regressao_linear(X, Y1, 4)
    yplot = leiTempMed[4]*(xPLot**4) + leiTempMed[3]*(xPLot**3) + leiTempMed[2]*(xPLot**2) + leiTempMed[1]*xPLot + leiTempMed[0]
    plt.plot(xPLot, yplot, '-', color='Red')
    plt.scatter(X, Y1, marker='o', color='Black', s= 10)
    plt.show()

    print("-------------14.c)----------------")

    #esse aqui ficou top
    Y1 = np.array(ClimaBH['URA'])

    leiURA = mt.Regressao_linear(X, Y1, 3)
    yplot = leiURA[3]*(xPLot**3) + leiURA[2]*(xPLot**2) + leiURA[1]*xPLot + leiURA[0]
    
    plt.plot(xPLot, yplot, '-', color='Red')
    plt.scatter(X, Y1, marker='o', color='Black', s= 10)
    plt.show()

    print("-------------14.d)----------------")
    
    Y1 = np.array(ClimaBH['Numdiascomchuva'])

    leiDchuva = mt.Regressao_linear(X, Y1, 2)
    yplot= leiDchuva[2]*(xPLot**2) + leiDchuva[1]*xPLot + leiDchuva[0]
    
    plt.plot(xPLot, yplot, '-', color='Blue')
    plt.scatter(X, Y1, marker='o', color='Black', s= 10)
    plt.show()



Q1()
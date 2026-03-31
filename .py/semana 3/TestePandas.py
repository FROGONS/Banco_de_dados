import pandas as pd
import numpy as np

#Exercícios de Fixação

#crie (e imprima) a estrutura dataframe do pandas.
#mostre os dados da primeira linha
#Mostre todos os nomes da tabela
#Crie uma variável do tipo de dados 'Series' contendo os nomes da coluna Nome. Verifique o tipo da variável criad

def Q1():
    pesssoas = {'Nome' : ['Maria', 'Jose', 'Dani', 'Nuno'], 'Sobrenome' : ['Jose', 'Maria', 'Nina', 'Nano'], 
                'idade' : [32, 34, 21, 19], 'Genero' : ['F', 'M','F', 'M'], 'Cidade' : ['BH', 'SP', 'Rj', 'Bh']}
    print("-------------1----------------")
    Tabela = pd.DataFrame(pesssoas)
    print(Tabela)
    print("-------------1----------------")
    #por que Tabela[['Nome']] com dois [[]]
    print(Tabela[['Nome']])
    
    #pq tenho que transformar em uma lista?
    Nomes = pd.Series([Tabela[['Nome']]])
    #Nao precisa: Nomes = Tabela["Nome"];
    print("-------------1----------------")
    print(Nomes)
    print("-------------1----------------")
    print(type(Nomes))

#Usando a tabela do exercício 1, pede-se:

    #Encontre os dados da pessoa que tem a idade de 32 anos
    #Informe os dados das pessoas que são maiores que 30 anos
    #Informe os dados das pessoas que moram em BH ou SP
    #Use o método loc[] para encontrar os usuários que possuem a idade maior ou igual a 32.
    #Encontre a(s) pessoa(s) que possui(em) idade igual a 19 anos, usando o método loc[]

def Q2():
    pesssoas = {'Nome' : ['Maria', 'Jose', 'Dani', 'Nuno'], 'Sobrenome' : ['Jose', 'Maria', 'Nina', 'Nano'], 
                'idade' : [32, 34, 21, 19], 'Genero' : ['F', 'M','F', 'M'], 'Cidade' : ['BH', 'SP', 'RJ', 'BH']}
    Tabela = pd.DataFrame(pesssoas)
    print("-------------1----------------")
    pessoa = Tabela[Tabela['idade'] == 32]
    print(pessoa)
    
    print("-------------2----------------")
    Adultos30 = Tabela[Tabela['idade'] > 30]
    print(Adultos30)
    
    print("-------------3----------------")
    #essa foi foda pq o .isn nao tava no roteiro
    Cidades = ['BH', 'RJ']
    BHRJ = Tabela[Tabela['Cidade'].isin(Cidades)]
    print(BHRJ)

    print("-------------4----------------")
    Adultos32 = Tabela.loc[Tabela['idade'] >= 32]
    print(Adultos32)
    
    print("-------------5----------------")
    Adultos19 = Tabela.loc[Tabela['idade'] >= 19]
    print(Adultos19)

def main():
    menu = 1
    while menu != 0:
        print('0 - sair')
        for i in range(3):
            if(i == 0):
                continue
            print('Q',i, '-',i)
        menu = int(input('>'))
        match menu:
            case 1:
                Q1()
            case 2:
                Q2()
            
main()

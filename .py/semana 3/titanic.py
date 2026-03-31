import pandas as pd
import os
import matplotlib.pyplot as plt
import seaborn as sns

#descobrir onde eu to
print(os.getcwd())

titanic = pd.read_csv("/home/frog/programacao/python/Titanic.csv")
def T1():
    # Explorando o dataset usando os métodos: 'shape', 'info', 'describe', 'dtype', 'mean()', ...
    print(f"DataFrame shape : {titanic.shape}\n=================================")
    print(f"DataFrame info : {titanic.info()}\n=================================")
    print(f"DataFrame columns : {titanic.columns}\n=================================")
    print(f"The type of each column : {titanic.dtypes}\n=================================") 
    print(f"How much missing value in every column : {titanic.isna().sum()}\n=================================")

def PoltMatplot():
    titanic.groupby(['Sex']).count().Name.plot(kind='bar',xlabel='Genero')
    plt.show()

def PacoteSns():
    sns.set(style="ticks")
    plt.style.use("fivethirtyeight")


    sns.catplot(x='Sex', data=titanic, kind='count')
    plt.show()

    sns.catplot(x='Pclass', data=titanic, hue='Sex', kind='count')
    plt.show()

def SeriesTestes():
    titanic['Pessoas'] = titanic.Sex
    titanic.loc[titanic['Age'] < 16, 'Pessoas'] = 'Crianças/Jovens'
    print(type(titanic['Pessoas']))
    print(titanic['Pessoas'])
    # Veificando a distribuição entrte male e female
    print(f"Categorias : {titanic.Pessoas.unique()}\n=================================")
    print(f"Distribuição entre homens e mulheres \n : {titanic.Pessoas.value_counts()}\n==============================")
    print(f"Média das idades :  {titanic.Age.mean()}\n=================================")
    
    sns.catplot(x='Pclass', data=titanic, hue='Pessoas', kind='count')
    plt.show()

def Testes():
    #plt.xlabel("Idade dos Passageiros")
    #plt.ylabel("Frequência")
    #plt.title("Distribuição de Idades dos Passageiros do Titanic")
    #titanic.Age.hist(bins=80)
    #plt.show()
    #print(titanic.head())

    deck = titanic['Cabin'].dropna()
    levels = []
    for level in deck:
        levels.append(level[0])
    cabin_df = pd.DataFrame(levels)
    cabin_df.columns = ['Cabin']
    cabin_df.sort_values(by='Cabin', inplace=True)
    sns.catplot(x='Cabin', data=cabin_df, kind='count', palette='winter_d')
    plt.show()

    #Remomve a variavel T(fora da sequencia), mas como ela apareceu?
    cabin_df = cabin_df[cabin_df.Cabin != 'T']
    sns.catplot(x='Cabin', data=cabin_df, kind='count', palette='summer')
    plt.show()
    
    #de onde os passageiros vieram
    sns.catplot(x='Embarked', data=titanic, hue='Pclass', kind='count', order=['C', 'Q', 'S'])
    plt.show()
    #Provavelmente a cidade mais "rica", seria a cidade 'C', dado que a maioria dos passageiros de la sao classe 1
    #a mais "pobre", provavelmente era a 'Q'
    
    #Quem esta sozinho?
    titanic['Alone'] = titanic.SibSp + titanic.Parch
    titanic.loc[titanic['Alone'] != 0, 'Alone'] = 'com família'
    titanic.loc[titanic['Alone'] == 0, 'Alone'] = 'sozinho'
    #plot
    sns.catplot(x='Alone', data=titanic, hue= 'Alone', kind='count')
    #or
    sns.catplot(x='Alone', data=titanic, kind='count', palette='Blues', order=['sozinho', 'com família'])
    plt.show()

def QuemSobreviveu():
    titanic['Sobrevivente'] = titanic.Survived.map({0:'Não', 1:'Sim'})
    sns.catplot(x='Sobrevivente', data=titanic, kind='count')
    sns.catplot(x='Sobrevivente', data=titanic, hue= 'Alone', kind='count')
    plt.show()
    sns.catplot(x='Pclass', y='Survived', data=titanic, kind='point')
    plt.show()

Testes()
QuemSobreviveu()
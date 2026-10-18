# lista 2

import matplotlib.pyplot as plt
import numpy as np
import scipy.stats as stats
import seaborn as sns
import pandas as pd


# zad 1

def mediana(vector):
    vector.sort()
    n = len(vector)
    if n%2 == 1:
        return vector[(n+1)//2 - 1]
    else:
        return (vector[n//2 - 1] + vector[n//2])/2
    
def Q1(vector):
    return mediana([x for x in vector if x <= mediana(vector)])

def Q3(vector):
    return mediana([x for x in vector if x >= mediana(vector)])

def rozstęp(vector):
    vector.sort()
    return vector[0] - vector[-1]

def IQR(vector):
    return Q3(vector) - Q1(vector)

def S_2(vector):
    n = len(vector)
    average = sum(vector)/n
    return sum([(vector[i]-average)**2 for i in range(n)])/(n-1)

def S(vector):
    return np.sqrt(S_2(vector))

def porównaie(vector):
    print(f'Mediana faktyczna: {np.median(vector)}, własna: {mediana(vector)}')
    print(f'Q1 faktyczne: {np.quantile(vector, 0.25, interpolation="midpoint")}, własne: {Q1(vector)}')
    print(f'Q3 faktyczne: {np.quantile(vector, 0.75, interpolation="midpoint")}, własne: {Q3(vector)}')
    print(f'IQR faktyczne: {stats.iqr(vector, interpolation="midpoint")}, własne: {IQR(vector)}')
    print(f'Wariancja faktyczna: {np.var(vector)}, własna: {S_2(vector)}')
    print(f'S faktyczne: {np.std(vector)}, własne: {S(vector)}')


# zad 2

def zad_2(size):
    mi = 2
    sigma = 2

    d = np.empty(size)
    for i in range(size):
        X = np.random.normal(mi, sigma, 10*(i+1))
        n = len(X)
        d[i] = sum([abs(X[i] - sum(X)/n) for i in range(n)])/n

    plt.plot([10*(i+1) for i in range(size)],d)
    plt.plot([10,10*size], [sigma*np.sqrt(2)/np.sqrt(np.pi) for _ in range(2)])
    plt.show()


#zad 3

data = pd.read_csv('Listy/dane/HousePrices.csv')

def zad_3():
    data = pd.read_csv('Listy/dane/HousePrices.csv')
    data = data.sort_values(['price'])

    print('Średnia arytmetyczna:', np.mean(data['price']))
    print('Średnia harmoniczna:', stats.hmean(data['price']))
    print('Średnia geometryczna:', stats.gmean(data['price']))

def ucinana(data, k):
    size = len(data)
    data = data.sort_values(['price'])
    new_data = data['price'][k:size-k]
    new_size = len(new_data)
    return sum(new_data)/new_size

def winsorowska(data, k):
    size = len(data)
    data = data.sort_values(['price'])
    new_data = data['price'][k:size-k]
    low = min(new_data)
    high = max(new_data)

    return (sum(new_data)+k*(low+high))/size

def show_zad_3(data):
    average = np.mean(data['price'])
    size = len(data)//2
    indecies = [i for i in range(size)]
    cut = []
    win = []
    mean = np.median(data['price'])

    for i in range(size):
        cut.append(ucinana(data,i))
        win.append(winsorowska(data,i))

    plt.plot([indecies[0],indecies[-1]], [average,average], label='średnia')
    plt.scatter(indecies, cut, s=1, label='średnia ucinana')
    plt.scatter(indecies, win, s=1, label='średnia winsorowaska')
    plt.plot([indecies[0],indecies[-1]], [mean, mean], label='mediana')
    plt.legend()
    plt.show()


# zad 4

def zad_4(data):
    sns.boxplot(data['price'])
    plt.show()
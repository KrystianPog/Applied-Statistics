# lista 1

import matplotlib.pyplot as plt
import numpy as np
import scipy.stats as stats
import seaborn as sns


# zad 1

def zad_1c():
    """X~N(mi, sigma) Y~LN(mi, sigma)"""

    with open('Listy/dane/dane_lista1.txt', 'r') as f:
        lines = f.readlines()

    x = []
    for number in lines:
        x.append(float(number))

    y = []
    for number in x:
        y.append(np.e**number)

def zad_1d():
    """X~N(mi, sigma) Y~LN(mi, sigma)"""

    with open('Listy/dane/dane_lista1.txt', 'r') as f:
        lines = f.readlines()

    x = []
    for number in lines:
        x.append(float(number))

    y = []
    for number in x:
        y.append(np.e**number)

    n, edges = np.histogram(x, bins=30)
    plt.bar(edges[0:-1], n, align='edge', width=edges[1]-edges[0])
    plt.title('Histogram ilości dla zmiennej losowej X')
    plt.show()

    plt.bar(edges[0:-1], n/len(x), align='edge', width=edges[1]-edges[0])
    plt.title('Histogram częstości dla zmiennej losowej X')
    plt.show()


    n, edges = np.histogram(y, bins=30)
    plt.bar(edges[0:-1], n, align='edge', width=edges[1]-edges[0])
    plt.title('Histogram ilości dla zmiennej losowej Y')
    plt.show()

    plt.bar(edges[0:-1], n/len(y), align='edge', width=edges[1]-edges[0])
    plt.title('Histogram częstości dla zmiennej losowej Y')
    plt.show()

def zad_1e():
    """X~N(mi, sigma) Y~LN(mi, sigma)"""

    with open('Listy/dane/dane_lista1.txt', 'r') as f:
        lines = f.readlines()

    x = []
    for number in lines:
        x.append(float(number))

    y = []
    for number in x:
        y.append(np.e**number)

    X = np.linspace(-10, 10, 1000)
    f = stats.norm.pdf(X,0,1)

    n, edges = np.histogram(x, bins=30)
    plt.bar(edges[0:-1], n/(len(x)*(edges[1]-edges[0])), align='edge', width=edges[1]-edges[0])
    plt.plot(X,f, color='red')
    plt.title('Histogram gęstości dla zmiennej losowej X')
    plt.show()

    Y = np.linspace(0, 30, 1000)
    f = stats.norm.pdf(np.log(Y),0,1)/(Y)

    n, edges = np.histogram(y, bins=30)
    plt.bar(edges[0:-1], n/(len(y)*(edges[1]-edges[0])), align='edge', width=edges[1]-edges[0])
    plt.plot(Y, f, color='red')
    plt.title('Histogram gęstości dla zmiennej losowej Y')
    plt.show()

def zad_1f():
    """X~N(mi, sigma) Y~LN(mi, sigma)"""

    with open('Listy/dane/dane_lista1.txt', 'r') as f:
        lines = f.readlines()

    x = []
    for number in lines:
        x.append(float(number))

    y = []
    for number in x:
        y.append(np.e**number)

    X = np.linspace(-10, 10, 1000)
    f = stats.norm.pdf(X,0,1)

    sns.kdeplot(x)
    plt.plot(X,f, color='red')
    plt.title('Gęstości dla zmiennej losowej X')
    plt.show()

    Y = np.linspace(0, 10, 1000)
    f = stats.norm.pdf(np.log(Y),0,1)/(Y)

    sns.kdeplot(y, clip=[0,10])
    plt.plot(Y, f, color='red')
    plt.title('Gęstości dla zmiennej losowej Y')
    plt.show()


# zad 2

def zad_2(alfa, lamb, n):
    U = np.random.rand(n)
    return (lamb*(1-pow(U,1/alfa)))/pow(U,1/alfa)


# zad 3

def zad_3():
    P = zad_2(3,1,1000)

    x = np.linspace(0,10,1000)
    F = 1 - pow(1/(1+x),3)

    sns.ecdfplot(P)
    plt.plot(x,F)
    plt.title('Porównanie dystrybuant empirycznych i faktycznych')
    plt.show()


# zad 4

def zad_4():
    P = zad_2(3,1,1000)

    x = np.linspace(0,10,1000)
    f = 3*pow(1/(1+x), 4)
    
    plt.plot(x,f)
    sns.kdeplot(P)
    plt.title('Porównanie gęstości empirycznych i faktycznych')
    plt.show()


# zad 5

def zad_5():
    lamb = 1
    alfa = 3
    tau = 2
    n = 1000

    W = zad_2(alfa,lamb,n)**(1/tau)

    x = np.linspace(0,10,1000)
    F = 1 - pow(lamb/(lamb + x**tau),alfa)
    f = alfa*pow(lamb/(lamb + x**tau),alfa-1) * (tau*x**(tau-1))/(lamb + x**tau)**2

    sns.ecdfplot(W)
    plt.plot(x,F)
    plt.title('Porównanie dystrybuant empirycznych i faktycznych')
    plt.show()

    plt.plot(x,f)
    sns.kdeplot(W)
    plt.title('Porównanie gęstości empirycznych i faktycznych')
    plt.show()
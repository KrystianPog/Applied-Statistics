# lista 6

import matplotlib.pyplot as plt
import numpy as np
import scipy.stats as stats
import seaborn as sns
from numba import jit

@jit
def zad_4a():
    rng = np.random.default_rng()
    ammount = [20, 50, 100]

    mi = 2.1
    sigma = 0.2
    alpha = 0.02

    vals = []

    for n in ammount:
        percentage = np.empty(100, dtype=float)

        for i in range(100):
            hit = 0
            for _ in range(1000):
                X = rng.normal(mi, sigma, n)

                if mi > np.mean(X) - stats.norm.ppf(1-alpha/2)*(sigma/np.sqrt(n)) and mi < np.mean(X) + stats.norm.ppf(1-alpha/2)*(sigma/np.sqrt(n)):
                    hit += 1

            percentage[i] = hit/1000

        vals.append(percentage)

    plt.boxplot(vals, labels=['20', '50', '100'])
    plt.show()

#zad_4a()


@jit
def zad_4b():
    rng = np.random.default_rng()
    ammount = [20, 50, 100]

    mi = 2.1
    sigma = 0.2
    alpha = 0.02

    vals = []

    for n in ammount:
        percentage = np.empty(100, dtype=float)

        for i in range(100):
            hit = 0
            for _ in range(1000):
                X = rng.normal(mi, sigma, n)

                if mi > np.mean(X) - stats.t.ppf(1-alpha/2, n-1)*(np.sqrt(np.var(X))/np.sqrt(n)) and mi < np.mean(X) + stats.t.ppf(1-alpha/2, n-1)*(np.sqrt(np.var(X))/np.sqrt(n)):
                    hit += 1

            percentage[i] = hit/1000

        vals.append(percentage)

    plt.boxplot(vals, labels=['20', '50', '100'])
    plt.show()

#zad_4b()


# zad 5

def zad_5a():
    mi = 2
    sigma = 2
    n = 1000

    rng = np.random.default_rng()
    vals = np.empty(500, dtype=float)

    for i in range(500):
        X = rng.normal(mi,sigma,n)
        Y = rng.normal(mi,sigma) 
        vals[i] = Y - np.mean(X)

    x = np.linspace(-10,10,10000)
    F = stats.norm.cdf(x, 0, np.sqrt((1+1/n)*sigma**2))
    plt.plot(x,F)
    sns.ecdfplot(vals)
    plt.show()

    f = stats.norm.pdf(x, 0, np.sqrt((1+1/n)*sigma**2))
    plt.plot(x,f)
    sns.kdeplot(vals)
    plt.show()

#zad_5a()

def zad_5b():
    mi = 2
    sigma = 2
    n = 1000
    alpha = 0.05

    rng = np.random.default_rng()

    vals = np.empty(100, dtype=float)
    for i in range(100):
        hit = 0
        for _ in range(1000):
            X = rng.normal(mi,sigma,n+1)

            low = np.mean(X) - stats.norm.ppf(1-alpha/2)*(np.sqrt((1-1/n)*sigma**2))
            high = np.mean(X) + stats.norm.ppf(1-alpha/2)*(np.sqrt((1-1/n)*sigma**2))

            if X[-1] > low and X[-1] < high:
                hit +=1

        vals[i] = hit/(n+1)

    plt.boxplot(vals)
    plt.show()

#zad_5b()

def zad_5c():
    with open('Listy/dane/dane_lista6_zad5.txt', 'r') as f:
        lines = f.readlines()

    alfa = 0.05
    vals = np.array(lines)

    print(2*vals[0])

#zad_5c()


# zad 6

def zad_6():
    with open('Listy/dane/dane_lista6_zad6.txt', 'r') as f:
        lines = f.readlines()

    X = []
    for num in lines:
        X.append(float(num))

    alpha = 0.05
    n = len(lines)

    a = np.mean(X) - stats.t.ppf(1-alpha/2, n-1)*(np.sqrt(np.var(X))/np.sqrt(n))
    b = np.mean(X) - stats.t.ppf(alpha/2, n-1)*(np.sqrt(np.var(X))/np.sqrt(n))

    print(f'przedział dla mi: [{a}, {b}]')

    c = n*np.var(X)/stats.chi2.ppf(1-alpha/2, n-1)
    d = n*np.var(X)/stats.chi2.ppf(alpha/2, n-1)

    print(f'przedział dla sigma^2: [{c}, {d}]')

zad_6()
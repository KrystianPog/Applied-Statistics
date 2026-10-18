# lista 5

import matplotlib.pyplot as plt
import numpy as np
import scipy.stats as stats
import seaborn as sns


# zad 3

def zad_3():
    alfa = 5
    gamma = 4
    n = 1000

    rng = np.random.default_rng()

    alfa_err = np.empty(100)
    gamma_err = np.empty(100)
    for i in range(100):
        alfa_vals = np.empty(1000, dtype=float)
        gamma_vals = np.empty(1000, dtype=float)
        for j in range(1000):
            G = rng.gamma(alfa, 1/gamma, size=n)

            alfa_vals[j] = (np.mean(G)**2)/np.var(G)
            gamma_vals[j] = np.mean(G)/np.var(G)

        alfa_err[i] = np.sum(alfa_vals-alfa)/1000
        gamma_err[i] = np.sum(gamma_vals-gamma)/1000

    index = [i+1 for i in range(100)]

    plt.title(r'Błąd dla estymatora $\hat \alpha$')
    plt.plot(index, alfa_err)
    plt.show()

    plt.title(r'Błąd dla estymatora $\hat \gamma$')
    plt.plot(index, gamma_err)
    plt.show()

#zad_3()


# zadanie 4

def Y_distribution(theta, size): 
    lamb = 1
    return -np.log(np.random.rand(size))/lamb + theta


def zad_4():
    mm_vals = np.empty(1000, dtype=float)
    nw_vals = np.empty(1000, dtype=float)
    for i in range(1000):
        Y = Y_distribution(2, 1000)

        mm_vals[i] = np.mean(Y) - 1
        nw_vals[i] = np.min(Y)

    plt.boxplot([mm_vals, nw_vals], labels=['MM', 'NW'])
    plt.show()

#zad_4()


# zadanie 5

def poly_distribution(a, size):
    U = np.random.default_rng().uniform(size=size)
    return U**(1/(a+1))

def zad_5():
    mm_vals = np.empty(1000, dtype=float)
    nw_vals = np.empty(1000, dtype=float)
    for i in range(1000):
        Y = poly_distribution(5, 1000)

        mm_vals[i] = (1 - 2*np.mean(Y))/(np.mean(Y)-1)
        nw_vals[i] = -1 - 1000/np.sum(np.log(Y))

    plt.boxplot([mm_vals, nw_vals], labels=['MM', 'NW'])
    plt.show()

zad_5()
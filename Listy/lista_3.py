# lista 3

import matplotlib.pyplot as plt
import numpy as np
import scipy.stats as stats
import seaborn as sns


# zad 6

def zad_6(mean, cov_matrix):
    x = np.linspace(mean[0]-3*cov_matrix[0][0], mean[0]+3*cov_matrix[0][0], 100)
    y = np.linspace(mean[1]-3*cov_matrix[1][1], mean[1]+3*cov_matrix[1][1], 100)
    X, Y = np.meshgrid(x, y)
    pos = np.dstack((X, Y))
    theoretical_cdf = stats.multivariate_normal.cdf(pos, mean, cov_matrix)

    fig = plt.figure(figsize=(16,9))
    ax_1 = fig.add_subplot(131, projection='3d')
    ax_1.plot_surface(X, Y, theoretical_cdf)
    ax_1.set_title('Dystrybuanta teoretyczna')

    sample = np.random.multivariate_normal(mean, cov_matrix, size=1000)
    empirical_cdf = np.zeros_like(X)
    for i in range(100):
        for j in range(100):
            empirical_cdf[i,j] = np.mean((sample[:,0] <= X[i,j]) & (sample[:,1] <= Y[i,j]))

    ax_2 = fig.add_subplot(132, projection='3d')
    ax_2.plot_surface(X, Y, empirical_cdf)
    ax_2.set_title('Dystrybuanta empiryczna')

    ax_3 = fig.add_subplot(133, projection='3d')
    ax_3.plot_surface(X, Y, abs(empirical_cdf-theoretical_cdf))
    ax_3.set_title('Różnica pomiędzy dystrybuantą empiryczną a teoretyczną')
    plt.show()


zad_6([1,2],[[1,0],[0,1]])

# zad 7

def zad_7():
    x = np.random.exponential(1/2, 1000)
    y = np.random.exponential(1,1000)
    z = np.linspace(0,6,1000)

    Z = []
    W = []

    for i in range(1000):
        Z.append(max(x[i],y[i]))
        W.append(min(x[i],y[i]))

    Fz = (-np.exp(-2*z)+1)*(-np.exp(-z)+1)
    Fw = 1-np.exp(-3*z)

    plt.plot(z,Fz, label='teoretyczna dystrybuanta max')
    sns.ecdfplot(Z, label='empiryczna dystrybuanta max')
    plt.legend()
    plt.show()

    plt.plot(z,Fw, label='teoretyczna dystrybuanta min')
    sns.ecdfplot(W, label='empiryczna dystrybuanta min')
    plt.legend()
    plt.show()
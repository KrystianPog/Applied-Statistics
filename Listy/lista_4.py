# lista 4

import matplotlib.pyplot as plt
import numpy as np
import scipy.stats as stats
import seaborn as sns


# zad 1

def lognormal(mi, sigma, size):
    X = np.random.normal(mi, sigma, size)
    return np.exp(X)

def show_lognormal(mi, sigma, size):
    average = []
    indecies = [j for j in range(size)]
    for _ in range(size):
        X = lognormal(mi, sigma, 1000)
        average.append(np.mean(X))

    plt.plot(indecies, average)

    EX = np.exp(mi + sigma**2/2)
    plt.plot([1,1000], [EX,EX])
    plt.show()

    plt.boxplot(average)
    plt.show()

    var = np.var(average)
    DX = np.exp(2*mi + sigma**2)*(np.exp(sigma**2)-1)/1000
    print(var, DX)

#show_lognormal(2,1,1000)

def show_averages(mi, sigma, size):
    average = []
    var = []
    indecies = np.arange(1, size, 1)
    for i in indecies:
        X = lognormal(mi, sigma, i+1)
        average.append(np.mean(X))
        var.append(np.var(average))

    plt.plot(indecies,average)
    EX = np.exp(mi + sigma**2/2)
    plt.plot([indecies[0],indecies[-1]],[EX,EX])
    plt.show()

    DX = [np.exp(2*mi + sigma**2)*(np.exp(sigma**2)-1)/n for n in indecies]
    plt.scatter(indecies,var)
    plt.plot(indecies,DX)
    plt.show()

#show_averages(2,1,10**3)


# zad 2

def zad_2(mi, sigma, size):
    U = np.empty(size)
    for i in range(size):
        U[i] = max(np.random.normal(mi,sigma,size))

    x = np.linspace(3,8,1000)
    F = (stats.norm(mi,sigma).cdf(x))**size
    plt.title('Dystrybuanta U = max(normal)')
    sns.ecdfplot(U, label='empiryczna')
    plt.plot(x,F, label='teoretyczna')
    plt.legend()
    plt.show()

    y = np.linspace(3,8,1000)
    f = size*(stats.norm(mi,sigma).pdf(y))*(stats.norm(mi,sigma).cdf(x))**(size-1)
    plt.title('Gęstość U = max(normal)')
    sns.kdeplot(U, label='empiryczna')
    plt.plot(y,f, label='teoretyczna')
    plt.legend()
    plt.show()

    V = np.empty(size)
    for i in range(size):
        V[i] = max(stats.lognorm(mi,sigma,1).rvs(size))

    x = np.linspace(0,3000,10**6)
    F = (stats.lognorm(mi,sigma,1).cdf(x))**size
    plt.title('Dystrybuanta U = max(lognormal)')
    sns.ecdfplot(V, label='empiryczna')
    plt.plot(x,F, label='teoretyczna')
    plt.xlim([0,3000])
    plt.legend()
    plt.show()

    y = np.linspace(0,3000,10**6)
    f = size*(stats.lognorm(mi,sigma,1).pdf(y))*(stats.lognorm(mi,sigma,1).cdf(x))**(size-1)
    plt.title('Gęstość U = max(lognormal)')
    sns.kdeplot(V, clip=[0,3000], label='empiryczna')
    plt.plot(y,f, label='teoretyczna')
    plt.xlim([0,3000])
    plt.legend()
    plt.show()

    W = np.empty(size)
    for i in range(size):
        W[i] = max(np.random.pareto(2,size))

    x = np.linspace(0,1200,10**6)
    F = (stats.pareto(2).cdf(x))**size
    plt.title('Dystrybuanta U = max(pareto)')
    sns.ecdfplot(W, label='empiryczna')
    plt.plot(x,F, label='teoretyczna')
    plt.legend()
    plt.show()

    y = np.linspace(0,1200,10**6)
    f = size*(stats.pareto(2).pdf(y))*(stats.pareto(2).cdf(x))**(size-1)
    plt.title('Gęstość U = max(pareto)')
    sns.kdeplot(W, label='empiryczna')
    plt.plot(y,f, label='teoretyczna')
    plt.legend()
    plt.show()

#zad_2(2,1,1000)


# zad 4

def zad_4(m, p, size):
    values = np.empty(2000)
    for i in range(2000):
        X = np.random.binomial(m, p, size)
        values[i] = np.mean(X)/m

    plt.boxplot(values)
    plt.show()

#zad_4(50, 0.3, 1000)


# zad 6

def Pareto_x0(x_0, alfa, size):
    U = np.random.uniform(0,1,size)
    return x_0/pow(U, 1/alfa)

def zad_6(x_0, alfa, size):
    X = Pareto_x0(x_0, alfa, size)

    x = np.linspace(x_0,10,1000)
    F = 1 - (x_0/x)**alfa
    f = alfa/x_0 * (x_0/x)**(alfa+1)

    plt.title('Dystrybuatna dla przesuniętego rozkładu Pareto')
    sns.ecdfplot(X, label='empiryczna')
    plt.plot(x, F, label='teoretyczna')
    plt.legend()
    plt.show()

    plt.title('Gęstość dla przesuniętego rozkładu Pareto')
    sns.kdeplot(X, clip=[x_0,10], label='empiryczna')
    plt.plot(x, f, label='teoretyczna')
    plt.legend()
    plt.show()

#zad_6(2, 5, 1000)

def estymatory(x_0, alfa, size):
    x = np.empty(size, dtype=float)
    a = np.empty(size, dtype=float)

    for i in range(size):
        P = Pareto_x0(x_0, alfa, size)
        x[i] = min(P)
        a[i] = size/(sum(np.log(P))-size*np.log(x[i]))

    indecies = [i for i in range(size)]

    plt.title(r'$x_0$', fontweight='bold')
    plt.plot(indecies,x, label='estymator')
    plt.plot([indecies[0], indecies[-1]], [x_0,x_0], label='faktyczna wartość')
    plt.legend()
    plt.show()

    plt.title(r'$\alpha$', fontweight='bold')
    plt.plot(indecies,a, label='estymator')
    plt.plot([indecies[0], indecies[-1]], [alfa,alfa], label='faktyczna wartość')
    plt.show()

#estymatory(2,5,1000)

# zad 7

def Y_distribution(theta, size): 
    lamb = 1
    return -np.log(np.random.rand(size))/lamb + theta

def show_Y(theta, size):
    Y = Y_distribution(theta, size)

    x = np.linspace(theta,15,1000)
    f = np.exp(-(x-theta))

    sns.kdeplot(Y, clip=[theta,15])
    plt.plot(x,f)
    plt.show()

    F = 1-np.exp(-(x-theta))
    sns.ecdfplot(Y)
    plt.plot(x,F)
    plt.show()

#show_Y(5, 1000)

def boxplot_Y(theta,size):
    a = np.empty(1000, dtype=float)
    for i in range(1000):
        Y = Y_distribution(theta,size)
        a[i] = min(Y)

    plt.boxplot(a)
    plt.show()

#boxplot_Y(5,1000)

# zad 8

def zad_8():
    rng = np.random.default_rng()
    values_1 = np.empty(100, dtype=float)
    values_2 = np.empty(100, dtype=float)
    for n in range(100):
        MSE_1 = np.empty(100, dtype=float)
        MSE_2 = np.empty(100, dtype=float)
        for i in range(100):
            mean = np.empty(100, dtype=float)
            median = np.empty(100, dtype=float)
            for j in range(100):
                X = rng.normal(0,1,size=2*n+1)
                mean[j] = np.mean(X)
                median[j] = np.median(X)

            MSE_1[i] = sum((mean)**2)/len(mean)
            MSE_2[i] = sum((median)**2)/len(median)

        values_1[n] = np.mean(MSE_1)
        values_2[n] = np.mean(MSE_2)

    indecies = [2*n+1 for n in range(100)]
    plt.plot(indecies,values_1,label='średnia')
    plt.plot(indecies,values_2,label='mediana')
    plt.legend()
    plt.show()

#zad_8()

def zad_10():
    rng = np.random.default_rng()
    theta_1 = np.empty(1000)
    theta_2 = np.empty(1000)

    for i in range(1000):
        X = rng.normal(1,2,7)
        theta_1[i] = sum(X)/7
        theta_2[i] = (2*X[0] - X[5] + X[3])/2

    x = np.linspace(-10,10,10**6)

    sns.ecdfplot(theta_1)
    F_1 = stats.norm(1,np.sqrt(4/7)).cdf(x)
    plt.plot(x,F_1)
    plt.show()

    sns.ecdfplot(theta_2)
    F_2 = stats.norm(1,np.sqrt(6)).cdf(x)
    plt.plot(x,F_2)
    plt.show()

zad_10()
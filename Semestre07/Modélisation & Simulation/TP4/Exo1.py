import matplotlib.pyplot as plt

# M/M/1 QUEUE
def indicateurs_MM1(lam,mu):
    rho = lam/ mu
    N = rho / (1 - rho)
    N_f = rho ** 2 / (1 - rho)
    T = 1 / (mu - lam)
    T_f = rho / (mu - lam)
    return N,N_f,T,T_f

# M/M/1/K QUEUE
def indicateurs_MM1K(lam,mu,K):
    rho = lam/mu
    p0 = (1- rho) / (1 - rho **(K+1))
    pN = lambda x : p0 * rho **x
    lam_eff = lam * (1 - pN(K))
    N = sum( i * pN(i) for i in  range(K+1))
    N_f = N - (1 - p0)
    T = N / lam_eff
    T_f = N_f / lam_eff
    return N,N_f,T,T_f


if __name__ == "__main__":        
    lam = 4 ; mu = 5
    K = 4
    N,N_f,T,T_f = indicateurs_MM1(lam , mu)

    print("*--------------MM1----------------*")
    print(f" Average number in system (N)= {N:.2f}")
    print(f" Average number waiting (N_f)= {N_f:.2f}")
    print(f" Average time in system (T)= {T:.2f}")
    print(f" Average waiting time (T_f)= {T_f:.2f}")
    print("*",32 * "-","*")

    N_k,N_f_k,T_k,T_f_k = indicateurs_MM1K(lam , mu,K)
    
    print("\n*--------------MM1K----------------*")
    print(f" Average number in system (N)= {N_k:.3f}")
    print(f" Average number waiting (N_f)= {N_f_k:.3f}")
    print(f" Average time in system (T)= {T_k:.3f}")
    print(f" Average waiting time (T_f)= {T_f_k:.3f}")
    print("*",32 * "-","*")


    # Simulation
    rhos = [(0.5 + 0.05 * i) for i in range(10)]
    numbers = [] ; numbers_K = [] 
    for rho in rhos: 
        N = rho / (1 - rho)
        numbers.append(N) 
        #M/M/1/K
        p0 = (1- rho) / (1 - rho **(K+1))
        pN = lambda x : p0 * rho **x
        numbers_K.append(sum( i * pN(i) for i in  range(K+1)))

    plt.plot(rhos, numbers, marker = "o", label = "M/M/1")
    plt.plot(rhos, numbers_K, marker = "o", label = "M/M/1/K")
    plt.xlabel("Traffic intesity (rho)")
    plt.ylabel("N")
    plt.title("Effect of traffic intensity")
    plt.grid()
    plt.legend()
    plt.show()




import matplotlib.pyplot as plt


mu = 5
arrival_rates = [2, 3, 4, 4.5, 4.75]
waiting_times = []

for lam in arrival_rates:
    rho = lam / mu
    Tf = rho / (mu - lam)
    waiting_times.append(Tf)

    print("Arrival rate:", lam)
    print("Traffic intensity:", rho)
    print("Waiting time:", round(Tf,3))
    print("-" * 25)

plt.plot(arrival_rates, waiting_times, marker='o')
plt.xlabel("Arrival rate")
plt.ylabel("Average waiting time")
plt.title("Library waiting time")
plt.grid()
plt.show()  
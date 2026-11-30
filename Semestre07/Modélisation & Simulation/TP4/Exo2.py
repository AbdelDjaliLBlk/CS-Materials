import matplotlib.pyplot as plt

processes = [
    ("P1", 2, 0),
    ("P2", 3, 3),
    ("P3", 2, 5),
    ("P4", 1, 10)
]

current_time = 0

starts = []
finishes = []
waiting_times = []
response_times = []

for name, execution, arrival in processes:

    start = max(current_time, arrival)
    finish = start + execution
    waiting = start - arrival
    response = finish - arrival

    starts.append(start)
    finishes.append(finish)

    waiting_times.append(waiting)
    response_times.append(response)

    current_time = finish

for i in range(len(processes)):

    name = processes[i][0]
    execution = processes[i][1]

    plt.barh(name, execution, left=starts[i])

plt.xlabel("Time")
plt.title("FIFO Gantt Diagram")
plt.grid(axis="x")


total_system = 0
total_queue = 0

for t in range(current_time):

    system = 0
    queue = 0
    for i in range(len(processes)):
        arrival = processes[i][2]
        start = starts[i]
        finish = finishes[i]

        if arrival <= t and finish > t:
            system += 1

        if arrival <= t and start > t:
            queue += 1

    total_system += system
    total_queue += queue

N = total_system / current_time
Nf = total_queue / current_time

T = sum(response_times) / len(processes)
Tf = sum(waiting_times) / len(processes)

print("Average number in system (N):", round(N,3))
print("Average number waiting (N_f):", round(Nf,3))
print("Average response time (T):", round(T,3))
print("Average waiting time (T_f):", round(Tf,3))

plt.show()
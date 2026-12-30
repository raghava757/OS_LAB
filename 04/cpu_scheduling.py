processes = [
    ["P1", 0, 5, 2],
    ["P2", 1, 3, 3],
    ["P3", 2, 8, 1],
    ["P4", 3, 6, 4]
]

def display(name, completion):
    print("\n", name)
    total_wt = 0
    total_tat = 0

    print("PID\tCT\tWT\tTAT")

    for p in processes:
        pid, at, bt, pr = p

        ct = completion[pid]
        tat = ct - at
        wt = tat - bt

        print(pid, ct, wt, tat, sep="\t")

        total_wt += wt
        total_tat += tat

    print("Average WT:", total_wt / 4)
    print("Average TAT:", total_tat / 4)


# FCFS
def fcfs():
    time = 0
    completion = {}

    for p in sorted(processes, key=lambda x: x[1]):
        time = max(time, p[1])
        time += p[2]
        completion[p[0]] = time

    display("FCFS", completion)


# SJF
def sjf():
    time = 0
    pending = processes.copy()
    completion = {}

    while pending:
        ready = [p for p in pending if p[1] <= time]

        if not ready:
            time += 1
            continue

        p = min(ready, key=lambda x: x[2])
        time += p[2]
        completion[p[0]] = time
        pending.remove(p)

    display("SJF", completion)


# Round Robin
def round_robin():
    time = 0
    quantum = 2
    queue = []
    pending = sorted(processes, key=lambda x: x[1])
    remaining = {p[0]: p[2] for p in processes}
    completion = {}

    while pending or queue:

        while pending and pending[0][1] <= time:
            queue.append(pending.pop(0))

        if not queue:
            time += 1
            continue

        p = queue.pop(0)
        pid = p[0]

        run = min(quantum, remaining[pid])
        time += run
        remaining[pid] -= run

        while pending and pending[0][1] <= time:
            queue.append(pending.pop(0))

        if remaining[pid] == 0:
            completion[pid] = time
        else:
            queue.append(p)

    display("Round Robin", completion)


# Priority Scheduling
def priority():
    time = 0
    pending = processes.copy()
    completion = {}

    while pending:
        ready = [p for p in pending if p[1] <= time]

        if not ready:
            time += 1
            continue

        p = min(ready, key=lambda x: x[3])
        time += p[2]
        completion[p[0]] = time
        pending.remove(p)

    display("Priority Scheduling", completion)


fcfs()
sjf()
round_robin()
priority()

while True:
    print("\n===== CPU SCHEDULING MENU =====")
    print("1. FCFS")
    print("2. SJF")
    print("3. Round Robin")
    print("4. Priority Scheduling")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        fcfs()
    elif choice == "2":
        sjf()
    elif choice == "3":
        round_robin(2)
    elif choice == "4":
        priority_scheduling()
    elif choice == "5":
        print("Program terminated.")
        break
    else:
        print("Invalid choice.")
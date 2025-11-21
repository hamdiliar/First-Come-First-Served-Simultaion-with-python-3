import sys

def fcfs():
    print("")
    print("""███████╗ ██████╗███████╗███████╗    ██╗  ██╗███╗   ██╗██╗   ██╗
██╔════╝██╔════╝██╔════╝██╔════╝    ██║  ██║████╗  ██║██║   ██║
█████╗  ██║     █████╗  ███████╗    ███████║██╔██╗ ██║██║   ██║
██╔══╝  ██║     ██╔══╝  ╚════██║    ██╔══██║██║╚██╗██║██║   ██║
██║     ╚██████╗██║     ███████║    ██║  ██║██║ ╚████║╚██████╔╝
╚═╝      ╚═════╝╚═╝     ╚══════╝    ╚═╝  ╚═╝╚═╝  ╚═══╝ ╚═════╝ """)

    state = True
    while state:

        print("'First-Come, First-Served' Algorithm Implementation using Python-3")

        while True:
            try:
                firstInp = input("$ Enter Number of Processes: (Press q to quit): ")
                if firstInp.lower() == "q":
                    sys.exit()
                else:
                    n = int(firstInp)

                if n < 0:
                    print("Number of Processes must be a positive integer")
                    continue
                break

            except ValueError:
                print("Number of Processes can only be integer")

        waiting   = []
        turn      = []
        arrival   = []
        burst     = []
        comp      = []
        prcs      = []

        for i in range(n):

            while True:
                try:
                    arrivalInput = input(f"$ Enter arrival time for process {i+1}: ")
                    arrivalTime  = int(arrivalInput)
                    if arrivalTime < 0:
                        print("Arrival time must be a positive integer")
                        continue
                    break
                except ValueError:
                    print("You have to enter a valid value for arrival time")

            while True:
                try:
                    burstInput = input(f"$ Enter burst time for process {i+1}: ")
                    burstTime  = int(burstInput)
                    if burstTime <= 0:
                        print("Burst time must be a positive integer")
                        continue
                    break
                except ValueError:
                    print("You have to enter a valid value for burst time")

            arrival.append(arrivalTime)
            burst.append(burstTime)
            prcs.append([i+1, arrivalTime, burstTime])

        sortedProcess = sorted(prcs, key=lambda prc: prc[1])
        current_time  = 0

        for i in range(n):
            start_time = max(current_time, sortedProcess[i][1])
            completion = start_time + sortedProcess[i][2]
            comp.append(completion)
            current_time = completion

            turn.append(completion - sortedProcess[i][1])
            waiting.append(turn[i] - sortedProcess[i][2])

        avgWaiting = sum(waiting) // n
        avgTurn    = sum(turn)    // n
        print("")
        for i in range(n):
            print(f"Waiting Time for Process {i+1}    : {waiting[i]}")
            print("═" * 40)
            print(f"Turnaround time for Process {i+1} : {turn[i]}")
            print("═" * 40)
            print(f"Response Time for Process {i+1}   : {waiting[i]}")
            print("═" * 40)
        print(f"Average Waiting time : {avgWaiting}")
        print("_" * 40)
        print(f"Average Turnaround time: {avgTurn}")
        print("_" * 40)


if __name__ == "__main__":
    fcfs()

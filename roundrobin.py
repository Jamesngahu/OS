from collections import deque

# Define each process: (Process ID, Arrival Time, Burst Time)
processes = [
    ("P1", 0, 5),
    ("P2", 1, 3),
    ("P3", 2, 1),
    ("P4", 3, 2),
    ("P5", 4, 3)
]

time_quantum = 2
n = len(processes)

# Initialize process info
data = []
for pid, arrival, burst in processes:
    data.append({
        'pid': pid,
        'arrival': arrival,
        'burst': burst,
        'remaining': burst,
        'completion': 0,
        'waiting': 0,
        'turnaround': 0
    })

ready_queue = deque()
current_time = 0
visited = [False]*n
completed = 0

while completed < n:
    # Add processes that have arrived to the queue
    for i, proc in enumerate(data):
        if proc['arrival'] <= current_time and not visited[i] and proc['remaining'] > 0:
            ready_queue.append(i)
            visited[i] = True

    if not ready_queue:
        current_time += 1
        continue

    idx = ready_queue.popleft()
    proc = data[idx]

    exec_time = min(time_quantum, proc['remaining'])
    proc['remaining'] -= exec_time
    prev_time = current_time
    current_time += exec_time

    # Add new arrivals during execution
    for i, p in enumerate(data):
        if (p['arrival'] > prev_time and p['arrival'] <= current_time and not visited[i] and p['remaining'] > 0):
            ready_queue.append(i)
            visited[i] = True

    if proc['remaining'] == 0:
        proc['completion'] = current_time
        proc['turnaround'] = proc['completion'] - proc['arrival']
        proc['waiting'] = proc['turnaround'] - proc['burst']
        completed += 1
    else:
        ready_queue.append(idx)

# Print the results
total_wait = 0
print("PID  Arrival  Burst  Waiting  Turnaround")
for proc in data:
    print(f"{proc['pid']}\t{proc['arrival']}\t {proc['burst']}\t   {proc['waiting']}\t     {proc['turnaround']}")
    total_wait += proc['waiting']

avg_wait = total_wait / n
print(f"\nAverage waiting time: {avg_wait:.2f}")

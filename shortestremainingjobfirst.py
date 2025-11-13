processes = [
    {"pid": "P1", "arrival": 3, "burst": 1},
    {"pid": "P2", "arrival": 1, "burst": 4},
    {"pid": "P3", "arrival": 4, "burst": 2},
    {"pid": "P4", "arrival": 0, "burst": 6},
    {"pid": "P5", "arrival": 2, "burst": 3}
]

n = len(processes)
for p in processes:
    p["remaining"] = p["burst"]
    p["completion"] = 0
    p["waiting"] = 0
    p["turnaround"] = 0
    p["started"] = False

current_time = 0
completed = 0
last_process = None

while completed < n:
    # Find valid processes
    ready = [p for p in processes if p["arrival"] <= current_time and p["remaining"] > 0]
    if ready:
        # Select process with shortest remaining time
        now = min(ready, key=lambda x: x["remaining"])
        now["remaining"] -= 1
        current_time += 1
        if now["remaining"] == 0:
            now["completion"] = current_time
            now["turnaround"] = now["completion"] - now["arrival"]
            now["waiting"] = now["turnaround"] - now["burst"]
            completed += 1
    else:
        # Idle CPU if nothing ready
        current_time += 1

# Output as a table
print("PID  Arrival  Burst  Waiting  Turnaround  Completion")
for p in sorted(processes, key=lambda x: x["pid"]):
    print(f"{p['pid']}\t{p['arrival']}\t   {p['burst']}\t   {p['waiting']}\t      {p['turnaround']}\t        {p['completion']}")

avg_wait = sum(p["waiting"] for p in processes) / n
print(f"\nAverage waiting time: {avg_wait:.2f}")

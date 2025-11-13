# Preemptive Priority Scheduling Simulation (Higher number = Higher priority)
processes = [
    {"pid": "P1", "arrival": 0, "burst": 4, "priority": 2},
    {"pid": "P2", "arrival": 1, "burst": 3, "priority": 3},
    {"pid": "P3", "arrival": 2, "burst": 1, "priority": 4},
    {"pid": "P4", "arrival": 3, "burst": 5, "priority": 5},
    {"pid": "P5", "arrival": 4, "burst": 2, "priority": 5}
]

n = len(processes)
for p in processes:
    p["remaining"] = p["burst"]
    p["completion"] = 0
    p["waiting"] = 0
    p["turnaround"] = 0
    p["done"] = False

current_time = 0
completed = 0
last_pid = None
while completed < n:

    ready = [p for p in processes if p["arrival"] <= current_time and p["remaining"] > 0]
    if ready:
        # Pick process with highest priority, break ties by arrival then PID
        ready.sort(key=lambda x: (-x["priority"], x["arrival"], x["pid"]))
        running = ready[0]
        running["remaining"] -= 1
        last_pid = running["pid"]
        current_time += 1
        if running["remaining"] == 0:
            running["completion"] = current_time
            running["turnaround"] = running["completion"] - running["arrival"]
            running["waiting"] = running["turnaround"] - running["burst"]
            running["done"] = True
            completed += 1
    else:
        current_time += 1


headers = ["PID", "Arrival", "Burst", "Priority", "Waiting", "Turnaround", "Completion"]
rows = [
    [p["pid"], p["arrival"], p["burst"], p["priority"], p["waiting"], p["turnaround"], p["completion"]]
    for p in sorted(processes, key=lambda x: x["pid"])
]
print("\t".join(headers))
for row in rows:
    print("\t".join(str(item) for item in row))

avg_waiting = sum(p["waiting"] for p in processes) / n
print(f"\nAverage waiting time: {avg_waiting:.2f}")

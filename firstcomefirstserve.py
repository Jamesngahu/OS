
processes = [
    ("P1", 0, 8),
    ("P2", 1, 4),
    ("P3", 2, 9),
    ("P4", 3, 5)
]


procs = sorted(processes, key=lambda x: x[1])

time = 0
results = []  # each: {pid, arrival, burst, start, completion, turnaround, waiting}

for pid, arrival, burst in procs:

    start_time = max(time, arrival)
    completion_time = start_time + burst
    turnaround = completion_time - arrival
    waiting = turnaround - burst

    results.append({
        "pid": pid,
        "arrival": arrival,
        "burst": burst,
        "start": start_time,
        "completion": completion_time,
        "turnaround": turnaround,
        "waiting": waiting
    })

    time = completion_time  # next process starts after current completes


header = ["PID", "Arrival", "Burst", "Start", "Completion", "Turnaround", "Waiting"]
widths = [max(len(str(row[k])) for row in results + [{k: h}]) for k, h in zip(
    ["pid","arrival","burst","start","completion","turnaround","waiting"], header
)]
def fmt_row(row):
    keys = ["pid","arrival","burst","start","completion","turnaround","waiting"]
    return "  ".join(str(row[k]).rjust(w) for k, w in zip(keys, widths))

print("  ".join(h.rjust(w) for h, w in zip(header, widths)))
print("-" * (sum(widths) + 2*(len(header)-1)))

total_wait = 0
for r in results:
    print(fmt_row(r))
    total_wait += r["waiting"]

avg_wait = total_wait / len(results)
print(f"\nAverage waiting time: {avg_wait:.2f} ms")

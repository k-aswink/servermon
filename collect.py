import psutil
from tabulate import tabulate
import os
import time

# def get_system_info():
#     cpu_percent = psutil.cpu_percent(interval=1)
#     virtual_memory = psutil.virtual_memory()
#     swap_memory = psutil.swap_memory()

#     print(f"\n=== System Summary ===")
#     print(f"CPU Usage: {cpu_percent}%")
#     print(f"Memory Usage: {virtual_memory.percent}% ({virtual_memory.used // (1024**2)}MB used of {virtual_memory.total // (1024**2)}MB)")
#     print(f"Swap Usage: {swap_memory.percent}% ({swap_memory.used // (1024**2)}MB used of {swap_memory.total // (1024**2)}MB)")

# def get_top_processes(n=5):
#     print(f"\n=== Top {n} Processes by CPU Usage ===")
#     processes = []

#     for proc in psutil.process_iter(['pid', 'name', 'cpu_percent', 'memory_percent']):
#         try:
#             processes.append(proc.info)
#         except (psutil.NoSuchProcess, psutil.AccessDenied):
#             continue

#     # Sort by CPU usage
#     processes = sorted(processes, key=lambda proc: proc['cpu_percent'], reverse=True)
#     # print(processes)

#     # Take top N processes
#     top_n = processes[:n]

#     # Format table
#     table = []
#     for p in top_n:
#         table.append([
#             p['pid'],
#             p['name'],
#             f"{p['cpu_percent']}%",
#             f"{p['memory_percent']:.2f}%"
#         ])

#     # print(tabulate(table, headers=["PID", "Name", "CPU%", "Memory%"]))
#     return tabulate(table, headers=["PID", "Name", "CPU%", "Memory%"])




def top_processes():
    n=5
    print(f"\n=== Top {n} Processes by CPU Usage ===")
    processes = []

    for proc in psutil.process_iter(['pid', 'name', 'cpu_percent', 'memory_percent']):
        try:
            processes.append(proc.info)
        except (psutil.NoSuchProcess, psutil.AccessDenied):
            continue

    # Sort by CPU usage
    processes = sorted(processes, key=lambda proc: proc['cpu_percent'], reverse=True)
    # print(processes)

    # Take top N processes
    top_n = processes[:n]

    # Format table
    table = []
    for p in top_n:
        table.append([
            p['pid'],
            p['name'],
            f"{p['cpu_percent']}%",
            f"{p['memory_percent']:.2f}%"
        ])

    # print(tabulate(table, headers=["PID", "Name", "CPU%", "Memory%"]))
    x_procs = tabulate(table, headers=["PID", "Name", "CPU%", "Memory%"])
    return x_procs



def resource():
    cpu = psutil.cpu_percent(interval=0.5)
    memory = psutil.virtual_memory().percent
    swap = psutil.swap_memory().percent

    return cpu, memory, swap
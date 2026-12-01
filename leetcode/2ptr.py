"""
Exercice — Trouver un créneau disponible pour exécuter un job
Contexte : ton agent LLM doit exécuter un job nécessitant deux ressources simultanément : un worker CPU et un worker GPU.

cpu_slots = [
    [10, 30],
    [40, 70],
    [80, 120]
]

gpu_slots = [
    [0, 15],
    [25, 50],
    [60, 90]
]

duration = 20
=> None

duration = 10 : l'output sera [40, 50]

FYI : sorted ASC for cpu / gpu list

"""

cpu_slots = [
    [10, 30],
    [40, 70],
    [80, 120]
]

gpu_slots = [
    [0, 15],
    [25, 50],
    [60, 90]
]

duration = 10

def find_slot(
    cpu_slots: list[list[int]],
    gpu_slots: list[list[int]],
    duration: int
) -> list[int] | None:
    
    result = []
    i = 0
    j = 0
    while i < len(cpu_slots) and j < len(gpu_slots):
        cpu = cpu_slots[i]
        gpu = gpu_slots[j]

        start = max(cpu[0], gpu[0])
        end = min(cpu[1], gpu[1])
        available_duration = end - start 

        if available_duration >= duration:
            return [start, start + duration]

        if cpu[1] < gpu[1]:
            i += 1
        else:
            j += 1

x = find_slot(cpu_slots, gpu_slots, duration)
print(x)
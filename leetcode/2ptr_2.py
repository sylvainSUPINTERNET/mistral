"""
Tu veux détecter les événements qui se produisent à 5 secondes maximum l'un de l'autre.
"""

api_events = [10, 25, 40, 60, 90]
gpu_events = [12, 22, 43, 80]

max_delay = 5


def ptr(api_ev, gpu_ev, max_delay):
    result = []
    i = 0
    j = 0
    
    while i < len(api_events) and j < len(gpu_ev):
        api = api_ev[i]
        gpu = gpu_ev[j]
        if abs(api-gpu) <= max_delay:
            result.append([api, gpu])
            i+=1
            j+=1
        else:
            if api < gpu:
                i+=1
            else:
                j+=1
    return result
    

r = ptr(api_events, gpu_events, max_delay)
print(r)
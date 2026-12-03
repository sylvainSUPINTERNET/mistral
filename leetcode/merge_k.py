import heapq

A = [1, 100, 200]
B = [2, 3, 4]

hp = []
i = 0  # Pointeur A
j = 0  # Pointeur B

# On insère les premiers éléments
heapq.heappush(hp, (A[i], "A"))
heapq.heappush(hp, (B[j], "B"))

result = []
while hp:
    min_val, index = heapq.heappop(hp)
    result.append(min_val)
    print(f"min_val: {min_val}, index: {index}")

    if index == "A" and i + 1 < len(A):
        i += 1
        heapq.heappush(hp, (A[i], "A"))

    elif index == "B" and j + 1 < len(B):
        j += 1
        heapq.heappush(hp, (B[j], "B"))

print(result)
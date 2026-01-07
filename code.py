import time
import math
import matplotlib.pyplot as plt

plt.style.use('dark_background')

# Common sorted list of size 20
arr = list(range(20))
target = 19  # worst-case element

# 1. Linear Search
def linear_search(arr, x):
    for i in arr:
        if i == x:
            return True
    return False

# 2. Sentinel Linear Search
def sentinel_search(arr, x):
    a = arr.copy()
    a.append(x)
    i = 0
    while a[i] != x:
        i += 1
    return i < len(arr)

# 3. Binary Search (Iterative)
def binary_search(arr, x):
    l, r = 0, len(arr) - 1
    while l <= r:
        m = (l + r) // 2
        if arr[m] == x:
            return True
        elif arr[m] < x:
            l = m + 1
        else:
            r = m - 1
    return False

# 4. Binary Search (Recursive)
def binary_search_recursive(arr, l, r, x):
    if l > r:
        return False
    m = (l + r) // 2
    if arr[m] == x:
        return True
    elif arr[m] < x:
        return binary_search_recursive(arr, m + 1, r, x)
    else:
        return binary_search_recursive(arr, l, m - 1, x)

# 5. Jump Search
def jump_search(arr, x):
    n = len(arr)
    step = int(math.sqrt(n))
    prev = 0
    while arr[min(step, n) - 1] < x:
        prev = step
        step += int(math.sqrt(n))
        if prev >= n:
            return False
    for i in range(prev, min(step, n)):
        if arr[i] == x:
            return True
    return False

# 6. Interpolation Search
def interpolation_search(arr, x):
    low, high = 0, len(arr) - 1
    while low <= high and x >= arr[low] and x <= arr[high]:
        pos = low + ((high - low) * (x - arr[low]) //
                     (arr[high] - arr[low]))
        if arr[pos] == x:
            return True
        if arr[pos] < x:
            low = pos + 1
        else:
            high = pos - 1
    return False

# 7. Exponential Search
def exponential_search(arr, x):
    if arr[0] == x:
        return True
    i = 1
    while i < len(arr) and arr[i] <= x:
        i *= 2
    return binary_search(arr[:i], x)

# 8. Ternary Search
def ternary_search(arr, l, r, x):
    if l > r:
        return False
    mid1 = l + (r - l) // 3
    mid2 = r - (r - l) // 3
    if arr[mid1] == x or arr[mid2] == x:
        return True
    if x < arr[mid1]:
        return ternary_search(arr, l, mid1 - 1, x)
    elif x > arr[mid2]:
        return ternary_search(arr, mid2 + 1, r, x)
    else:
        return ternary_search(arr, mid1 + 1, mid2 - 1, x)

# 9. Fibonacci Search
def fibonacci_search(arr, x):
    n = len(arr)
    fibMMm2 = 0
    fibMMm1 = 1
    fibM = fibMMm2 + fibMMm1
    while fibM < n:
        fibMMm2 = fibMMm1
        fibMMm1 = fibM
        fibM = fibMMm2 + fibMMm1
    offset = -1
    while fibM > 1:
        i = min(offset + fibMMm2, n - 1)
        if arr[i] < x:
            fibM = fibMMm1
            fibMMm1 = fibMMm2
            fibMMm2 = fibM - fibMMm1
            offset = i
        elif arr[i] > x:
            fibM = fibMMm2
            fibMMm1 -= fibMMm2
            fibMMm2 = fibM - fibMMm1
        else:
            return True
    return False

# 10. Hash Search
hash_table = {v: True for v in arr}
def hash_search(table, x):
    return x in table

# Measure execution times
algorithms = {
    "Linear": lambda: linear_search(arr, target),
    "Sentinel Linear": lambda: sentinel_search(arr, target),
    "Binary Iterative": lambda: binary_search(arr, target),
    "Binary Recursive": lambda: binary_search_recursive(arr, 0, len(arr)-1, target),
    "Jump": lambda: jump_search(arr, target),
    "Interpolation": lambda: interpolation_search(arr, target),
    "Exponential": lambda: exponential_search(arr, target),
    "Ternary": lambda: ternary_search(arr, 0, len(arr)-1, target),
    "Fibonacci": lambda: fibonacci_search(arr, target),
    "Hash": lambda: hash_search(hash_table, target)
}

times = []

for algo in algorithms.values():
    start = time.perf_counter()
    algo()
    times.append(time.perf_counter() - start)

# Plot
plt.bar(algorithms.keys(), times)
plt.xticks(rotation=45)
plt.ylabel("Time Taken (seconds)")
plt.title("Comparison of Finding Element Algorithms")
plt.tight_layout()
plt.show()

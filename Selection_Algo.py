import random
import time
import numpy as np
import matplotlib.pyplot as plt

# -----------------------------
# 1. Deterministic Selection (Median of Medians)
# -----------------------------
def partition(arr, pivot):
    """Partition array into <, =, > pivot."""
    low = [x for x in arr if x < pivot]
    equal = [x for x in arr if x == pivot]
    high = [x for x in arr if x > pivot]
    return low, equal, high

def median_of_medians(arr, k):
    """
    Deterministic selection algorithm (Median of Medians)
    Finds the k-th smallest element in arr (1-indexed)
    """
    n = len(arr)
    if n <= 5:
        return sorted(arr)[k - 1]
    
    # Step 1: Divide arr into groups of 5 and find medians
    groups = [arr[i:i+5] for i in range(0, n, 5)]
    medians = [sorted(group)[len(group)//2] for group in groups]
    
    # Step 2: Find median of medians recursively
    pivot = median_of_medians(medians, len(medians)//2 + 1)
    
    # Step 3: Partition based on pivot
    low, equal, high = partition(arr, pivot)
    
    # Step 4: Recurse in appropriate partition
    if k <= len(low):
        return median_of_medians(low, k)
    elif k <= len(low) + len(equal):
        return pivot
    else:
        return median_of_medians(high, k - len(low) - len(equal))

# -----------------------------
# 2. Randomized Selection (Quickselect)
# -----------------------------
def randomized_select(arr, k):
    """
    Randomized Quickselect algorithm
    Finds the k-th smallest element in arr (1-indexed)
    """
    if len(arr) == 1:
        return arr[0]
    
    pivot = random.choice(arr)
    low, equal, high = partition(arr, pivot)
    
    if k <= len(low):
        return randomized_select(low, k)
    elif k <= len(low) + len(equal):
        return pivot
    else:
        return randomized_select(high, k - len(low) - len(equal))

# -----------------------------
# 3. Empirical Analysis
# -----------------------------
def test_runtime(algorithm, arr_sizes, distribution="random", trials=5):
    """
    Measures average runtime for each input size for a given algorithm.
    """
    results = []
    for n in arr_sizes:
        total_time = 0
        for _ in range(trials):
            if distribution == "random":
                arr = [random.randint(0, n) for _ in range(n)]
            elif distribution == "sorted":
                arr = list(range(n))
            elif distribution == "reversed":
                arr = list(range(n, 0, -1))
            else:
                raise ValueError("Invalid distribution type.")
            
            k = n // 2  # median element
            start = time.time()
            algorithm(arr[:], k)
            end = time.time()
            total_time += (end - start)
        
        avg_time = total_time / trials
        results.append(avg_time)
    return results

# -----------------------------
# 4. Run experiments and collect data
# -----------------------------
arr_sizes = [100, 500, 1000, 5000, 10000]
distributions = ["random", "sorted", "reversed"]

deterministic_results = {}
randomized_results = {}

for dist in distributions:
    deterministic_results[dist] = test_runtime(median_of_medians, arr_sizes, dist)
    randomized_results[dist] = test_runtime(randomized_select, arr_sizes, dist)

# -----------------------------
# 5. Print results in table form
# -----------------------------
print("Empirical Runtime Results (seconds)\n")
print(f"{'Input Size':<12}{'Distribution':<12}{'Deterministic':<18}{'Randomized':<12}")
print("-" * 60)
for i, n in enumerate(arr_sizes):
    for dist in distributions:
        print(f"{n:<12}{dist:<12}{deterministic_results[dist][i]:<18.6f}{randomized_results[dist][i]:<12.6f}")

# -----------------------------
# 6. (Optional) Plot comparison graph
# -----------------------------
plt.figure(figsize=(8,5))
for dist in distributions:
    plt.plot(arr_sizes, deterministic_results[dist], 'o-', label=f'Deterministic ({dist})')
    plt.plot(arr_sizes, randomized_results[dist], 's--', label=f'Randomized ({dist})')
plt.xlabel('Input Size (n)')
plt.ylabel('Average Runtime (seconds)')
plt.title('Runtime Comparison: Deterministic vs Randomized Selection')
plt.legend()
plt.grid(True)
plt.show()

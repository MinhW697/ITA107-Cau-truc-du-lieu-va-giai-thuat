def two_sum_quadratic(arr, target):
    n = len(arr)
    for i in range(n):
        for j in range(i+1, n):
            if arr[i] + arr[j] == target:
                return (i,j)
    return None

# Độ phức tạp: O(n^2).
# Giải thích: Vì vòng ngoài chạy n lần, vòng trong cũng chạy n lần nên độ phức tạp là O(n^2).

def two_sum_linear(arr, target):
    seen = {}
    for i in range(len(arr)):
        complement = target - arr[i]
        if complement in seen:
            return (seen[complement],i)
        else:
            seen[arr[i]] = i 
    return None

import time
import random

arr = list(range(10000))
random.shuffle(arr)
target = arr[123] + arr[8786]

# Cách 1
start = time.time()
result1 = two_sum_quadratic(arr, target)
time1 = time.time()-start
print("Kết quả cách 1", result1)
print(f"Tốc độ cách 1: {time1: .12f} giây")

# Cách 2
start = time.time()
result2 = two_sum_linear(arr, target)
time2 = time.time()-start
print("Kết quả cách 2", result2)
print(f"Tốc độ cách 2: {time2: .12f} giây")
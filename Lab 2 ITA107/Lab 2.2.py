def fibonacci_naive(n):
    # Base case:
    if n <= 1:
        return n
    # Recursive case:
    return fibonacci_naive(n-1) + fibonacci_naive(n-2)

# Độ phức tạp: O(2^n)
# Giải thích: số lần gọi hàm sẽ tỉ lệ thuận với 2^0 + 2^1 + 2^2 + ... + 2^n. 

def fibonacci_memo(n, memo = None):
    if memo is None:
        memo = {}
    if n in memo:
        return memo[n]
    # Base case:
    if n <= 1:
        memo[n] = n
        return memo[n]
    
    # Recursive case:
    memo[n] = fibonacci_memo(n-1, memo) + fibonacci_memo(n-2, memo)
    return memo[n]

# Test case
print("---So sánh hiệu suất---")
import time
n = 35
# Cách 1:
start = time.time()
result1 = fibonacci_naive(n)
time1 = time.time() - start
print("Kết quả:", result1)
print(f"Tốc độ xử lí cách 1: {time1: .8f} giây")

# Cách 2:
start = time.time()
result2 = fibonacci_memo(n)
time2 = time.time() - start
print("Kết quả:", result2)
print(f'Tốc độ xử lí cách 2: {time2: .8f} giây')

def fibonacci_iterative(n):
    if n <= 1:
        return n
    prev = 0 
    curr = 1
    for i in range(2,n):
        next_val = prev + curr
        prev = curr
        curr = next_val
    return curr 



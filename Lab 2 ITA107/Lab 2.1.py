def sum_to_n(n):
    # Base case:
    if n == 1:
        return 1
    if n == 0:
        return 0
    
    # Recursive case:
    return n + sum_to_n(n - 1)

# Độ phức tạp: O(n).
# Giải thích: Hàm gọi đệ quy n lần, mỗi lần thực hiện 1 phép cộng.

def power(n,k):
    # Base case:
    if k == 0:
        return 1
    if n == 0:
        return 0
    
    # Recursive case:
    return n * power(n, k-1)

# Độ phức tạp: O(k).
# Giải thích: Hàm gọi đệ quy k lần.

def reverse_string(s):
    # Base case:
    if len(s) <= 1:
        return s
    
    # Recursive case:
    return reverse_string(s[1:]) + s[0]

# Độ phức tạp: O(n).
# Giải thích: gọi n lần đệ quy với n = len(s).

def palindrome(s):
    # Base case:
    if len(s) == 0 or len(s) == 1:
        return True
    if s[0] != s[-1]:
        return False

    # Recursive case:
    return palindrome(s[1:-1])
# Độ phức tạp: O(n).
# Giải thích: tối đa n/2 lần so sánh. Độ phức tạp vẫn là O(n).



    
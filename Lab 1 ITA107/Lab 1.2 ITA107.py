def snippet_5(n):
    total = 0
    for i in range(n):
        for j in range(i):
            total += 1
        return total 
# Độ phức tạp: O(n^2)
# Giải thích: vòng ngoài chạy n lần (0,1,2,3,...,n-1), vòng trong chạy phụ thuộc vào biến i. Tổng số lần lặp = n(n-1)/2 = (n^2-n)/2.

def snippet_6(n):
    k = 1
    total = 0
    while k < n:
        for i in range(n):
            total += 1
        k = k*2
    return total 
# Độ phức tạp: O(n log n)
# Giải thích: mỗi lần vòng while chạy là k*2, số lần lặp của vòng while khoảng log(n). Vòng for bên trong chạy n lần. Tổng số bước = n * log(n) = O(n log n).

def snippet_7(arr):
    count = 0
    for x in arr:
        if x in arr:
            count += 1
    return count 
# Độ phức tạp: O(n^2)
# Giải thích: vòng for chạy n lần. If bên trong phải duyệt cả list. Tổng thời gian = n*n = n^2    

def snippet_8(arr):
    s = set(arr)
    count = 0
    for x in arr:
        if x in s:
            count += 1
    return count 
# Độ phức tạp: O(n)
# Giải thích: Việc chuyển đổi mảng thành set mất O(n) thời gian, và vòng lặp qua n phần tử để kiểm tra sự tồn tại trong set (mỗi lần mất O(1)) cũng tốn O(n) thời gian.
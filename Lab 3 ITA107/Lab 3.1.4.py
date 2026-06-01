def binary_strings(n):
 """
 Tìm tất cả chuỗi nhị phân độ dài n
 """
 result = []
 
 def backtrack(path):
    # Base case: Đủ n ký tự
    if len(path) == n:
     result.append(''.join(path))
     return
    
    # Thử cả '0' và '1'
    for choice in ['0', '1']:
    # CHOOSE
        path.append(choice)
        
        # EXPLORE
        backtrack(path)
        
        # UNCHOOSE
        path.pop()
    
 backtrack([])
 return result
 
# Test
print("\n=== Test Binary Strings ===")
result1 = binary_strings(3)
print(f"Chuỗi nhị phân độ dài 3: {result1}")
print(f"Số chuỗi: {len(result1)}") # Kỳ vọng: 8 (= 2^3)
result2 = binary_strings(2)
print(f"\nChuỗi nhị phân độ dài 2: {result2}")
print(f"Số chuỗi: {len(result2)}") # Kỳ vọng: 4 (= 2^2)
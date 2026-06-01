def merge_sort(arr):
    # Base case:
    if len(arr) <= 1:
        return arr
    
    mid = len(arr)//2
    left = arr[:mid]
    right = arr[mid:]

    left_sorted = merge_sort(left)
    right_sorted = merge_sort(right)
    return merge(left_sorted,right_sorted)

def merge(left,right):
    result = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j +=1

    result.extend(left[i:])
    result.extend(right[j:])

    return result

#arr = [64,34,25,12,22,11,90]
#sorted_arr = merge_sort(arr)
#print(f'Mảng sau khi sắp xếp : {sorted_arr}')

import time
import random

arr_small = [random.randint(1,1000) for _ in range(100)]
arr_large = [random.randint(1,10000) for _ in range(5000)]

# Đo thời gian với mảng nhỏ
start = time.time()
sorted_small = merge_sort(arr_small.copy())
time_small = time.time()-start
print(f'Thời gian sắp xếp 100 phần tử: {time_small: .6f}s')

# Đo thời gian với mảng lớn:
start = time.time()
sorted_large = merge_sort(arr_large.copy())
time_large = time.time()-start
print(f'Thời gian sắp xếp 5000 phần tử: {time_large: .6f}s')

# So sánh với Python buil-in sort:
start = time.time()
sorted_builtin = sorted(arr_large)
time_builtin = time.time()-start
print(f'Thời gian Python sorted(): {time_builtin: .6f}s')


            


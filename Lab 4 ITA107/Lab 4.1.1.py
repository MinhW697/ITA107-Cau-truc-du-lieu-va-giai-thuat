def activity_selection(activities):
    """
    Chọn số lượng hoạt động tối đa không chồng lấp
    Chiến lược: Chọn kết thúc sớm nhất (earliest finish time)
    """
    if not activities:
        return []
    
    # Bước 1: Sort theo finish time (phần tử thứ 2 trong tuple)
    activities.sort(key=lambda x: x[1])
    
    # Bước 2: Chọn hoạt động đầu tiên (kết thúc sớm nhất)
    selected = [activities[0]]
    last_finish = activities[0][1]
    
    # Bước 3: Loop qua các hoạt động còn lại
    for i in range(1, len(activities)):
        start, finish = activities[i]
        
        # Nếu thời gian bắt đầu >= thời gian kết thúc của hoạt động trước -> Chọn
        if start >= last_finish:
            selected.append((start, finish))
            last_finish = finish  # Cập nhật mốc kết thúc mới
            
    return selected

# Test case 1
print("=== Test Activity Selection ===")
activities1 = [
 (1, 4), # A1
 (3, 5), # A2
 (0, 6), # A3
 (5, 7), # A4
 (3, 9), # A5
 (5, 9), # A6
 (6, 10), # A7
 (8, 11), # A8
 (8, 12), # A9
 (2, 14), # A10
 (12, 16) # A11
]
result1 = activity_selection(activities1)
print(f"Hoạt động được chọn: {result1}")
print(f"Số lượng: {len(result1)}") # Kỳ vọng: 4
# Test case 2
activities2 = [
 (1, 3),
 (2, 4),
 (3, 5),
 (4, 6)
]
result2 = activity_selection(activities2)
print(f"\nHoạt động được chọn: {result2}")
print(f"Số lượng: {len(result2)}") # Kỳ vọng: 2

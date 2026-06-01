def activity_selection(intervals):
    """Hàm bổ trợ: Tìm số khoảng tối đa có thể giữ lại mà không chồng lấp."""
    # Sắp xếp các khoảng thời gian theo thời gian kết thúc (end) tăng dần
    intervals.sort(key=lambda x: x[1])
    
    max_keep = [intervals[0]]
    prev_end = intervals[0][1]
    
    for i in range(1, len(intervals)):
        start, end = intervals[i]
        # Nếu khoảng hiện tại bắt đầu sau hoặc đúng bằng lúc khoảng trước kết thúc
        if start >= prev_end:
            max_keep.append(intervals[i])
            prev_end = end  # Cập nhật thời gian kết thúc mới
            
    return max_keep


def min_intervals_remove(intervals):
    """Tìm số khoảng thời gian ít nhất cần xóa để không chồng lấp."""
    if not intervals:
        return 0

    max_keep = activity_selection(intervals)
    num_remove = len(intervals) - len(max_keep)

    return num_remove

# Test case 1
print("\n=== Test Minimum Intervals Remove ===")
intervals1 = [
 (1, 2),
 (2, 3),
 (3, 4),
 (1, 3)
]
result1 = min_intervals_remove(intervals1)
print(f"Intervals: {intervals1}")
print(f"Số khoảng cần xóa: {result1}")
print(f"Giải thích: Có thể giữ 3 khoảng [1,2], [2,3], [3,4]")
print(f" → Xóa 1 khoảng [1,3]")
# Kỳ vọng: 1
# Test case 2
intervals2 = [
 (1, 2),
 (1, 2),
 (1, 2)
]
result2 = min_intervals_remove(intervals2)
print(f"\nIntervals: {intervals2}")
print(f"Số khoảng cần xóa: {result2}")
print(f"Giải thích: Chỉ giữ được 1 khoảng → xóa 2")
# Kỳ vọng: 2
# Test case 3
intervals3 = [
 (1, 100),
 (11, 22),
 (1, 11),
 (2, 12)
]
result3 = min_intervals_remove(intervals3)
print(f"\nIntervals: {intervals3}")
print(f"Số khoảng cần xóa: {result3}")
# Kỳ vọng: 2
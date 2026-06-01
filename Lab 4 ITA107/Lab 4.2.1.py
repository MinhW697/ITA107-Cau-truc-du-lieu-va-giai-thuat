import heapq

def min_meeting_rooms(meetings):

    if not meetings:
        return 0
        
    # 1. Sort các cuộc họp theo thời gian bắt đầu (start time)
    meetings.sort(key=lambda x: x[0])
    
    # Heap (Min-Heap) dùng để lưu 'end time' của các phòng đang được sử dụng
    heap = []
    
    # 2. Thêm thời gian kết thúc của cuộc họp đầu tiên vào heap
    heapq.heappush(heap, meetings[0][1])
    
    # 3. Duyệt qua các cuộc họp còn lại
    for i in range(1, len(meetings)):
        start, end = meetings[i]
        
        # Nếu cuộc họp hiện tại bắt đầu SAU HOẶC NGAY KHI phòng có cuộc họp 
        # kết thúc sớm nhất trống (giá trị nhỏ nhất ở đỉnh heap: heap[0])
        if start >= heap[0]:
            # Tái sử dụng phòng này bằng cách giải phóng (pop) cuộc họp cũ ra
            heapq.heappop(heap)
            
        # Thêm thời gian kết thúc của cuộc họp hiện tại vào heap
        # - Nếu giải phóng phòng ở trên: heap giữ nguyên kích thước (đổi end time)
        # - Nếu không giải phóng: heap tăng kích thước lên 1 (phải mở thêm phòng mới)
        heapq.heappush(heap, end)
        
    # Số lượng phòng họp tối thiểu chính là số phòng tối đa bị trùng lịch cùng lúc (kích thước heap)
    return len(heap)


# --- Đoạn code chạy thử (Test) ---
if __name__ == "__main__":
    print("=== Test Meeting Rooms ===")
    
    # Test case 1: Các cuộc họp chồng chéo nhau
    # [0, 30] cần 1 phòng. [5, 10] trùng góc -> cần phòng 2. [15, 20] trùng góc phòng 1 -> dùng phòng 2.
    meetings1 = [[0, 30], [5, 10], [15, 20]]
    res1 = min_meeting_rooms(meetings1)
    print(f"Lịch họp 1: {meetings1} -> Số phòng cần: {res1}") # Kỳ vọng: 2
    
    # Test case 2: Các cuộc họp nối đuôi nhau, không trùng
    meetings2 = [[7, 10], [2, 4]]
    res2 = min_meeting_rooms(meetings2)
    print(f"Lịch họp 2: {meetings2} -> Số phòng cần: {res2}") # Kỳ vọng: 1
    
    # Test case 3: Phức tạp hơn
    meetings3 = [[1, 4], [2, 8], [3, 6], [5, 7]]
    res3 = min_meeting_rooms(meetings3)
    print(f"Lịch họp 3: {meetings3} -> Số phòng cần: {res3}") # Kỳ vọng: 3

# Sử dụng heap vì bản chất của heap phù hợp với tư duy "phòng nào trống trước" và tốc độ xử lí sẽ nhanh hơn nhiều so với các thuật toán thông thường.
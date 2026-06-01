def manhattan_distance(p1, p2):
    """Tính khoảng cách Manhattan giữa 2 điểm"""
    return abs(p1[0] - p2[0]) + abs(p1[1] - p2[1])


def assign_bikes(workers, bikes):
    """
    Ghép mỗi worker với 1 bike sao cho tổng khoảng cách Manhattan nhỏ nhất
    bằng chiến lược Greedy + Sorting.
    
    Trả về mảng result trong đó result[i] là chỉ số của chiếc xe (bike_idx) 
    được phân cho worker thứ i.
    """
    # Bước 1: Tính tất cả khoảng cách Manhattan giữa mọi cặp (worker, bike)
    # Lưu dưới dạng tuple: (distance, worker_idx, bike_idx)
    all_pairs = []
    
    for w_idx, worker in enumerate(workers):
        for b_idx, bike in enumerate(bikes):
            dist = manhattan_distance(worker, bike)
            all_pairs.append((dist, w_idx, b_idx))
            
    # Bước 2: Sort theo các tiêu chí ưu tiên tăng dần:
    # 1. Khoảng cách nhỏ nhất
    # 2. Nếu khoảng cách bằng nhau -> Ưu tiên worker có chỉ số nhỏ hơn
    # 3. Nếu vẫn bằng nhau -> Ưu tiên bike có chỉ số nhỏ hơn
    all_pairs.sort(key=lambda x: (x[0], x[1], x[2]))
    
    # Khởi tạo mảng lưu kết quả và mảng đánh dấu
    result = [-1] * len(workers)
    worker_assigned = [False] * len(workers)
    bike_assigned = [False] * len(bikes)
    
    # đếm số lượng worker đã được phát xe
    assigned_count = 0 
    
    # Bước 3: Greedy chọn cặp gần nhất chưa dùng
    for dist, w_idx, b_idx in all_pairs:
        # Nếu cả worker này và bike này đều CHƯA được ghép cặp
        if not worker_assigned[w_idx] and not bike_assigned[b_idx]:
            # Tiến hành ghép cặp
            result[w_idx] = b_idx
            worker_assigned[w_idx] = True
            bike_assigned[b_idx] = True
            assigned_count += 1
            
            # Nếu tất cả các worker đều đã có xe -> dừng sớm cho tối ưu
            if assigned_count == len(workers):
                break
                
    return result


# --- Đoạn code chạy thử (Test) ---
if __name__ == "__main__":
    print("=== Test Assign Bikes (Greedy) ===")
    
    # Tọa độ (X, Y) của các workers và bikes
    workers = [[0, 0], [2, 1]]
    bikes = [[1, 2], [3, 3]]
    
    print(f"Vị trí Workers: {workers}")
    print(f"Vị trí Bikes  : {bikes}")
    
    assignment = assign_bikes(workers, bikes)
    print(f"\nKết quả phân xe máy (Greedy): {assignment}")
    # Giải thích kết quả:
    # worker 0 ghép với bike 1 (khoảng cách |0-3| + |0-3| = 6 hoặc |0-1| + |0-2| = 3)
    # Thuật toán sẽ tính toán và đưa ra danh sách tối ưu nhất theo từng cặp.
    
    for w, b in enumerate(assignment):
        w_pos = workers[w]
        b_pos = bikes[b]
        dist = manhattan_distance(w_pos, b_pos)
        print(f"-> Worker {w} {w_pos} lấy Bike {b} {b_pos} | Khoảng cách: {dist}")
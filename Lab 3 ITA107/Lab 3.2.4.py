import time

class Counter:
    """Class để đếm số lần gọi hàm"""
    def __init__(self):
        self.total_calls = 0
        self.solutions = 0

    def report(self):
        print(f"-> Tổng số lần gọi hàm (Nodes): {self.total_calls}") 
        print(f"-> Số giải pháp tìm được: {self.solutions}")


# ==========================================
# 1. PHIÊN BẢN KHÔNG CÓ PRUNING
# ==========================================
def is_valid_board(board, n):
    """Kiểm tra toàn bộ bàn cờ bằng cách duyệt tất cả các cặp quân hậu"""
    for r1 in range(n):
        for r2 in range(r1 + 1, n):
            c1 = board[r1]
            c2 = board[r2]
            if c1 == c2 or abs(r1 - r2) == abs(c1 - c2):
                return False
    return True

def solve_n_queens_no_pruning(n):
    counter = Counter()
    result = []
    board = []
    
    def backtrack(row):
        counter.total_calls += 1
        if row == n:
            if is_valid_board(board, n):
                result.append(board.copy())
                counter.solutions += 1
            return
            
        for col in range(n):
            board.append(col)
            backtrack(row + 1)
            board.pop()

    backtrack(0)
    counter.report()
    return result


# ==========================================
# 2. PHIÊN BẢN CÓ PRUNING
# ==========================================
def is_safe(board, row, col, n):
    """Kiểm tra điều kiện an toàn trước khi đặt"""
    for r in range(row):
        c = board[r]
        if c == col or abs(r - row) == abs(c - col):
            return False
    return True

def solve_n_queens_with_pruning(n):
    counter = Counter()
    result = []
    board = []
    
    def backtrack(row):
        counter.total_calls += 1
        if row == n:
            result.append(board.copy())
            counter.solutions += 1 
            return
            
        for col in range(n):
            if is_safe(board, row, col, n):
                board.append(col)
                backtrack(row + 1)
                board.pop()

    backtrack(0)
    counter.report()
    return result


# ==========================================
# 3. HÀM IN BÀN CỜ VÀ SO SÁNH
# ==========================================
def print_board(board, n):
    """In cấu hình mảng [c1, c2, ...] thành ma trận trực quan"""
    for r in range(n):
        row_str = ["."] * n
        row_str[board[r]] = "Q"
        print(" ".join(row_str))


def compare_n_queens(n):
    print(f"\n{'='*50}") 
    print(f"So sánh N-Queens với N={n}")
    print(f"{'='*50}")
    
    # Test không có pruning
    print("\n[1] KHÔNG có pruning:")
    start = time.time()
    result1 = solve_n_queens_no_pruning(n)
    time1 = time.time() - start
    print(f"Thời gian chạy: {time1:.6f}s")
    
    # Test có pruning
    print("\n[2] CÓ pruning:")
    start = time.time()
    result2 = solve_n_queens_with_pruning(n)
    time2 = time.time() - start
    print(f"Thời gian chạy: {time2:.6f}s")
    
    # In kết quả so sánh tốc độ
    # Tránh lỗi chia cho 0 nếu time2 quá nhỏ (bằng 0.0)
    if time2 > 0:
        print(f"\nTốc độ phiên bản Pruning nhanh hơn: {time1/time2:.2f}x")
    else:
        print(f"\nPhiên bản Pruning chạy quá nhanh (gần như 0s)")
        
    # In một giải pháp mẫu
    if len(result2) > 0:
        print(f"\nMột giải pháp mẫu cho {n}-Queens:")
        print_board(result2[0], n)


# --- Chạy thử nghiệm với N=4 và N=6 ---
if __name__ == "__main__":
    compare_n_queens(4)
    compare_n_queens(6)
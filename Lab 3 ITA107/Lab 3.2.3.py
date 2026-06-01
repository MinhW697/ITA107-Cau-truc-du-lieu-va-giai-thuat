class Counter:
    """Class để đếm số lần gọi hàm"""
    def __init__(self):
        self.total_calls = 0
        self.solutions = 0

    def report(self):
        print(f"Tổng số lần gọi: {self.total_calls}") 
        print(f"Số giải pháp tìm được: {self.solutions}")


def is_safe(board, row, col, n):
    """
    Kiểm tra xem có thể đặt quân hậu ở hàng 'row', cột 'col' hay không
    bằng cách so sánh với các quân hậu đã đặt ở các hàng phía trên (từ 0 đến row-1).
    """
    for r in range(row):
        c = board[r]
        
        # 1. Kiểm tra trùng cột
        # 2. Kiểm tra trùng đường chéo chéo: |r - row| == |c - col|
        if c == col or abs(r - row) == abs(c - col):
            return False  # Không an toàn
            
    return True  # An toàn để đặt


def solve_n_queens_with_pruning(n):
    """
    N-Queens CÓ pruning (kiểm tra điều kiện an toàn TRƯỚC khi đệ quy)
    """
    counter = Counter()
    result = []
    board = []

    def backtrack(row):
        counter.total_calls += 1

        # Base case: Đã đặt thành công n quân hậu hợp lệ
        if row == n:
            # Lưu lại trạng thái bàn cờ dưới dạng trực quan (chuỗi) giống bài trước
            solution = []
            for r in range(n):
                row_str = ["."] * n
                row_str[board[r]] = "Q"
                solution.append(" ".join(row_str))
            result.append(solution)
            
            counter.solutions += 1 
            return

        # Thử từng cột từ 0 đến n-1
        for col in range(n):
            # PRUNING: Chỉ đi tiếp nếu vị trí này an toàn
            if is_safe(board, row, col, n):
                # CHOOSE
                board.append(col)

                # EXPLORE
                backtrack(row + 1)

                # UNCHOOSE
                board.pop()

    # Bắt đầu gọi từ hàng 0
    backtrack(0)
    
    counter.report()
    return result


# --- Đoạn code chạy thử (Test) ---
if __name__ == "__main__":
    N = 4
    print(f"=== Chạy thử bài toán {N}-Queens CÓ CẮT TỈA (PRUNING) ===")
    solutions = solve_n_queens_with_pruning(N)
    
    print(f"\nChi tiết các giải pháp tìm được:")
    for i, sol in enumerate(solutions, 1):
        print(f"Giải pháp {i}:")
        for row in sol:
            print(row)
        print("-" * 15)
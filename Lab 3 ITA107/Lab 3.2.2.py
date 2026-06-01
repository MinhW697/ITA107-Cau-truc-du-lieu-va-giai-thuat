class Counter:
    """Class để đếm số lần gọi hàm"""
    def __init__(self):
        self.total_calls = 0
        self.solutions = 0

    def report(self):
        print(f"Tổng số lần gọi: {self.total_calls}") 
        print(f"Số giải pháp tìm được: {self.solutions}")


def solve_n_queens_no_pruning(n):
    """
    N-Queens KHÔNG có pruning (Kiểm tra tính hợp lệ ở Base Case)
    """
    counter = Counter()
    result = []
    board = []  # board[r] = c nghĩa là quân hậu ở hàng r nằm ở cột c

    def is_valid_board(b):
        """Kiểm tra toàn bộ bàn cờ xem có quân hậu nào tấn công nhau không"""
        for r1 in range(n):
            for r2 in range(r1 + 1, n):
                c1 = b[r1]
                c2 = b[r2]
                # 1. Kiểm tra trùng cột
                # 2. Kiểm tra trùng đường chéo: |r1 - r2| == |c1 - c2|
                if c1 == c2 or abs(r1 - r2) == abs(c1 - c2):
                    return False
        return True

    def backtrack(row):
        counter.total_calls += 1

        # Base case: Đã đặt đủ n quân hậu
        if row == n:
            # KIỂM TRA BOARD CÓ HỢP LỆ KHÔNG
            if is_valid_board(board):
                # Nếu hợp lệ -> chuyển đổi board thành dạng chuỗi trực quan để lưu
                solution = []
                for r in range(n):
                    row_str = ["."] * n
                    row_str[board[r]] = "Q"
                    solution.append(" ".join(row_str))
                result.append(solution)
                counter.solutions += 1
            return

        # Thử tất cả cột (0 đến n-1) - KHÔNG kiểm tra is_safe trước
        for col in range(n):
            # CHOOSE
            board.append(col)

            # EXPLORE
            backtrack(row + 1)

            # UNCHOOSE 
            board.pop()

    # Bắt đầu thuật toán quay lui từ hàng 0
    backtrack(0)
    
    # Báo cáo kết quả đếm
    counter.report()
    return result

# Kiểm tra board hợp lệ
def is_valid_board(board):
  
    n = len(board)
    
    # Duyệt qua từng cặp hàng (r1, r2) sao cho r1 luôn nhỏ hơn r2 để tránh lặp cặp trùng
    for r1 in range(n):
        for r2 in range(r1 + 1, n):
            c1 = board[r1]
            c2 = board[r2]
            
            # 1. Kiểm tra xem có trùng cột không
            if c1 == c2:
                return False
                
            # 2. Kiểm tra xem có trùng đường chéo không
            if abs(r1 - r2) == abs(c1 - c2):
                return False
                
    # Nếu duyệt qua tất cả các cặp mà không phạm quy -> Bàn cờ hợp lệ
    return True

# --- Đoạn code chạy thử (Test) ---
if __name__ == "__main__":
    N = 4
    print(f"=== Chạy thử bài toán {N}-Queens không cắt tỉa ===")
    solutions = solve_n_queens_no_pruning(N)
    
    print(f"\nChi tiết các giải pháp tìm được:")
    for i, sol in enumerate(solutions, 1):
        print(f"Giải pháp {i}:")
        for row in sol:
            print(row)
        print("-" * 15)
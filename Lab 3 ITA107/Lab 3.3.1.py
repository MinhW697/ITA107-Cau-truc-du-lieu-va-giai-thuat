def subset_sum_basic(nums, target):
    """
    Subset Sum cơ bản - KHÔNG có pruning
    """
    result = []
    
    def backtrack(start, path, current_sum):
        # Base case: Nếu tổng hiện tại bằng target -> tìm thấy 1 tập con hợp lệ
        if current_sum == target:
            result.append(path.copy()) # Lưu bản sao của path vào result
            # Không return ở đây vì nếu mảng có số 0 hoặc các cặp số triệt tiêu nhau (ví dụ: +2, -2) 
            # thì đi tiếp vẫn có thể tìm thêm tập con hợp lệ dài hơn.
            
        # Thử thêm các số từ vị trí start đến hết mảng
        for i in range(start, len(nums)):
            # CHOOSE: Chọn phần tử tại vị trí i
            path.append(nums[i])
            
            # EXPLORE: Đệ quy đi tiếp, tăng vị trí start lên i + 1 và cập nhật tổng mới
            backtrack(i + 1, path, current_sum + nums[i])
            
            # UNCHOOSE: Bỏ phần tử vừa chọn ra để thử phần tử khác
            path.pop()
            
    # Bắt đầu chạy từ vị trí 0, tập con rỗng [], tổng bằng 0
    backtrack(0, [], 0)
    return result

# --- Đoạn code chạy thử (Test) ---
if __name__ == "__main__":
    nums = [1, 2, 3, 4]
    target = 5
    
    print(f"Mảng đầu vào: {nums}, Target = {target}")
    solutions = subset_sum_basic(nums, target)
    print(f"Các tập con có tổng bằng {target} là:")
    print(solutions)
    # Kỳ vọng: [[1, 4], [2, 3]]
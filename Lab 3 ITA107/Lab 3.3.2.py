def subset_sum_optimized(nums, target):
    """
    Subset Sum nâng cao - CÓ CẮT TỈA (PRUNING)
    Áp dụng: Early termination, Sort & Break, Skip duplicates, và Remaining check.
    """
    result = []
    
    # Kỹ thuật 2: TẮT BUỘC - Sắp xếp mảng tăng dần để bổ trợ cho 'break' và 'skip duplicates'
    nums.sort() 
    
    # Tính trước mảng cộng dồn (Prefix Sum ngược) để tối ưu kỹ thuật 4 (Remaining check)
    # Thay vì dùng sum(nums[i:]) mất O(n) trong vòng lặp, ta tính trước để tra cứu mất O(1)
    total_suffix_sum = [0] * (len(nums) + 1)
    for i in range(len(nums) - 1, -1, -1):
        total_suffix_sum[i] = total_suffix_sum[i + 1] + nums[i]

    def backtrack(start, path, current_sum):
        # Base case: Tìm thấy tập con hợp lệ
        if current_sum == target:
            result.append(path.copy())
            # Nếu mảng chứa toàn số DƯƠNG (>0) và đã sort, ta có thể 'return' ngay ở đây.
            # Tuy nhiên, nếu mảng có thể chứa số 0, ta không return để tìm tiếp các số 0 phía sau.
            if 0 not in nums[start:]: 
                return

        # Kỹ thuật 1: Early termination (Áp dụng hiệu quả khi mảng chứa số dương)
        # Nếu tổng hiện tại đã vượt quá mục tiêu, dừng nhánh này lại ngay.
        if current_sum > target and len(nums) > 0 and nums[0] >= 0:
            return 

        # Duyệt qua các phần tử từ vị trí start
        for i in range(start, len(nums)):
            
            # Kỹ thuật 2: Sort và Break
            # Vì mảng đã sort tăng dần, nếu cộng số hiện tại đã vượt target 
            # thì chắc chắn các số phía sau (lớn hơn) cũng sẽ vượt. Break luôn vòng lặp!
            if current_sum + nums[i] > target:
                break

            # Kỹ thuật 3: Skip duplicates (Tránh sinh ra các tập con trùng lặp)
            # Nếu số hiện tại giống số ngay trước nó trong cùng một tầng quyết định, bỏ qua.
            if i > start and nums[i] == nums[i-1]:
                continue

            # Kỹ thuật 4: Remaining check
            # total_suffix_sum[i] tương đương với sum(nums[i:]) nhưng chạy nhanh hơn (O(1))
            # Nếu lấy tổng hiện tại cộng với TẤT CẢ các số còn lại mà vẫn không đủ đạt target -> Nghỉ khỏe!
            if current_sum + total_suffix_sum[i] < target:
                break

            # CHOOSE
            path.append(nums[i])
            
            # EXPLORE
            backtrack(i + 1, path, current_sum + nums[i])
            
            # UNCHOOSE
            path.pop()

    # Bắt đầu chạy thuật toán
    backtrack(0, [], 0)
    return result


# --- Đoạn code chạy thử (Test) ---
if __name__ == "__main__":
    # Test case chứa cả số trùng lặp để kiểm tra tính năng số 3
    nums = [2, 5, 2, 1, 2]
    target = 5
    
    print(f"Mảng ban đầu: {nums}")
    print(f"Target = {target}")
    
    solutions = subset_sum_optimized(nums, target)
    
    print(f"\nCác tập con duy nhất có tổng bằng {target}:")
    print(solutions)
    # Kỳ vọng: [[1, 2, 2], [5]] (Không bị lặp lại tập [1, 2, 2] dù có ba số 2)
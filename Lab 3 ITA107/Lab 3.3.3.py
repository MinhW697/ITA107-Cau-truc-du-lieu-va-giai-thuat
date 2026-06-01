import time

class Counter:
    """Class để đếm số lần gọi hàm và số nhánh bị cắt tỉa"""
    def __init__(self):
        self.total_calls = 0      # Tổng số lần gọi hàm (số Nodes trên cây)
        self.pruned_branches = 0  # Số lần kích hoạt lệnh cắt tỉa (break/continue/return sớm)
        self.solutions = 0        # Số giải pháp tìm được

    def reset(self):
        self.total_calls = 0
        self.pruned_branches = 0
        self.solutions = 0


# ==========================================
# 1. PHIÊN BẢN KHÔNG CÓ PRUNING
# ==========================================
def subset_sum_basic(nums, target, counter):
    result = []
    
    def backtrack(start, path, current_sum):
        counter.total_calls += 1
        
        if current_sum == target:
            result.append(path.copy())
            counter.solutions += 1
            
        for i in range(start, len(nums)):
            path.append(nums[i])
            backtrack(i + 1, path, current_sum + nums[i])
            path.pop()
            
    backtrack(0, [], 0)
    return result


# ==========================================
# 2. PHIÊN BẢN CÓ PRUNING
# ==========================================
def subset_sum_optimized(nums, target, counter):
    result = []
    # Kỹ thuật 2: Bắt buộc Sort để bổ trợ break và skip duplicates
    nums_sorted = sorted(nums) 
    
    # Tính trước mảng cộng dồn ngược (Suffix Sum) cho Kỹ thuật 4
    total_suffix_sum = [0] * (len(nums_sorted) + 1)
    for i in range(len(nums_sorted) - 1, -1, -1):
        total_suffix_sum[i] = total_suffix_sum[i + 1] + nums_sorted[i]

    def backtrack(start, path, current_sum):
        counter.total_calls += 1
        
        if current_sum == target:
            result.append(path.copy())
            counter.solutions += 1
            if 0 not in nums_sorted[start:]: 
                return

        # Kỹ thuật 1: Early termination
        if current_sum > target and len(nums_sorted) > 0 and nums_sorted[0] >= 0:
            counter.pruned_branches += 1
            return 

        for i in range(start, len(nums_sorted)):
            
            # Kỹ thuật 2: Sort và Break
            if current_sum + nums_sorted[i] > target:
                # Tất cả các nhánh từ i đến hết vòng lặp đều bị cắt
                counter.pruned_branches += (len(nums_sorted) - i)
                break

            # Kỹ thuật 3: Skip duplicates
            if i > start and nums_sorted[i] == nums_sorted[i-1]:
                counter.pruned_branches += 1
                continue

            # Kỹ thuật 4: Remaining check
            if current_sum + total_suffix_sum[i] < target:
                # Tổng tất cả phần tử còn lại không đủ đạt target -> hủy toàn bộ vòng lặp còn lại
                counter.pruned_branches += (len(nums_sorted) - i)
                break

            # CHOOSE
            path.append(nums_sorted[i])
            # EXPLORE
            backtrack(i + 1, path, current_sum + nums_sorted[i])
            # UNCHOOSE
            path.pop()

    backtrack(0, [], 0)
    return result


# ==========================================
# 3. HÀM SO SÁNH VÀ BÁO CÁO
# ==========================================
def compare_subset_sum(nums, target):
    counter = Counter()
    
    print(f"\n{'='*60}") 
    print(f"BÁO CÁO SO SÁNH SUBSET SUM (Target = {target})")
    print(f"Kích thước mảng input: {len(nums)} phần tử")
    print(f"{'='*60}")
    
    # --- Test Không Pruning ---
    print("\n[1] Phiên bản KHÔNG có pruning:")
    counter.reset()
    start_time = time.time()
    res1 = subset_sum_basic(nums, target, counter)
    time1 = time.time() - start_time
    
    print(f"  - Tổng số lần gọi hàm (Nodes): {counter.total_calls:,}")
    print(f"  - Số giải pháp tìm được: {counter.solutions:,}")
    print(f"  - Thời gian chạy: {time1:.6f} giây")
    
    # --- Test Có Pruning ---
    print("\n[2] Phiên bản CÓ pruning:")
    counter.reset()
    start_time = time.time()
    res2 = subset_sum_optimized(nums, target, counter)
    time2 = time.time() - start_time
    
    # Tính toán tỷ lệ cắt nhánh dựa trên tiềm năng số node tối đa lẽ ra phải duyệt
    # (Để trực quan, ta lấy số nhánh bị cắt chia cho tổng số node lý thuyết nếu chạy cơ bản)
    total_potential_nodes = 524288 # Với N=19, số trạng thái tối đa của cây nhị phân là 2^19
    pruning_rate = (counter.pruned_branches / total_potential_nodes) * 100 if counter.pruned_branches > 0 else 0.0
    if pruning_rate > 100: pruning_rate = 99.99 # Giới hạn hiển thị logic tỷ lệ thực tế
    
    print(f"  - Tổng số lần gọi hàm (Nodes): {counter.total_calls:,}")
    print(f"  - Số nhánh đã cắt tỉa (Pruned): {counter.pruned_branches:,}")
    print(f"  - Tỷ lệ cắt giảm (ước tính): {100 - (counter.total_calls/524288)*100:.2f}%")
    print(f"  - Số giải pháp tìm được: {counter.solutions:,}")
    print(f"  - Thời gian chạy: {time2:.6f} giây")
    
    # --- Kết quả đối sánh ---
    print(f"\n{'*'*40}")
    print(f"KẾT LUẬN HIỆU NĂNG:")
    if time2 > 0:
        print(f"-> Tốc độ bản Pruning tăng gấp: {time1/time2:.2f} lần")
    else:
        print(f"-> Tốc độ bản Pruning tăng gấp: Vô hạn lần (chạy mất ~0s)")
    print(f"-> Số node trên cây giảm: {((1 - counter.total_calls / 524288) * 100):.2f}%")
    print(f"{'*'*40}")


# --- Kích hoạt Test theo yêu cầu ---
if __name__ == "__main__":
    # Test với input lớn: nums = [1, 2, 3, ..., 19], target = 50
    large_nums = list(range(1, 20)) 
    target_value = 50
    
    compare_subset_sum(large_nums, target_value)
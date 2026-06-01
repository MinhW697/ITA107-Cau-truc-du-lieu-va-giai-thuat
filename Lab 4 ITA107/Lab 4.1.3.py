def fractional_knapsack(capacity, items):
    """Bài toán Ba lô phân số (Fractional Knapsack) bằng phương pháp Tham lam.

    Chiến lược: Chọn vật có tỷ lệ giá trị/trọng lượng (value/weight) cao nhất
    trước.

    Input:
        capacity: Sức chứa tối đa của ba lô.
        items: Danh sách các vật dạng [(weight, value), ...].

    Output:
        (total_value, result): Giá trị tối đa đạt được và chi tiết tỷ lệ lấy.
    """
    # Bước 1: Tính tỷ lệ ratio (value/weight) cho mỗi vật
    items_with_ratio = []
    for weight, value in items:
        ratio = value / weight
        items_with_ratio.append((weight, value, ratio))

    # Sửa lỗi: Thay x[^2] thành x[2] để sort theo ratio giảm dần
    items_with_ratio.sort(key=lambda x: x[2], reverse=True)

    # Bước 2: Duyệt và chọn vật phẩm vào ba lô
    total_value = 0.0
    remaining_capacity = capacity
    result = []  # Lưu chi tiết: (weight, value, fraction_taken)

    for weight, value, ratio in items_with_ratio:
        if remaining_capacity == 0:
            break

        # Nếu vật nhẹ hơn hoặc bằng sức chứa còn lại -> lấy hết 100%
        if weight <= remaining_capacity:
            total_value += value
            remaining_capacity -= weight
            result.append((weight, value, 1.0))
        else:
            # Nếu vật nặng hơn -> chỉ lấy một phần vừa đủ sức chứa còn lại
            fraction = remaining_capacity / weight
            total_value += value * fraction
            result.append((weight, value, fraction))
            remaining_capacity = 0  # Ba lô đã đầy

    return total_value, result

# Test case 1
print("\n=== Test Fractional Knapsack ===")
capacity1 = 50
items1 = [
 (10, 60), # ratio = 6.0
 (20, 100), # ratio = 5.0
 (30, 120) # ratio = 4.0
]
total1, result1 = fractional_knapsack(capacity1, items1)
print(f"Sức chứa: {capacity1}")
print(f"Giá trị tối đa: {total1}")
print(f"Chi tiết:")
for weight, value, fraction in result1:
 print(f" Vật (w={weight}, v={value}): Lấy {fraction*100:.1f}%")
# Kỳ vọng: 240 (lấy hết vật 1 và 2, lấy 2/3 vật 3)
# Test case 2
capacity2 = 60
items2 = [
 (10, 500), # ratio = 50
 (20, 300), # ratio = 15
 (30, 400) # ratio = 13.33
]
total2, result2 = fractional_knapsack(capacity2, items2)
print(f"\nSức chứa: {capacity2}")
print(f"Giá trị tối đa: {total2}")
print(f"Chi tiết:")
for weight, value, fraction in result2:
 print(f" Vật (w={weight}, v={value}): Lấy {fraction*100:.1f}%")
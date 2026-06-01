def coin_change_greedy(amount, coins):
    """Đổi tiền bằng số xu ít nhất (Greedy approach).
    
    LƯU Ý: Chỉ đúng với hệ tiền chuẩn (canonical coin system)!
    Input: amount (số tiền), coins (list mệnh giá)
    Output: (số xu ít nhất, danh sách xu đã dùng) hoặc (-1, []) nếu thất bại
    """
    # Bước 1: Sắp xếp giảm dần (ưu tiên mệnh giá lớn nhất trước)
    coins.sort(reverse=True)

    count = 0
    result = []  # Lưu chi tiết các xu đã dùng

    # Bước 2: Duyệt qua từng mệnh giá tiền
    for coin in coins:
        # Lấy nhiều nhất có thể từ mệnh giá hiện tại
        while amount >= coin:
            result.append(coin)
            amount -= coin
            count += 1

    # Bước 3: Kiểm tra xem đã đổi hết tiền chưa
    if amount == 0:
        return count, result
    else:
        return -1, []  # Không thể đổi được đúng số tiền yêu cầu
    
    # Test case 1: Hệ tiền chuẩn (Greedy ĐÚNG)
print("\n=== Test Coin Change Greedy ===")
print("Test 1: Hệ tiền chuẩn [25, 10, 5, 1]")
amount1 = 63
coins1 = [25, 10, 5, 1]
count1, result1 = coin_change_greedy(amount1, coins1)
print(f"Số tiền: {amount1}")
print(f"Số xu: {count1}")
print(f"Chi tiết: {result1}")
# Kỳ vọng: 6 xu [25, 25, 10, 1, 1, 1]
# Test case 2: Hệ tiền chuẩn khác
print("\nTest 2: Hệ tiền VN [500, 200, 100, 50, 20, 10]")
amount2 = 370
coins2 = [500, 200, 100, 50, 20, 10]
count2, result2 = coin_change_greedy(amount2, coins2)
print(f"Số tiền: {amount2}")
print(f"Số xu: {count2}")
print(f"Chi tiết: {result2}")
# Kỳ vọng: 4 xu [200, 100, 50, 20]
# Test case 3: Hệ mệnh giá lạ (Greedy SAI!)
print("\nTest 3: Hệ mệnh giá lạ [25, 10, 1]")
amount3 = 30
coins3 = [25, 10, 1]
count3, result3 = coin_change_greedy(amount3, coins3)
print(f"Số tiền: {amount3}")
print(f"Số xu: {count3}")
print(f"Chi tiết: {result3}")
print("⚠️ CHÚ Ý: Greedy cho 6 xu [25,1,1,1,1,1]")
print(" Nhưng tối ưu là 3 xu [10,10,10]!")
print(" → Greedy SAI với hệ mệnh giá này!")
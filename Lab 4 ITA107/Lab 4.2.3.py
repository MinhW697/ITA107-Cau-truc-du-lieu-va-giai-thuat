import time

# ==========================================
# 1. THUẬT TOÁN GREEDY (THAM LAM)
# ==========================================
def coin_change_greedy(amount, coins):
    """
    Trả về: (tổng_số_xu, list_chi_tiết_các_xu)
    Nếu không đổi được, trả về (-1, [])
    """
    # Sắp xếp các mệnh giá từ lớn đến nhỏ
    coins_sorted = sorted(coins, reverse=True)
    detail = []
    total_coins = 0
    
    for coin in coins_sorted:
        while amount >= coin:
            amount -= coin
            detail.append(coin)
            total_coins += 1
            
    if amount == 0:
        return total_coins, detail
    else:
        return -1, []  # Không đổi được hết số tiền


# ==========================================
# 2. THUẬT TOÁN DYNAMIC PROGRAMMING (DP)
# ==========================================
def coin_change_dp(amount, coins):
    """
    Trả về số xu ít nhất để đổi số tiền amount
    """
    dp = [float('inf')] * (amount + 1)
    dp[0] = 0
    
    for i in range(1, amount + 1):
        for coin in coins:
            if coin <= i:
                dp[i] = min(dp[i], dp[i - coin] + 1)
                
    return dp[amount] if dp[amount] != float('inf') else -1


# ==========================================
# 3. HÀM ĐỐI SÁNH KẾT QUẢ
# ==========================================
def compare_coin_change(amount, coins):
    print(f"\n{'='*60}")
    print(f"So sánh Coin Change: amount={amount}, coins={coins}")
    print(f"{'='*60}")
    
    # Test Greedy
    print("\n[1] GREEDY:")
    start = time.time()
    greedy_result, greedy_detail = coin_change_greedy(amount, coins)
    greedy_time = time.time() - start
    print(f"Kết quả: {greedy_result} xu")
    print(f"Chi tiết: {greedy_detail}")
    print(f"Thời gian: {greedy_time:.6f}s")
    
    # Test DP
    print("\n[2] DYNAMIC PROGRAMMING:")
    start = time.time()
    dp_result = coin_change_dp(amount, coins)
    dp_time = time.time() - start
    print(f"Kết quả: {dp_result} xu")
    print(f"Thời gian: {dp_time:.6f}s")
    
    # So sánh kết quả và hiệu năng
    print("\n[3] SO SÁNH KẾT LUẬN:")
    if greedy_result == dp_result:
        print("✅ Greedy ĐÚNG - cho kết quả tối ưu!")
    else:
        if greedy_result == -1:
            print(f"❌ Greedy SAI - Không tìm ra cách đổi, trong khi DP đổi được bằng {dp_result} xu!")
        else:
            # Sửa lại công thức hiển thị độ chênh lệch (Greedy tốn nhiều xu hơn nên lấy Greedy - DP)
            print(f"❌ Greedy SAI - kém tối ưu hơn (tốn hơn DP {greedy_result - dp_result} xu)!")
            
    if greedy_time > 0:
        print(f"⚡ Tốc độ: Greedy nhanh hơn {dp_time/greedy_time:.2f}x")
    else:
        print(f"⚡ Tốc độ: Greedy chạy quá nhanh (~0s)")


# --- Thực hiện các bài test theo yêu cầu ---
if __name__ == "__main__":
    # Test 1: Hệ tiền chuẩn (Hệ tiền Mỹ)
    compare_coin_change(67, [25, 10, 5, 1])
    
    # Test 2: Hệ mệnh giá lạ (Gây lỗi cho Greedy)
    compare_coin_change(30, [25, 10, 1])
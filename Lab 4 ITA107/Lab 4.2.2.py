def coin_change_dp(amount, coins):
  
    # 1. Khởi tạo mảng dp array với giá trị vô cùng (inf) 
    # Mảng có kích thước (amount + 1) để chứa các chỉ số từ 0 đến amount
    dp = [float('inf')] * (amount + 1)
    
    # Base case: Để đổi 0 đồng thì cần 0 đồng xu
    dp[0] = 0 
    
    # 2. Tính dp[i] cho i chạy từ 1 đến amount
    for i in range(1, amount + 1):
        for coin in coins:
            # Chỉ xét đồng xu nếu mệnh giá của nó nhỏ hơn hoặc bằng số tiền i cần đổi
            if coin <= i:
                # Công thức truy hồi quy hoạch động
                dp[i] = min(dp[i], dp[i - coin] + 1)
                
    # 3. Trả về kết quả
    # Nếu dp[amount] vẫn là vô cùng (inf) -> Không có cách nào đổi được số tiền này
    if dp[amount] == float('inf'):
        return -1
        
    return dp[amount]


# --- Đoạn code chạy thử (Test) ---
if __name__ == "__main__":
    print("=== Test Coin Change DP ===")
    
    # Test case 1: Trường hợp thông thường
    # Đổi 11 đồng từ các xu [1, 2, 5] -> Tối ưu nhất là 3 xu (5 + 5 + 1)
    coins1 = [1, 2, 5]
    amount1 = 11
    print(f"Coins: {coins1}, Amount: {amount1} -> Số xu ít nhất: {coin_change_dp(amount1, coins1)}")
    
    # Test case 2: Không có cách đổi hợp lệ
    # Đổi 3 đồng từ xu [2] -> Không thể đổi được
    coins2 = [2]
    amount2 = 3
    print(f"Coins: {coins2}, Amount: {amount2} -> Số xu ít nhất: {coin_change_dp(amount2, coins2)}")
    
    # Test case 3: Số tiền bằng 30
    coins3 = [1, 2, 5]
    amount3 = 30
    print(f"Coins: {coins3}, Amount: {amount3} -> Số xu ít nhất: {coin_change_dp(amount3, coins3)}")
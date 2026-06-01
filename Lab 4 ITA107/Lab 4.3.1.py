def find_content_children(greed, cookies):
    """
    Assign Cookies - LeetCode 455
    Chiến lược: Sort cả 2 mảng + Two Pointers
    """
    # 1. Sort cả mảng greed (độ tham lam) và cookies (kích thước bánh) tăng dần
    greed.sort()
    cookies.sort()
    
    # 2. Khởi tạo 2 con trỏ chỉ vị trí ban đầu của trẻ em và bánh quy
    child_ptr = 0
    cookie_ptr = 0
    
    # Duyệt qua cả 2 mảng cho đến khi một trong hai mảng hết phần tử
    while child_ptr < len(greed) and cookie_ptr < len(cookies):
        # Nếu kích thước bánh quy đủ lớn để làm đứa trẻ này thỏa mãn
        if cookies[cookie_ptr] >= greed[child_ptr]:
            # Đứa trẻ đã được cho ăn xong -> chuyển sang đứa trẻ tiếp theo
            child_ptr += 1
            
        # Dù bánh quy có thỏa mãn được đứa trẻ hay không, ta vẫn phải 
        # chuyển sang xét chiếc bánh quy tiếp theo (vì mảng đã sort, chiếc bánh hiện tại
        # đã quá nhỏ với đứa trẻ này thì chắc chắn sẽ quá nhỏ với các đứa trẻ phía sau)
        cookie_ptr += 1
        
    # 3. Số trẻ được thỏa mãn chính là vị trí mà con trỏ child_ptr đạt được
    return child_ptr


# --- Đoạn code chạy thử (Test) ---
if __name__ == "__main__":
    print("=== Test Assign Cookies ===")
    
    # Test case 1:
    # Trẻ em cần: [1, 2, 3], Bánh quy có: [1, 1]
    # Chiếc bánh 1 cho đứa trẻ cần 1 -> thỏa mãn. Chiếc bánh 1 còn lại không đủ cho trẻ cần 2 hoặc 3.
    g1 = [1, 2, 3]
    s1 = [1, 1]
    print(f"Greed: {g1}, Cookies: {s1} -> Số trẻ thỏa mãn: {find_content_children(g1, s1)}") # Kỳ vọng: 1
    
    # Test case 2:
    # Trẻ em cần: [1, 2], Bánh quy có: [1, 2, 3]
    # Thỏa mãn được toàn bộ cả 2 đứa trẻ.
    g2 = [1, 2]
    s2 = [1, 2, 3]
    print(f"Greed: {g2}, Cookies: {s2} -> Số trẻ thỏa mãn: {find_content_children(g2, s2)}") # Kỳ vọng: 2
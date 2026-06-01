def find_content_children(greed, cookies):

    greed.sort()
    cookies.sort()
  
    child_ptr = 0
    cookie_ptr = 0
    
    
    while child_ptr < len(greed) and cookie_ptr < len(cookies):
       
        if cookies[cookie_ptr] >= greed[child_ptr]:
            
            child_ptr += 1
            
     
        cookie_ptr += 1
        

    return child_ptr



if __name__ == "__main__":
    print("=== Test Assign Cookies ===")

    g1 = [1, 2, 3]
    s1 = [1, 1]
    print(f"Greed: {g1}, Cookies: {s1} -> Số trẻ thỏa mãn: {find_content_children(g1, s1)}") # Kỳ vọng: 1
    

    g2 = [1, 2]
    s2 = [1, 2, 3]
    print(f"Greed: {g2}, Cookies: {s2} -> Số trẻ thỏa mãn: {find_content_children(g2, s2)}") # Kỳ vọng: 2
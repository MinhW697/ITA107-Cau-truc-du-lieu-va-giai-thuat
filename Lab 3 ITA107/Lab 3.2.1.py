def is_safe(board, row, col, n):
 """
 Kiểm tra đặt quân hậu ở (row, col) có hợp lệ không
 board: list lưu cột của quân hậu ở mỗi hàng
 board[i] = j nghĩa là quân hậu hàng i ở cột j
 """
 # Kiểm tra tất cả các hàng trước đó
 for prev_row in range(row):
  prev_col = board[prev_row]
 
 # Kiểm tra cùng cột
 if prev_col == col:
  return False
 
 # Kiểm tra đường chéo
 # Nếu |row1 - row2| == |col1 - col2| → cùng đường chéo
 if abs(prev_row - row) == abs(prev_col - col):
   return False
 
 return True
def print_board(solution, n):
 """
 In bàn cờ NxN với quân hậu
 """
 for row in range(n):
  line = ""
 for col in range(n):
  if solution[row] == col:
   line += "Q "
 else:
  line += ". "
 print(line)
print()
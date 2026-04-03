import chess

# 初始化一个棋盘
board = chess.Board()

print("--- 欢迎使用我的免费国际象棋分析工具 ---")
print("当前棋盘状态：")
print(board)

# 检查是否将军
if board.is_check():
    print("注意：现在是将军状态！")
else:
    print("目前局势安全。")

import numpy as np

board = np.zeros((8, 8), dtype=int)
# print(board)

board[::2, 1::2] = 1
board[1::2, ::2] = 1
print(board)

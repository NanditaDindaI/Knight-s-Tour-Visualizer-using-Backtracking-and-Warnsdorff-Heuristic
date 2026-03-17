import time
import os
from colorama import Fore, init

init(autoreset=True)

N = 6   # bisa 5 atau 6 (6 masih aman cepat)

board = [[-1 for _ in range(N)] for _ in range(N)]

move_x = [2,1,-1,-2,-2,-1,1,2]
move_y = [1,2,2,1,-1,-2,-2,-1]


# SOUND (Windows)
def beep():
    try:
        import winsound
        winsound.Beep(800, 50)
    except:
        pass


def clear():
    os.system('cls' if os.name == 'nt' else 'clear')


def print_board(x, y, move):
    clear()

    print(Fore.CYAN + "♞ KNIGHT'S TOUR (FAST MODE)\n")
    print(Fore.YELLOW + f"Step: {move}  Position: ({x},{y})\n")

    for r in range(N):
        for c in range(N):

            if r == x and c == y:
                print(Fore.GREEN + " K ", end="")

            elif board[r][c] == -1:
                print(" . ", end="")

            else:
                print(Fore.WHITE + f"{board[r][c]:2} ", end="")

        print()

    time.sleep(0.1)  # SUPER CEPAT
    beep()


def is_safe(x, y):
    return 0 <= x < N and 0 <= y < N and board[x][y] == -1


# 🔥 WARNSDORFF HEURISTIC
def get_degree(x, y):
    count = 0
    for i in range(8):
        nx = x + move_x[i]
        ny = y + move_y[i]
        if is_safe(nx, ny):
            count += 1
    return count


def next_moves(x, y):
    moves = []

    for i in range(8):
        nx = x + move_x[i]
        ny = y + move_y[i]

        if is_safe(nx, ny):
            degree = get_degree(nx, ny)
            moves.append((degree, nx, ny))

    # sort dari degree terkecil
    moves.sort(key=lambda x: x[0])

    return [(nx, ny) for _, nx, ny in moves]


def solve(x, y, move):

    if move == N * N:
        return True

    for nx, ny in next_moves(x, y):

        board[nx][ny] = move
        print_board(nx, ny, move)

        if solve(nx, ny, move + 1):
            return True

        board[nx][ny] = -1

    return False


def start():

    start_x, start_y = 0, 0
    board[start_x][start_y] = 0

    print("Starting fast Knight's Tour...\n")
    time.sleep(1)

    if solve(start_x, start_y, 1):
        print(Fore.GREEN + "\n🎉 SOLUTION FOUND SUPER FAST! 🎉")
    else:
        print("No solution found")


start()

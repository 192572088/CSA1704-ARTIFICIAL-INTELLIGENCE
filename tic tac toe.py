
b = [' '] * 9
player = 'X'

def show():
    for i in range(0, 9, 3):
        print('|'.join(b[i:i+3]))
        if i < 6:
            print('-+-+-')

for turn in range(9):
    show()
    p = int(input(f"Player {player}, position (1-9): ")) - 1
    if p < 0 or p > 8 or b[p] != ' ':
        print("Invalid position!")
        continue

    b[p] = player
    wins = [(0,1,2),(3,4,5),(6,7,8),
            (0,3,6),(1,4,7),(2,5,8),
            (0,4,8),(2,4,6)]

    if any(all(b[i] == player for i in w) for w in wins):
        show()
        print(player, "wins!")
        break
    player = 'O' if player == 'X' else 'X'
else:
    show()
    print("Draw!")

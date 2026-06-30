import random

# yks vuoro eka
# 28 ruutua
# sinisen alkuruutu on index 0
# sinisen loppuruutu on index 27
def routine():
    turn_color = "blue"
    board = [0]*28 #size 28
    nappula_positio = -1
    laudalla = False
    remaining = 4
    maali = [0] * 4
    while True:
        roll = random.randint(1, 6)
        print(roll)
        input("ok?")
        if (not laudalla):
            if (roll == 6):
                laudalla = True
                nappula_positio = 0
                board[0] = turn_color
                print(board)
            continue
        board[nappula_positio] = 0
        if (nappula_positio + roll > 27):
            overflow = (nappula_positio + roll) - 28
            print(board)
            if (overflow < 4 and maali[overflow] == 0):
                maali[overflow] = turn_color
                remaining -= 1
                laudalla = False
                print(maali)
            else:
                board[nappula_positio] = turn_color
            if remaining == 0:
                break
            continue
        board[nappula_positio + roll] = turn_color
        nappula_positio += roll
        print(board)

if __name__ == "__main__":
    routine()
class ValueMustBeAnInteger(Exception):
    pass

class ColumnIsFull(Exception):
    pass


def is_winner_vertical(con_four_board, num):
    count = 0
    for r in range(len(con_four_board)):
        if con_four_board[r][0] == num:
            count += 1
            if count == 4:
                return True
        else:
            count = 0
    return False

def is_winner_horizontal(con_four_board, num):
    count = 0
    for r in con_four_board:
        for space in r:
            if space == num:
                count += 1
                if count == 4:
                    return True
            else:
                count = 0
    return False


def is_winner_diagonal_pri(con_four_board, num):
    rows = len(con_four_board)
    cols = len(con_four_board[0])

    # We only need to check up to rows - 3 and cols - 3
    # so we don't go out of bounds looking for 4 pieces.
    for r in range(rows - 3):
        for c in range(cols - 3):
            if (con_four_board[r][c] == num and
                    con_four_board[r + 1][c + 1] == num and
                    con_four_board[r + 2][c + 2] == num and
                    con_four_board[r + 3][c + 3] == num):
                return True
    return False


def is_winner_diagonal_sec(con_four_board, num):
    rows = len(con_four_board)
    cols = len(con_four_board[0])

    # For secondary diagonals, we start from row 3 downwards
    # because we are moving UPWARDS as columns increase.
    for r in range(3, rows):
        for c in range(cols - 3):
            if (con_four_board[r][c] == num and
                    con_four_board[r - 1][c + 1] == num and
                    con_four_board[r - 2][c + 2] == num and
                    con_four_board[r - 3][c + 3] == num):
                return True
    return False

def is_there_a_winner(con_four_board, num):
    is_vert = is_winner_vertical(con_four_board, num)
    is_hori = is_winner_horizontal(con_four_board, num)
    is_diag_pri = is_winner_diagonal_pri(con_four_board, num)
    is_diag_sec = is_winner_diagonal_sec(con_four_board, num)


    if is_vert or is_diag_pri or is_hori or is_diag_sec:
        return True
    return False

valid_possible_choices = {"1", "2", "3", "4", "5", "6", "7"}
is_printed = False
board = [[0, 0, 0, 0, 0, 0, 0],
         [0, 0, 0, 0, 0, 0, 0],
         [0, 0, 0, 0, 0, 0, 0],
         [0, 0, 0, 0, 0, 0, 0],
         [0, 0, 0, 0, 0, 0, 0],
         [0, 0, 0, 0, 0, 0, 0]]
whose_turn_is_it = 0
dict_num = {}
#setup for the game
player_1 = str(input("Player one name: "))
player_2 = str(input("Player two name: "))

dict_num[player_1] = 1
dict_num[player_2] = 2

counter_for_columns = {}

for i in range(6):
    print(f"[0, 0, 0, 0, 0, 0, 0]")


while whose_turn_is_it < 42:
    whose_turn_is_it += 1

    if whose_turn_is_it % 2 != 0:
        turn_of_player_who = player_1
    else:
        turn_of_player_who = player_2

    chosen = input(f"__{turn_of_player_who}__ please chose a column: ")
    if chosen not in valid_possible_choices:
        print("Please enter a integer in range 1 - 7")
        raise ValueMustBeAnInteger
    else:
        chosen_column = int(chosen)
        counter_for_columns[chosen] = counter_for_columns.get(chosen, 0) + 1
        if counter_for_columns[chosen] == 7:
            raise ColumnIsFull

    for j in range(1, 6 + 1):
        if board[-j][chosen_column - 1] == 0:
            board[-j][chosen_column - 1] = dict_num[turn_of_player_who]
            for row in range(len(board)):
                print(board[row])
            break

    number = dict_num[turn_of_player_who]

    if whose_turn_is_it >= 7 and is_there_a_winner(board, number):
        print(f"Congratulations! {turn_of_player_who} you are the winner")
        is_printed = True
        break
if is_printed == False:
    print("The game ends in a draw")

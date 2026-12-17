def is_there_a_winner_row(empty_tic_tac_toe, used_sign):
    for column in empty_tic_tac_toe:
        count = 0
        for ch in column:
            if ch == used_sign:
                count += 1
        if count >= 3:
            return True
    return False

def is_there_a_winner_col(empty_tic_tac_toe, used_sign):
    for r in range(3):
        count = 0
        for column in range(3):
            if empty_tic_tac_toe[column][r] == used_sign:
                count += 1
        if count >= 3:
            return True
    return False


def is_there_a_winner_dia_pri(empty_tic_tac_toe, used_sign):
    count = 0
    for dia_primary in range(3):
        if empty_tic_tac_toe[dia_primary][dia_primary] == used_sign:
            count += 1
    if count >= 3:
            return True
    return False

def is_there_a_winner_dia_sec(empty_tic_tac_toe, used_sign):
    count = 0
    for dia_secondary in range(3):
        if empty_tic_tac_toe[dia_secondary][3 - dia_secondary - 1] == used_sign:
            count += 1
        if count >= 3:
            return True
    return False

def is_there_a_winner(empty_tic_tac_toe, used_sign):
    is_row_winner = is_there_a_winner_row(empty_tic_tac_toe, used_sign)
    is_col_winner = is_there_a_winner_col(empty_tic_tac_toe, used_sign)
    is_dia_pri_winner = is_there_a_winner_dia_pri(empty_tic_tac_toe, used_sign)
    is_dia_sec_winner = is_there_a_winner_dia_sec(empty_tic_tac_toe, used_sign)

    if is_row_winner or is_col_winner or is_dia_pri_winner or is_dia_sec_winner:
        return True
    return False

tic_tac_toe_board = [[1, 2, 3],
                     [4, 5, 6],
                     [7, 8, 9]]

empty_tic_tac_toe_board = [[" ", " ", " "],
                           [" ", " ", " "],
                           [" ", " ", " "]]
is_winner = False
is_printed = False
possible_choices = ["1", "2", "3", "4", "5", "6", "7", "8", "9"]
turn_of_player_who = ""
#setup for the game
player_1 = str(input("Player one name: "))
player_2 = str(input("Player two name: "))

whose_turn_is_it = 0
player_one_chosen_sign = input(f"{player_1} would you like to play with 'X' OR 'O'?: " )
player_two_chosen_sign = ""

while player_one_chosen_sign != "X" and player_one_chosen_sign != "O":
    player_one_chosen_sign = input("ERROR OCCURRED!!! Please choose X or O: " )

dict_sign = {}
if player_one_chosen_sign == "X":
    dict_sign[player_1] = "X"
    dict_sign[player_2] = "O"
else:
    dict_sign[player_2] = "X"
    dict_sign[player_1] = "O"

print("This is the numeration on the board: ")
print("| 1 | 2 | 3 |")
print("| 4 | 5 | 6 |")
print("| 7 | 8 | 9 |")
print(f"{player_1} starts first!")

#start of game
while whose_turn_is_it < 9 :
    #choosing a turn of a player and validating the value given and removing the position
    whose_turn_is_it += 1

    if whose_turn_is_it % 2 != 0:
        turn_of_player_who = player_1
    else:
        turn_of_player_who = player_2

    accepting_position_command_str = input(f"{turn_of_player_who} choose a free position [1-9]: ")
    while accepting_position_command_str not in possible_choices:
        print("ERROR OCCURRED!!! Value must be an integer in range [1-9] and a free position: ")
        accepting_position_command_str = input(f"Choose a free position [1-9]: ")
    position = int(accepting_position_command_str)
    possible_choices.remove(accepting_position_command_str)

    #putting the value given on the tic_tac_toe board
    for col in range(len(tic_tac_toe_board)):
        for row in range(len(tic_tac_toe_board[col])):
            number_in_row = tic_tac_toe_board[col][row]

            if position == number_in_row:
                empty_tic_tac_toe_board[col][row] = dict_sign[turn_of_player_who]
    print(f"| {empty_tic_tac_toe_board[0][0]} | {empty_tic_tac_toe_board[0][1]} | {empty_tic_tac_toe_board[0][2]} |")
    print(f"| {empty_tic_tac_toe_board[1][0]} | {empty_tic_tac_toe_board[1][1]} | {empty_tic_tac_toe_board[1][2]} |")
    print(f"| {empty_tic_tac_toe_board[2][0]} | {empty_tic_tac_toe_board[2][1]} | {empty_tic_tac_toe_board[2][2]} |")

    #break the program if three are connected
    sign = dict_sign[turn_of_player_who]
    if whose_turn_is_it >= 5 and is_there_a_winner(empty_tic_tac_toe_board, sign):
        print(f"Congratulations! {turn_of_player_who} you are the winner")
        is_printed = True
        break
if is_printed == False:
    print("The game ends in a draw")

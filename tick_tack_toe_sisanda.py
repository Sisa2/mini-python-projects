def create_board():
    return [
        [' ', ' ',' '],

        [' ', ' ',' '],

        [' ', ' ',' ']
        
    ]

def print_board(board):
    print()
    line = '---+---+---'
    print(line)
# The first error i encounterred was line 19 for row in board instead of board 
    for row in board:
        print(f" {row[0]} | {row[1]} | {row[2]}")
        print(line)

def player_choice_X(board):

    while True :
        row = int(input(" Enter the row (0-2)"))
        column = int(input("Enter the column (0-2)"))

        if row > 2 and column > 2: 
            print(" Invalid input ")

        if board[row][column] != ' ':
            print(" The cell is already taken")

        else: 
            board[row][column] = "X"
            break     

def player_choice_O(board):

    while True :
        row = int(input(" Enter the row (0-2)"))
        column = int(input("Enter the column (0-2)"))

        if row > 2 and column > 2: 
            print(" Invalid input ")

        if board[row][column] != ' ':
            print(" The cell is already taken")

        else: 
            board[row][column] = "O"
            break   


def check_winner(board):
    for row in board:
        if row[0] == row[1] == row[2] != " ":
            return row[0]

    for column in range(3):
        if board[0][column] == board[1][column]== board[2][column] != " ": 
            return board[0][column]

    if board[0][0] == board[1][1] == board[2][2] != " " : 
        return board[0][0]
    
    if board[0][2] == board[1][1] == board[2][0] != " ":
        return board[0][2]
    
    return None

def is_full(board):
    for row in board:
        for cell in row:
            if cell == " ": 
                return False
    return True         

def main():
    
    board = create_board()
    print_board(board)

    while True: 
        player_choice_X(board)
        print_board(board)

        winner = check_winner(board)

        if winner:
            print(f'The winner is {winner}')
            break

        elif is_full(board):
            print(" The board is full.")    
            break

        player_choice_O(board)
        print_board(board)

        winner = check_winner(board)

        if winner:
            print(f'The winner is {winner}')
            break

        elif is_full(board):
            print(" The board is full.")    
            break
main()
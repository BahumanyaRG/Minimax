board = [' ' for var in range(9)]


def print_board(board):
    i = 0
    while i<9:
    
        print ('|'+str(board[i]),end='')
        
        if((i+1)%3 == 0):
            print("|\n")
        i+=1
def check_winner(board):
    win_combinations = [(0,1,2),(3,4,5),(6,7,8),(0,3,6),(1,4,7),(2,5,8),(0,4,8),(2,4,6)]
    for combination in win_combinations:
        if board[combination[0]] == board[combination[1]] == board[combination[2]] and board[combination[0]] != ' ':
            return board[combination[0]]
    return None
def get_empty_cells(board):
    return [i for i, x in enumerate(board) if x == ' ']

def check_full(board):
    return ' ' not in board

def minimax(board, depth, is_maximizing):
    winner = check_winner(board)
    if winner == 'O':    
        return 1 
    elif winner == 'X':  
        return -1 
    elif check_full(board):
        return 0
    
    if is_maximizing: 
        best_score = -float('inf')
        for move in get_empty_cells(board):
            board[move] = 'O'
            score = minimax(board, depth + 1, False)
            board[move] = ' '
            best_score = max(score, best_score)
        return best_score

    else: 
        best_score = float('inf')
        for move in get_empty_cells(board):
            board[move] = 'X'
            score = minimax(board, depth + 1, True)
            board[move] = ' '
            best_score = min(score, best_score)
        return best_score


def best_move(board):
    best_score = -float('inf')
    best_move = None
    for i in get_empty_cells(board):
        board[i] = 'O'
        score = minimax(board, 0, False)
        board[i] = ' '
        if score > best_score:
            best_score = score
            best_move = i
    return best_move


def play():
    print_board(board)
    while True:
        if check_winner(board) or check_full(board):
            break
        player_move = int(input("Enter position 0-8: "))
        if board[player_move] != ' ':
            print("Invalid move. Try again.")
            continue
        board[player_move] = 'X'
        print_board(board)
        
        ai_move = best_move(board)
        if ai_move is not None:
          board[ai_move] = 'O'
          print("AI's move: ",ai_move)
          print_board(board)

    if check_winner(board) == 'X':
          
          print("You Win!")
          
    elif check_winner(board) == 'O':
          
          print("AI wins")
          
    elif check_full(board):
          
          print("Draw")
          
play()

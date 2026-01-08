import random



win = False

board = [
    
    
    #0    #1     #2     
    ["    ""_____",],       #0
    ["    ""|","  ""|",],   #1
    ["    ""|","  ""O",],   #2
    ["    ""|"," ""-l-",],  #3
    ["    ""|","  ""l",],   #4
    ["    ""|"," ""l l"],   #5
    ["    ""|",],           #6
    ["   ""_|________",],         #7
    [" ""/          /",],          #8
    ["/__________/",],              #9
]

def print_board():
    for x in range(len(board)):
        for y in range (len (board[x])):
            print(board[x][y], end=" ")
        print("\n" , end='')

# head board[2][1])
#neck & arms board[3][1])
#hip ( board[4][1])
#legs board[5][1])
wrong_count = 0
wrong_answer = " "

# random.choice(words)
words = ["banana", "apple", "dog", "food"]
word = random.choice(words)

tries = 0

positions = []
for x in range(len(word)):
    positions.append(x + 1)


for i in range(len(word)):
    print("select a letter for hang man, you are working with a", len(positions), "letter word: ", end = '')
    if board[4][1] == wrong_answer:
        board[3][1] = wrong_answer
    
    letter_choice = input()
    letter_word = False
    for x in range(len(positions)):
        if word[x] == letter_choice:
            positions[x] = letter_choice
            letter_word = True
            print(positions)
            print_board()
        elif letter_word == False and len(positions) == x + 1:
            print("No letter found")
            board[5][1] = wrong_answer
            
            print_board()
    if board [5][1] == wrong_answer:
        board[4][1] = wrong_answer
    tries = + 1
    if tries >= len(positions):
        print("you ran out of tries")

word_found = True
for x in range(len(positions)):
    if (positions[x]).isdigit():
        word_found = False
    elif x + 1 == len(positions) and word_found == True:
        print("You found the word!!!")
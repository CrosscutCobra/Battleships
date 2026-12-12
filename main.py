
class bcolors:
    HEADER = '\033[95m'
    OKBLUE = '\033[94m'
    OKCYAN = '\033[96m'
    OKGREEN = '\033[92m'
    WARNING = '\033[93m'
    FAIL = '\033[91m'
    ENDC = '\033[0m'
    BOLD = '\033[1m'
    UNDERLINE = '\033[4m'

class symbols:
    SHIP = "🚢"
    MISS = "✖️"
    EMPTY = "🟦"


symbols.SHIP

#print(f"{bcolors.OKBLUE}|{(r + 1):2d}|{bcolors.ENDC}", end="")

def displayBoard():
    print(bcolors.OKBLUE + "| | 1| 2| 3| 4| 5| 6| 7| 8| 9|10|" + bcolors.ENDC)
    r = 0

    while r < 10:
        c = 0
        print(f"{bcolors.OKBLUE}|{chr(r + 97).upper()}|{bcolors.ENDC}", end="")
        while c < 10:
            print(bcolors.WARNING + " " + board[r][c], end = "|" + bcolors.ENDC)
            c = c + 1
        print("")
        #print("__________________")
        r = r + 1

def getRow():
    numrow = -1
    while numrow == -1:
        row = input(bcolors.OKGREEN + "Enter a row letter (A - J) " + bcolors.ENDC)
        row = ord(row.lower())
        if row >= 97 and row <= 107:
            return row - 97
        else:
            print(bcolors.FAIL + "Error: Must be a letter from A to J" + bcolors.ENDC)

def getColumn():
    colvalid = False
    while colvalid == False:
        col = int(input("Enter a column number (1 - 10) "))
        if col <= 10 and col >= 1:
            col = col - 1
            colvalid = True
        else:
            print("Error: Must be a number from 1 to 10")
    return col

def checkTarget(r, c):
    if board[r][c] == "S":
        board[r][c] = "H"
        return True
    elif board[r][c] == " ":
        board[r][c] = "M"
    
    return False

board = [["S", "S", " ", "S", " ", " ", "S", "S", "S", "S"],
         [" ", " ", " ", "S", " ", " ", " ", " ", " ", " "],
         ["S", " ", " ", "S", " ", "S", "S", "S", " ", "S"],
         ["S", " ", "M", " ", " ", " ", " ", " ", " ", "S"],
         ["S", " ", " ", " ", " ", "M", "M", " ", " ", " "],
         ["S", "M", " ", " ", " ", "S", " ", "M", " ", "H"],
         [" ", " ", "M", " ", " ", "S", " ", " ", " ", "H"],
	     ["H", "H", " ", " ", " ", " ", " ", "M", " ", "S"],
	     [" ", " ", " ", " ", " ", " ", " ", " ", " ", " "],
	     [" ", " ", " ", " ", "S", "S", "S", "S", "S", "S"]]

remainingAttempts = 5
score = 0

while remainingAttempts > 0:
    print("\033[H\033[J", end="")
    displayBoard()
    print()
    rowSelected = getRow()
    colSelected = getColumn()
    hit = checkTarget(rowSelected, colSelected)
    if hit:
        score = score + 1 
    remainingAttempts = remainingAttempts - 1
    

print(f"\n Your Score: {score}!")
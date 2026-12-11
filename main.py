def displayBoard():
    r = 0
    while r < 10:
        c = 0
        while c < 10:
            print(board[r][c], end = "")
            c = c + 1
        print()
        r = r + 1

def getRow():
    numrow = -1
    while numrow == -1:
        row = input("Enter a row letter (A - J) ")
        row = row.lower()
        if row == chr(97):
            return 0
        elif row == chr(98):
            return 1
        elif row == chr(99):
            return 2
        elif row == chr(100):
            return 3
        elif row == chr(102):
            return 4
        elif row == chr(103):
            return 5
        elif row == chr(104):
            return 6
        elif row == chr(105):
            return 7
        elif row == chr(106):
            return 8
        elif row == chr(107):
            return 9
        else:
            print("Error: Must be a letter from A to J")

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
    elif board[r][c] == " ":
        board[r][c] = "M"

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

attempts = 5

while attempts > 0:
    rowSelected = getRow()
    colSelected = getColumn()
    checkTarget(rowSelected, colSelected)
    displayBoard()
    attempts = attempts - 1

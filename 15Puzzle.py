import tkinter as tk
import random
import time

puzzle = [
    [1,2,3,4],
    [5,6,7,8],
    [9,10,11,12],
    [13,14,15,0]
]
def shuffle(puzzle):
    nums = [0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15]
    random.shuffle(nums)

    k = 0
    for i in range(4):
        for j in range(4):
            puzzle[i][j] = nums[k]
            k+=1
    update_display(puzzle)
    return puzzle

def find_empty(puzzle):
    for i in range(4):
        if(0 in puzzle[i]):
            ex = i
            ey = puzzle[i].index(0)
            return ex, ey
    
# 1st = row, 2nd = col
def checkWin(puzzle):
    n = 1
    for i in range(4):
        for j in range(4):
            if(puzzle[i][j] == n):
                n+=1
                if(n == 16):
                    return True
            else:
                return False


def move(puzzle, y, x):
    ex, ey = find_empty(puzzle)
    if(ex + x < 0 or ex + x > 3 or ey + y < 0 or ey + y > 3):
        return puzzle
    puzzle[ex][ey] = puzzle[ex+x][ey+y]
    puzzle[ex+x][ey+y] = 0
    if(checkWin(puzzle)):
        print("Congratulations! You Won!")
    return puzzle

def key_handler(event):
    if(event.keysym == "Up"):
        move(puzzle,0,1)
        update_display(puzzle)
    elif(event.keysym == "Down"):
        move(puzzle,0,-1)
        update_display(puzzle)
    elif(event.keysym == "Right"):
        move(puzzle,-1,0)
        update_display(puzzle)
    elif(event.keysym == "Left"):
        move(puzzle,1,0)
        update_display(puzzle)

def update_display(puzzle):
    for i in range(4):
        for j in range(4):
            val = puzzle[i][j]
            if val == 0:
                labels[i][j].config(text="", bg="lightgray")
            else:
                labels[i][j].config(text=str(val), bg="white")

root = tk.Tk()
root.title("15 Puzzle")

labels = [[None]*4 for _ in range(4)]

for i in range(4):
    for j in range(4):
        lbl = tk.Label(root, text="", font=("Helvetica", 24), width=4, height=2, relief="raised", borderwidth=3)
        lbl.grid(row=i, column=j, padx=2, pady=2)
        labels[i][j] = lbl



shuffle_button = tk.Button(root, text="Shuffle", command=lambda: shuffle(puzzle))
shuffle_button.grid(row=4, column=0, columnspan=4, sticky="ew")

tk.Label(root).grid(row=5,column=0,columnspan=10)

root.bind("<Key>", key_handler)

update_display(puzzle)
root.mainloop()

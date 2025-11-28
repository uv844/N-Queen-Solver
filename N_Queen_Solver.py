import tkinter as tk
from tkinter import messagebox

# Initialize the board
def initialize(n):
    global board
    board = {}
    for key in ['queen', 'row', 'col', 'nwtose', 'swtone']:
        board[key] = {}
    for i in range(n):
        board['queen'][i] = -1
        board['row'][i] = 0
        board['col'][i] = 0
    for i in range(-(n-1), n):
        board['nwtose'][i] = 0
    for i in range(2*n-1):
        board['swtone'][i] = 0

def free(i, j):
    return (board['row'][i] == 0 and board['col'][j] == 0 and
            board['nwtose'][j - i] == 0 and board['swtone'][j + i] == 0)

def addqueen(i, j):
    board['queen'][i] = j
    board['row'][i] = 1
    board['col'][j] = 1
    board['nwtose'][j - i] = 1
    board['swtone'][j + i] = 1

def undoqueen(i, j):
    board['queen'][i] = -1
    board['row'][i] = 0
    board['col'][j] = 0
    board['nwtose'][j - i] = 0
    board['swtone'][j + i] = 0

def placequeen(i):
    n = len(board['queen'].keys())
    for j in range(n):
        if free(i, j):
            addqueen(i, j)
            if i == n - 1:
                return True
            else:
                extendsoln = placequeen(i + 1)
            if extendsoln:
                return True
            else:
                undoqueen(i, j)
    return False

# Function to handle the button click
def solve_nqueens():
    try:
        n = int(entry.get())
        if n < 1:
            raise ValueError
    except ValueError:
        messagebox.showerror("Input Error", "Please enter a valid number of queens.")
        return
    
    initialize(n)
    if placequeen(0):
        display_board(n)
    else:
        messagebox.showinfo("Solution", "No solution found.")

# Function to display the board in a new window
def display_board(n):
    board_window = tk.Toplevel(root)
    board_window.title("N-Queens Solution")
    
    for i in range(n):
        for j in range(n):
            # Determine the background color
            if (i + j) % 2 == 0:
                bg_color = "light blue"
            else:
                bg_color = "white"
                
            # Create the label for the queen or empty space
            if board['queen'][i] == j:
                label = tk.Label(board_window, text="Q", font=("Helvetica", 24), width=4, height=2, fg="red", bg=bg_color)
            else:
                label = tk.Label(board_window, text="X", font=("Helvetica", 24), width=4, height=2, fg="green", bg=bg_color)
                
            label.grid(row=i, column=j)

# Set up the main application window
root = tk.Tk()
root.title("N-Queens Problem")

# Input field and button
label = tk.Label(root, text="Enter number of queens:")
label.pack(pady=10)

entry = tk.Entry(root)
entry.pack(pady=20)

button = tk.Button(root, text="Solve", command=solve_nqueens)
button.pack(pady=10)

# Start the application
root.mainloop()

import tkinter as tk
from tkinter import messagebox

# --- Game Variables ---
current_player = "X"

# --- Functions ---
def check_win():
    # Check all rows, columns, and diagonals directly from the button text
    if b1["text"] == b2["text"] == b3["text"] != "": return True
    if b4["text"] == b5["text"] == b6["text"] != "": return True
    if b7["text"] == b8["text"] == b9["text"] != "": return True
    if b1["text"] == b4["text"] == b7["text"] != "": return True
    if b2["text"] == b5["text"] == b8["text"] != "": return True
    if b3["text"] == b6["text"] == b9["text"] != "": return True
    if b1["text"] == b5["text"] == b9["text"] != "": return True
    if b3["text"] == b5["text"] == b7["text"] != "": return True
    return False

def check_tie():
    # If all buttons are filled and no one won, it's a tie
    all_buttons = [b1, b2, b3, b4, b5, b6, b7, b8, b9]
    for b in all_buttons:
        if b["text"] == "":
            return False
    return True

def press(button):
    global current_player
    
    # Only act if the button is empty
    if button["text"] == "":
        button["text"] = current_player
        
        if check_win():
            messagebox.showinfo("Game Over", current_player + " wins!")
            reset()
        elif check_tie():
            messagebox.showinfo("Game Over", "It's a tie!")
            reset()
        else:
            # Switch turn
            if current_player == "X":
                current_player = "O"
            else:
                current_player = "X"

def reset():
    global current_player
    current_player = "X"
    b1["text"] = b2["text"] = b3["text"] = ""
    b4["text"] = b5["text"] = b6["text"] = ""
    b7["text"] = b8["text"] = b9["text"] = ""

# --- GUI Layout ---
root = tk.Tk()
root.title("Tic Tac Toe")

# Create 9 separate buttons and link them directly to the press function
b1 = tk.Button(root, text="", font=("Arial", 20), width=5, height=2, command=lambda: press(b1))
b2 = tk.Button(root, text="", font=("Arial", 20), width=5, height=2, command=lambda: press(b2))
b3 = tk.Button(root, text="", font=("Arial", 20), width=5, height=2, command=lambda: press(b3))

b4 = tk.Button(root, text="", font=("Arial", 20), width=5, height=2, command=lambda: press(b4))
b5 = tk.Button(root, text="", font=("Arial", 20), width=5, height=2, command=lambda: press(b5))
b6 = tk.Button(root, text="", font=("Arial", 20), width=5, height=2, command=lambda: press(b6))

b7 = tk.Button(root, text="", font=("Arial", 20), width=5, height=2, command=lambda: press(b7))
b8 = tk.Button(root, text="", font=("Arial", 20), width=5, height=2, command=lambda: press(b8))
b9 = tk.Button(root, text="", font=("Arial", 20), width=5, height=2, command=lambda: press(b9))

# Place buttons in a grid
b1.grid(row=0, column=0)
b2.grid(row=0, column=1)
b3.grid(row=0, column=2)

b4.grid(row=1, column=0)
b5.grid(row=1, column=1)
b6.grid(row=1, column=2)

b7.grid(row=2, column=0)
b8.grid(row=2, column=1)
b9.grid(row=2, column=2)

root.mainloop()

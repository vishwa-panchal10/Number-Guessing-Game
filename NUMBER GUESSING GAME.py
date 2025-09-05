import tkinter as tk
import random

# Generate random number
number = random.randint(1, 100)
attempts = 0

def check_guess():
    global attempts
    guess = entry.get()
    if not guess.isdigit():
        result_label.config(text="⚠️ Enter a valid number!", fg="orange")
        return
    
    guess = int(guess)
    attempts += 1
    
    if guess < number:
        result_label.config(text="🔽 Too small! Try a larger number.", fg="blue")
    elif guess > number:
        result_label.config(text="🔼 Too large! Try a smaller number.", fg="red")
    else:
        result_label.config(text=f"🎉 Correct! You guessed it in {attempts} tries!", fg="green")
        guess_button.config(state="disabled")

# UI Setup
root = tk.Tk()
root.title("🎮 Number Guessing Game")
root.geometry("400x300")
root.config(bg="#1e1e2f")

title_label = tk.Label(root, text="Guess the Number (1-100)", font=("Arial", 16, "bold"), fg="white", bg="#1e1e2f")
title_label.pack(pady=10)

entry = tk.Entry(root, font=("Arial", 14), justify="center")
entry.pack(pady=10)

guess_button = tk.Button(root, text="Check Guess", command=check_guess, font=("Arial", 12, "bold"), bg="#4CAF50", fg="white")
guess_button.pack(pady=10)

result_label = tk.Label(root, text="", font=("Arial", 14), bg="#1e1e2f")
result_label.pack(pady=20)

root.mainloop()

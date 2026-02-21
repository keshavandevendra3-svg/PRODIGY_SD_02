import tkinter as tk
import random

# ---------------- GAME LOGIC ---------------- #

def show_message(msg, color="#ffffff"):
    status_label.config(text=msg, fg=color)

def check_guess(event=None):
    global attempts
    try:
        guess = int(guess_entry.get())

        if not 1 <= guess <= 100:
            show_message("Enter number between 1 - 100", "#ffb347")
            return

        attempts += 1
        attempts_label.config(text=f"Attempts: {attempts}")

        if guess < secret_number:
            show_message("Too Low 📉", "#ff6b6b")
            animate_card("#3a3f7a")

        elif guess > secret_number:
            show_message("Too High 📈", "#ff6b6b")
            animate_card("#3a3f7a")

        else:
            show_message(f"Correct! 🎉 Number was {secret_number}", "#7CFC00")
            guess_button.config(state="disabled")
            guess_entry.config(state="disabled")
            animate_card("#2e7d32")

    except ValueError:
        show_message("Invalid Number!", "#ffb347")

def reset_game():
    global secret_number, attempts
    secret_number = random.randint(1, 100)
    attempts = 0

    attempts_label.config(text="Attempts: 0")
    show_message("Guess a number between 1 and 100", "#ffffff")

    guess_entry.config(state="normal")
    guess_button.config(state="normal")
    guess_entry.delete(0, tk.END)
    animate_card("#1f2335")

# Card flash animation
def animate_card(color):
    card.config(bg=color)
    root.after(150, lambda: card.config(bg="#1f2335"))

# ---------------- UI ---------------- #

root = tk.Tk()
root.title("Guess The Number")
root.geometry("420x520")
root.configure(bg="#0f1226")
root.resizable(False, False)

secret_number = random.randint(1, 100)
attempts = 0

# Main Card
card = tk.Frame(root, bg="#1f2335", bd=0, padx=25, pady=25)
card.place(relx=0.5, rely=0.5, anchor="center")

# Title
title = tk.Label(card, text="🎯 Guess The Number", font=("Segoe UI", 20, "bold"),
                 bg="#1f2335", fg="white")
title.pack(pady=(0,10))

subtitle = tk.Label(card, text="Pick a number from 1 to 100",
                    font=("Segoe UI", 11),
                    bg="#1f2335", fg="#b0b3c7")
subtitle.pack(pady=(0,15))

# Entry
guess_entry = tk.Entry(card, font=("Segoe UI", 16),
                       justify="center", bd=0,
                       bg="#2c3050", fg="white",
                       insertbackground="white", width=10)
guess_entry.pack(ipady=8, pady=10)
guess_entry.bind("<Return>", check_guess)

# Guess button
guess_button = tk.Button(card, text="GUESS",
                         font=("Segoe UI", 12, "bold"),
                         bg="#6c63ff", fg="white",
                         activebackground="#8b85ff",
                         activeforeground="white",
                         bd=0, padx=20, pady=8,
                         command=check_guess,
                         cursor="hand2")
guess_button.pack(pady=10)

# Status message
status_label = tk.Label(card, text="Guess a number between 1 and 100",
                        font=("Segoe UI", 11),
                        bg="#1f2335", fg="white")
status_label.pack(pady=10)

# Attempts
attempts_label = tk.Label(card, text="Attempts: 0",
                          font=("Segoe UI", 10),
                          bg="#1f2335", fg="#9aa0c3")
attempts_label.pack(pady=5)

# Reset button
reset_button = tk.Button(card, text="Reset Game",
                         font=("Segoe UI", 10),
                         bg="#ff5c5c", fg="white",
                         activebackground="#ff7a7a",
                         bd=0, padx=15, pady=6,
                         command=reset_game,
                         cursor="hand2")
reset_button.pack(pady=(15,0))

root.mainloop()